#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Copyright 2026 The Android Open Source Project
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""roll_vvl.py

Master script to roll Vulkan Validation Layers to a specified tag and roll all its
dependent external projects (vulkan-profiles, glslang, vulkan-utility-libraries)
using external_updater and commits from scripts/known_good.json, fetch local deps
(Vulkan-Headers, SPIRV-Headers, SPIRV-Tools), run generate_source.py, and regenerate
all Android.bp files.

If any command fails during execution, the script terminates immediately.

Usage:
    $ python3 scripts/roll_vvl.py <VVL_TAG>
"""

import argparse
import json
import os
import re
import subprocess
import sys

DEFAULT_BUG_ID = "519730605"


def run_cmd(cmd, cwd=None):
    print(f"\nRunning: {' '.join(cmd)}")
    result = subprocess.run(cmd, cwd=cwd)
    if result.returncode != 0:
        print(f"\nERROR: Command failed with exit code {result.returncode}: {' '.join(cmd)}", file=sys.stderr)
        sys.exit(result.returncode)


def load_known_good(script_dir):
    json_path = os.path.join(script_dir, "known_good.json")
    if not os.path.exists(json_path):
        print(f"ERROR: {json_path} not found.", file=sys.stderr)
        sys.exit(1)
    with open(json_path, "r") as f:
        data = json.load(f)

    commits = {}
    for repo in data.get("repos", []):
        commits[repo["name"]] = repo.get("commit")
    return commits


def is_already_at_version(repo_dir, target_ver):
    metadata_path = os.path.join(repo_dir, "METADATA")
    if not os.path.exists(metadata_path):
        return False
    with open(metadata_path, "r") as f:
        content = f.read()
    for line in content.splitlines():
        line = line.strip()
        if line.startswith("version:") or line.startswith("closest_version:"):
            if f'"{target_ver}"' in line:
                return True
    return False


def main():
    parser = argparse.ArgumentParser(description="Roll Vulkan Validation Layers to a specified tag.")
    parser.add_argument("tag", help="The target VVL tag to roll to (e.g. v1.4.350)")
    args = parser.parse_args()

    vvl_tag = args.tag

    script_dir = os.path.dirname(os.path.abspath(__file__))
    vvl_dir = os.path.dirname(script_dir)
    android_root = os.path.abspath(os.path.join(vvl_dir, '../..'))

    updater_script = os.path.join(android_root, 'tools/external_updater/updater.sh')
    if not os.path.exists(updater_script):
        print(f"ERROR: {updater_script} not found at {updater_script}", file=sys.stderr)
        sys.exit(1)

    print(f"Target VVL Tag: {vvl_tag}")

    # 1. Update Vulkan Validation Layers FIRST to the target tag so known_good.json is updated
    print(f"\nUpdating Vulkan Validation Layers to {vvl_tag}...")
    run_cmd([
        updater_script, "update", "--no-upload", "--no-build", "--keep-local-changes",
        "--bug", DEFAULT_BUG_ID, "--custom-version", vvl_tag, "external/vulkan-validation-layers"
    ], cwd=android_root)

    # 2. Now load known_good.json from the updated VVL repo
    commits = load_known_good(script_dir)

    glslang_commit = commits.get("glslang")
    vulkan_profiles_commit = commits.get("Vulkan-Profiles")
    vulkan_utility_libraries_commit = commits.get("Vulkan-Utility-Libraries")

    if not glslang_commit or not vulkan_profiles_commit or not vulkan_utility_libraries_commit:
        print("ERROR: Could not resolve commits for all external repos from known_good.json", file=sys.stderr)
        sys.exit(1)

    print(f"\nResolved commits from updated known_good.json:")
    print(f"  Vulkan-Profiles:          {vulkan_profiles_commit}")
    print(f"  glslang:                  {glslang_commit}")
    print(f"  Vulkan-Utility-Libraries: {vulkan_utility_libraries_commit}")

    # 3. Update dependent external repos (skipping any that are already at the target version)
    deps_to_update = [
        ("external/vulkan-profiles", vulkan_profiles_commit),
        ("external/glslang", glslang_commit),
        ("external/vulkan-utility-libraries", vulkan_utility_libraries_commit),
    ]

    for rel_path, target_ver in deps_to_update:
        repo_full_path = os.path.join(android_root, rel_path)
        if is_already_at_version(repo_full_path, target_ver):
            print(f"\nSkipping {rel_path}: already at version {target_ver}")
            continue

        cmd = [
            updater_script, "update", "--no-upload", "--no-build", "--keep-local-changes",
            "--bug", DEFAULT_BUG_ID, "--custom-version", target_ver, rel_path
        ]
        run_cmd(cmd, cwd=android_root)

    # 4. Fetch local VVL deps and generate source/blueprints
    print("\nFetching VVL deps...")
    run_cmd([sys.executable, os.path.join(script_dir, "roll_vvl_deps.py")], cwd=script_dir)

    print("\nGenerating source...")
    run_cmd([sys.executable, os.path.join(vvl_dir, "scripts", "generate_source.py"), "deps"], cwd=vvl_dir)

    # 5. Generate source and Android.bp for dependent libraries
    vul_dir = os.path.join(android_root, "external/vulkan-utility-libraries")
    if os.path.exists(vul_dir):
        registry_dir = os.path.join(vvl_dir, "deps/Vulkan-Headers/registry")
        vul_gen = os.path.join(vul_dir, "scripts/generate_source.py")
        vul_bp = os.path.join(vul_dir, "scripts/gen_android_bp.py")
        if os.path.exists(vul_gen) and os.path.exists(registry_dir):
            print("\nGenerating source for vulkan-utility-libraries...")
            run_cmd([sys.executable, vul_gen, registry_dir], cwd=vul_dir)
        if os.path.exists(vul_bp):
            print("\nGenerating Android.bp for vulkan-utility-libraries...")
            run_cmd([sys.executable, vul_bp], cwd=vul_dir)

    vp_dir = os.path.join(android_root, "external/vulkan-profiles")
    if os.path.exists(vp_dir):
        vp_bp = os.path.join(vp_dir, "scripts/gen_android_bp.py")
        if os.path.exists(vp_bp):
            print("\nGenerating Android.bp for vulkan-profiles...")
            run_cmd([sys.executable, vp_bp], cwd=vp_dir)

    # Clean up obsolete files left by external_updater
    for obsolete_file in ["layers/core_validation.cpp", "layers/gpu_validation.cpp"]:
        path = os.path.join(vvl_dir, obsolete_file)
        if os.path.exists(path):
            print(f"Removing obsolete file: {path}")
            os.remove(path)

    print(f"\n=== Roll to {vvl_tag} and generation complete ===")


if __name__ == "__main__":
    main()
