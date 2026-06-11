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

"""roll_vvl_deps.py

Fetches and reconstructs VVL dependencies under deps/ (Vulkan-Headers,
SPIRV-Headers, SPIRV-Tools) based on the commits specified in
scripts/known_good.json, cleans metadata, restores AOSP line-ending filters,
and automatically regenerates and formats all required Android.bp files.

Usage:
    $ python3 scripts/roll_vvl_deps.py
"""

import argparse
import json
import os
import shutil
import subprocess
import sys


# Repos managed under deps/
DEP_REPO_NAMES = {"Vulkan-Headers", "SPIRV-Headers", "SPIRV-Tools"}

# Files/dirs in deps/ that we must NOT delete
PRESERVE_ENTRIES = {"Android.bp", "android"}

# Generator scripts to run after fetching dependencies
GEN_SCRIPTS = [
    "gen_vulkan_headers_bp.py",
    "gen_spirv_headers_bp.py",
    "gen_spirv_tools_bp.py",
    "gen_vvl_deps_bp.py",
    "gen_vvl_bp.py",
]


def get_script_dir():
    return os.path.dirname(os.path.abspath(__file__))


def get_vvl_root():
    return os.path.dirname(get_script_dir())


def get_deps_dir():
    return os.path.join(get_vvl_root(), "deps")


def load_known_good():
    """Load known_good.json and return the repos list."""
    json_path = os.path.join(get_script_dir(), "known_good.json")
    if not os.path.exists(json_path):
        print(f"Error: {json_path} not found.", file=sys.stderr)
        sys.exit(1)
    with open(json_path, "r") as f:
        data = json.load(f)
    return data["repos"]


def clean_deps(deps_dir):
    """Remove old dependency directories under deps/, preserving Android.bp and android/."""
    if not os.path.exists(deps_dir):
        print(f"deps/ directory does not exist: {deps_dir}")
        return

    for entry in os.listdir(deps_dir):
        if entry in PRESERVE_ENTRIES:
            continue
        entry_path = os.path.join(deps_dir, entry)
        if os.path.isdir(entry_path):
            print(f"  Removing directory: {entry}/")
            shutil.rmtree(entry_path)
        else:
            print(f"  Removing file: {entry}")
            os.remove(entry_path)


def remove_android_mk(directory):
    """Recursively find and remove Android.mk files that could interfere with Soong build."""
    removed = []
    for root, dirs, files in os.walk(directory):
        for f in files:
            if f == "Android.mk":
                mk_path = os.path.join(root, f)
                os.remove(mk_path)
                rel_path = os.path.relpath(mk_path, directory)
                removed.append(rel_path)
    if removed:
        print(f"  Removed {len(removed)} Android.mk file(s):")
        for p in removed:
            print(f"    - {p}")


def clone_repo(repo_info, deps_dir):
    """Clone a single repo at the known-good commit into deps/<sub_dir>."""
    name = repo_info["name"]
    url = repo_info["url"]
    sub_dir = repo_info["sub_dir"]
    commit = repo_info["commit"]

    target_dir = os.path.join(deps_dir, sub_dir)

    print(f"\n=== Fetching {name} ===")
    print(f"  URL:   {url}")
    print(f"  Commit: {commit}")
    print(f"  Target: {target_dir}")

    if os.path.exists(target_dir):
        shutil.rmtree(target_dir)

    clone_cmd = [
        "git", "clone", "--no-checkout",
        url, target_dir
    ]
    print(f"  Cloning...")
    result = subprocess.run(clone_cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"  Warning: full clone had issues, retrying...")
        clone_cmd = ["git", "clone", "--no-checkout", url, target_dir]
        result = subprocess.run(clone_cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"  Error cloning {name}: {result.stderr}", file=sys.stderr)
            sys.exit(1)

    print(f"  Checking out {commit}...")
    checkout_cmd = ["git", "-C", target_dir, "checkout", commit]
    result = subprocess.run(checkout_cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"  Error checking out {commit} for {name}: {result.stderr}", file=sys.stderr)
        sys.exit(1)

    # Remove git/github metadata
    for meta in [".git", ".github", ".gitignore"]:
        meta_path = os.path.join(target_dir, meta)
        if os.path.exists(meta_path):
            if os.path.isdir(meta_path):
                shutil.rmtree(meta_path)
            else:
                os.remove(meta_path)
            print(f"  Removed {meta}")

    # Remove Android.mk files
    remove_android_mk(target_dir)

    print(f"  Done.")


def setup_bpfmt_path():
    """Ensure prebuilt bpfmt is in PATH so gen scripts can format Android.bp files."""
    vvl_root = get_vvl_root()
    current = vvl_root
    for _ in range(5):
        candidate = os.path.join(current, "prebuilts", "build-tools", "linux-x86", "bin")
        if os.path.isdir(candidate):
            os.environ["PATH"] = candidate + os.path.pathsep + os.environ.get("PATH", "")
            print(f"Added bpfmt to PATH: {candidate}")
            return candidate
        parent = os.path.dirname(current)
        if parent == current:
            break
        current = parent
    return None


def run_bp_generators():
    """Run all generator scripts to produce and format Android.bp files."""
    script_dir = get_script_dir()
    print(f"\n=== Generating Android.bp files ===")
    env = os.environ.copy()
    for gen_script in GEN_SCRIPTS:
        gen_path = os.path.join(script_dir, gen_script)
        if os.path.exists(gen_path):
            print(f"  Running {gen_script}...")
            result = subprocess.run([sys.executable, gen_path], env=env, text=True, capture_output=True)
            if result.stdout:
                for line in result.stdout.strip().splitlines():
                    print(f"    {line}")
            if result.returncode != 0:
                print(f"  Error running {gen_script}:\n{result.stderr}", file=sys.stderr)
                sys.exit(1)
        else:
            print(f"  Error: {gen_script} not found.", file=sys.stderr)
            sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Fetch VVL dependencies (Vulkan-Headers, SPIRV-Headers, SPIRV-Tools) "
                    "from known_good.json into deps/ directory and generate all Android.bp files."
    )
    parser.add_argument(
        "--known-good",
        default=None,
        help="Path to known_good.json (default: scripts/known_good.json)"
    )
    args = parser.parse_args()

    vvl_root = get_vvl_root()
    deps_dir = get_deps_dir()

    print(f"VVL root: {vvl_root}")
    print(f"deps/ directory: {deps_dir}")

    # Load known_good.json
    if args.known_good:
        with open(args.known_good, "r") as f:
            data = json.load(f)
        repos = data["repos"]
    else:
        repos = load_known_good()

    # Filter deps repos (under deps/)
    dep_repos = [r for r in repos if r["name"] in DEP_REPO_NAMES]

    print(f"\nFound {len(dep_repos)} deps repos to fetch under deps/:")
    for r in dep_repos:
        print(f"  - {r['name']} @ {r['commit']}")

    # 1. Clean old deps/
    print(f"\n--- Cleaning deps/ ---")
    clean_deps(deps_dir)

    # 2. Clone each deps repo
    for repo_info in dep_repos:
        clone_repo(repo_info, deps_dir)

    # 3. Setup bpfmt PATH
    setup_bpfmt_path()

    # 4. Run Android.bp generators
    run_bp_generators()

    print(f"\n=== All VVL dependencies fetched and Android.bp files generated successfully ===")


if __name__ == "__main__":
    main()
