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

import os
import glob
import subprocess

# === Target configuration ===
TARGET_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BP_PATH = os.path.join(TARGET_DIR, "tests", "Android.bp")

# === Source configuration ===
# Soong supports native glob patterns in srcs, so we use them directly.
SRC_GLOB_PATTERNS = [
    "framework/*.cpp",
    "unit/*.cpp",
    "vvl_utils/*.cpp",
]
EXCLUDE_KEYWORDS = [
    "metal",
    "win32",
    "wayland",
]

# === Template ===
DEFAULT_APPLICABLE_LICENSES = ['external_vulkan-validation-layers_license']

OUT = ['config_android.h']

GENERATED_HEADERS = ['vk_layer_validation_tests_config_h']

STATIC_LIBS = [
    "libvulkan_layer_utils",
    "libvulkan_profiles",
    "libglslang",
    "libgtest_ndk_c++",
    "SPIRV-Tools_source_libSPIRV-Tools_a_vvl",
    "SPIRV-Tools_source_opt_libSPIRV-Tools-opt_a_vvl",
    "SPIRV-Tools_source_link_libSPIRV-Tools-link_a_vvl",
    "libvulkan_utility_libraries",
    "android_native_app_glue",
]

SHARED_LIBS = [
    "libvulkan",
    "liblog",
    "libandroid",
    "libnativewindow",
]

HEADER_LIBS = [
    "vulkan_headers_vvl",
    "SPIRV-Headers-includes_vvl",
    "jni_headers",
    "vvl_ndk_version_headers",
]

LOCAL_INCLUDE_DIRS = [
    "framework",
    "vvl_utils",
]

TEMPLATE = """// Copyright (C) 2026 The Android Open Source Project
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
//     http://www.apache.org/licenses/LICENSE-2.0
//
// Unless required by applicable law or agreed to in writing, software
// distributed under the License is distributed on an "AS IS" BASIS,
// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
// See the License for the specific language governing permissions and
// limitations under the License.

// WARNING: This is auto-generated file. Do not modify, since changes will
// be lost! Modify scripts/gen_tests_bp.py instead.

package {
    default_team: "trendy_team_android_gpu",
    default_applicable_licenses: [{DEFAULT_APPLICABLE_LICENSES}],
    default_visibility: ["//external/vulkan-validation-layers/android/cts"],
}

genrule {
    name: "vk_layer_validation_tests_config_h",
    out: [{OUT}],
    cmd: "echo '#pragma once' > $(out) && echo '#define VALIDATION_LAYERS_BUILD_PATH \\".\\"' >> $(out)",
}

cc_test {
    name: "vk_layer_validation_tests",
    gtest: false,
    sdk_version: "current",
    srcs: [
{TEST_SRCS}    ],
    generated_headers: [
{GENERATED_HEADERS}    ],
    static_libs: [
{STATIC_LIBS}    ],
    shared_libs: [
{SHARED_LIBS}    ],
    header_libs: [
{HEADER_LIBS}    ],
    local_include_dirs: [
{LOCAL_INCLUDE_DIRS}    ],
    cflags: [
        "-DVK_ENABLE_BETA_EXTENSIONS",
        "-DVK_USE_PLATFORM_ANDROID_KHR",
        "-DCONFIG_HEADER_FILE=\\"config_android.h\\"",
        "-DANDROID_VVL_TESTS",
        "-fexceptions",
        "-Wno-error",
        "-Wno-unused-parameter",
        "-Wno-unused-variable",
        "-Wno-missing-field-initializers",
        "-Wno-sign-compare",
    ],
    stl: "libc++_static",
}

filegroup {
    name: "vvl_test_srcs",
    srcs: [
{TEST_SRCS}    ],
}
"""


# === Helper functions ===
def getSourceList():
    """Return the srcs list as BP-formatted string."""
    files = []
    tests_dir = os.path.join(TARGET_DIR, "tests")
    for pattern in SRC_GLOB_PATTERNS:
        full_pattern = os.path.join(tests_dir, pattern)
        for path in glob.glob(full_pattern):
            rel_path = os.path.relpath(path, tests_dir)
            files.append(rel_path.replace("\\\\", "/"))

    filtered_files = [f for f in files if not any(kw in f.lower() for kw in EXCLUDE_KEYWORDS)]

    # Enforce deterministic alphabetical sorting and deduplication
    sorted_items = sorted(list(set(filtered_files)))

    lines = ""
    for item in sorted_items:
        lines += '        "%s",\n' % item
    return lines
def genBpStringList(items, is_single_line=False):
    if not items:
        return ""
    if is_single_line:
        return ", ".join(f'"{item}"' for item in items)
    return "".join(f'        "{item}",\n' for item in items)

# === Main ===
if __name__ == "__main__":
    if not os.path.exists(TARGET_DIR):
        raise SystemExit(f"Error: Repo root {TARGET_DIR} does not exist.")

    bpContent = TEMPLATE
    bpContent = bpContent.replace("{LOCAL_INCLUDE_DIRS}", genBpStringList(LOCAL_INCLUDE_DIRS))
    bpContent = bpContent.replace("{HEADER_LIBS}", genBpStringList(HEADER_LIBS))
    bpContent = bpContent.replace("{SHARED_LIBS}", genBpStringList(SHARED_LIBS))
    bpContent = bpContent.replace("{STATIC_LIBS}", genBpStringList(STATIC_LIBS))
    bpContent = bpContent.replace("{GENERATED_HEADERS}", genBpStringList(GENERATED_HEADERS))
    bpContent = bpContent.replace("{OUT}", genBpStringList(OUT, is_single_line=True))
    bpContent = bpContent.replace("{DEFAULT_APPLICABLE_LICENSES}", genBpStringList(DEFAULT_APPLICABLE_LICENSES, is_single_line=True))
    bpContent = bpContent.replace("{TEST_SRCS}", getSourceList())

    with open(BP_PATH, "w") as f:
        f.write(bpContent)

    try:
        subprocess.run(["bpfmt", "-w", BP_PATH], check=True)
        print(f"Generated and formatted {BP_PATH}")
    except FileNotFoundError:
        print(f"Generated {BP_PATH} (bpfmt not found for formatting)")
    except subprocess.CalledProcessError as e:
        raise SystemExit(f"Failed to format {BP_PATH}: {e}")
