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

import glob
import os
import subprocess

# === Target configuration ===
TARGET_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BP_PATH = os.path.join(TARGET_DIR, "Android.bp")

# === Source configuration ===
# Explicit source list for libvulkan_layer_utils
UTILS_SRCS = [
    "layers/error_message/logging.cpp",
    "layers/error_message/error_location.cpp",
    "layers/error_message/error_strings.cpp",
    "layers/error_message/spirv_logging.cpp",
    "layers/vulkan/generated/error_location_helper.cpp",
    "layers/vulkan/generated/feature_requirements_helper.cpp",
    "layers/vulkan/generated/pnext_chain_extraction.cpp",
    "layers/vulkan/generated/vk_function_pointers.cpp",
    "layers/vulkan/generated/vk_dispatch_table_helper.cpp",
    "layers/vulkan/generated/vk_object_types.cpp",
    "layers/vulkan/generated/vk_extension_helper.cpp",
    "layers/utils/convert_utils.cpp",
    "layers/utils/dispatch_utils.cpp",
    "layers/utils/file_system_utils.cpp",
    "layers/utils/hash_util.cpp",
    "layers/utils/image_utils.cpp",
    "layers/utils/image_layout_utils.cpp",
    "layers/utils/vk_layer_extension_utils.cpp",
    "layers/utils/keyboard.cpp",
    "layers/utils/ray_tracing_utils.cpp",
    "layers/utils/shader_utils.cpp",
    "layers/utils/spirv_tools_utils.cpp",
    "layers/utils/sync_utils.cpp",
    "layers/utils/text_utils.cpp",
    "layers/utils/vk_struct_compare.cpp",
    "layers/vk_layer_config.cpp",
]

# Glob patterns for libVkLayer_khronos_validation
VVL_GLOB_PATTERNS = [
    "layers/layer_options.cpp",
    "layers/best_practices/*.cpp",
    "layers/chassis/*.cpp",
    "layers/core_checks/*.cpp",
    "layers/drawdispatch/*.cpp",
    "layers/gpu_dump/*.cpp",
    "layers/gpuav/**/*.cpp",
    "layers/legacy/*.cpp",
    "layers/object_tracker/*.cpp",
    "layers/profiling/*.cpp",
    "layers/state_tracker/*.cpp",
    "layers/stateless/*.cpp",
    "layers/sync/*.cpp",
    "layers/thread_tracker/*.cpp",
    "layers/external/vma/vma.cpp",
    "layers/vulkan/generated/best_practices.cpp",
    "layers/vulkan/generated/chassis.cpp",
    "layers/vulkan/generated/command_validation.cpp",
    "layers/vulkan/generated/device_features.cpp",
    "layers/vulkan/generated/dispatch_object.cpp",
    "layers/vulkan/generated/dispatch_vector.cpp",
    "layers/vulkan/generated/dynamic_state_helper.cpp",
    "layers/vulkan/generated/extended_flags_helper_generator.cpp",
    "layers/vulkan/generated/feature_not_present.cpp",
    "layers/vulkan/generated/gpuav_offline_spirv.cpp",
    "layers/vulkan/generated/legacy.cpp",
    "layers/vulkan/generated/object_tracker.cpp",
    "layers/vulkan/generated/spirv_grammar_helper.cpp",
    "layers/vulkan/generated/spirv_validation_helper.cpp",
    "layers/vulkan/generated/stateless_validation_helper.cpp",
    "layers/vulkan/generated/sync_validation_types.cpp",
    "layers/vulkan/generated/thread_safety.cpp",
    "layers/vulkan/generated/valid_enum_values.cpp",
    "layers/vulkan/generated/valid_flag_values.cpp",
    "layers/vulkan/generated/validation_object.cpp",
]
INCLUDE_EXTENSIONS = [".cpp"]

# === Template ===
DEFAULT_APPLICABLE_LICENSES = ['external_vulkan-validation-layers_license']

VISIBILITY = [':__subpackages__']

LICENSE_KINDS = ['SPDX-license-identifier-Apache-2.0']

LICENSE_TEXT = ['LICENSE.txt']

STATIC_LIBS_1 = ['libvulkan_utility_libraries']

SHARED_LIBS_1 = ['libnativewindow']

HEADER_LIBS_1 = [
    "vulkan_headers_vvl",
    "SPIRV-Tools-includes_vvl",
    "SPIRV-Headers-includes_vvl",
    "vvl_ndk_version_headers",
]

EXPORT_HEADER_LIB_HEADERS = ['vulkan_headers_vvl']

LOCAL_INCLUDE_DIRS_1 = [
    "layers",
    "layers/external",
    "layers/vulkan",
]

EXPORT_INCLUDE_DIRS = [
    "layers",
    "layers/external",
    "layers/vulkan",
]

CFLAGS_1 = [
    "-DVK_ENABLE_BETA_EXTENSIONS",
    "-DVK_USE_PLATFORM_ANDROID_KHR",
    "-Wno-error",
    "-Wno-unused-parameter",
    "-Wno-missing-field-initializers",
]

APEX_AVAILABLE_1 = ['com.android.graphics']

STATIC_LIBS_2 = [
    "libvulkan_layer_utils",
    "SPIRV-Tools_source_libSPIRV-Tools_a_vvl",
    "SPIRV-Tools_source_opt_libSPIRV-Tools-opt_a_vvl",
    "SPIRV-Tools_source_link_libSPIRV-Tools-link_a_vvl",
    "libvulkan_utility_libraries",
]

SHARED_LIBS_2 = [
    "libdl",
    "liblog",
    "libm",
    "libnativewindow",
]

HEADER_LIBS_2 = [
    "vulkan_headers_vvl",
    "SPIRV-Headers-includes_vvl",
    "vvl_ndk_version_headers",
]

LOCAL_INCLUDE_DIRS_2 = [
    "layers",
    "layers/external",
    "layers/vulkan",
]

CFLAGS_2 = [
    "-DVK_ENABLE_BETA_EXTENSIONS",
    "-DVK_USE_PLATFORM_ANDROID_KHR",
    "-Wno-c++11-narrowing",
    "-Wno-conversion",
    "-Wno-deprecated-copy",
    "-Wno-exit-time-destructors",
    "-Wno-extra-semi",
    "-Wno-implicit-fallthrough",
    "-Wno-newline-eof",
    "-Wno-redundant-parens",
    "-Wno-sign-compare",
    "-Wno-unused-but-set-variable",
    "-Wno-unused-const-variable",
    "-Wno-unused-function",
    "-Wno-unused-variable",
    "-Wno-error=non-virtual-dtor",
    "-Wno-error",
]

APEX_AVAILABLE_2 = ['com.android.graphics']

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
// be lost! Modify scripts/gen_vvl_bp.py instead.

package {
    default_applicable_licenses: [{DEFAULT_APPLICABLE_LICENSES}],
}

license {
    name: "external_vulkan-validation-layers_license",
    visibility: [{VISIBILITY}],
    license_kinds: [
{LICENSE_KINDS}    ],
    license_text: [
{LICENSE_TEXT}    ],
}

cc_library_static {
    name: "libvulkan_layer_utils",
    compile_multilib: "both",
    rtti: true,
    srcs: [
{UTILS_SRCS}    ],
    static_libs: [
{STATIC_LIBS_1}    ],
    shared_libs: [
{SHARED_LIBS_1}    ],
    header_libs: [
{HEADER_LIBS_1}    ],
    export_header_lib_headers: [
{EXPORT_HEADER_LIB_HEADERS}    ],
    local_include_dirs: [
{LOCAL_INCLUDE_DIRS_1}    ],
    export_include_dirs: [
{EXPORT_INCLUDE_DIRS}    ],
    cflags: [
{CFLAGS_1}    ],
    sdk_version: "current",
    stl: "libc++_static",
    apex_available: [
{APEX_AVAILABLE_1}    ],
    min_sdk_version: "36",
}

cc_library_shared {
    name: "libVkLayer_khronos_validation",
    compile_multilib: "both",
    rtti: true,
    srcs: [
{VVL_SRCS}    ],
    static_libs: [
{STATIC_LIBS_2}    ],
    shared_libs: [
{SHARED_LIBS_2}    ],
    header_libs: [
{HEADER_LIBS_2}    ],
    local_include_dirs: [
{LOCAL_INCLUDE_DIRS_2}    ],
    cflags: [
{CFLAGS_2}    ],
    sdk_version: "current",
    stl: "libc++_static",
    apex_available: [
{APEX_AVAILABLE_2}    ],
    min_sdk_version: "36",
}
"""


# === Helper functions ===
def expandGlobs(patterns):
    sources = []
    for pattern in patterns:
        fullPattern = os.path.join(TARGET_DIR, pattern)
        files = glob.glob(fullPattern, recursive=True)
        for f in files:
            if os.path.isfile(f) and f.endswith(".cpp"):
                relPath = os.path.relpath(f, TARGET_DIR)
                sources.append(relPath)
    sources.sort()
    return sources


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

    # Verify explicit sources exist and filter out missing files
    existing_utils_srcs = []
    for f in UTILS_SRCS:
        if os.path.exists(os.path.join(TARGET_DIR, f)):
            existing_utils_srcs.append(f)
        else:
            print(f"Skipping non-existent utility source: {f}")

    vvlSrcs = expandGlobs(VVL_GLOB_PATTERNS)

    bpContent = TEMPLATE
    bpContent = bpContent.replace("{APEX_AVAILABLE_2}", genBpStringList(APEX_AVAILABLE_2))
    bpContent = bpContent.replace("{CFLAGS_2}", genBpStringList(CFLAGS_2))
    bpContent = bpContent.replace("{LOCAL_INCLUDE_DIRS_2}", genBpStringList(LOCAL_INCLUDE_DIRS_2))
    bpContent = bpContent.replace("{HEADER_LIBS_2}", genBpStringList(HEADER_LIBS_2))
    bpContent = bpContent.replace("{SHARED_LIBS_2}", genBpStringList(SHARED_LIBS_2))
    bpContent = bpContent.replace("{STATIC_LIBS_2}", genBpStringList(STATIC_LIBS_2))
    bpContent = bpContent.replace("{APEX_AVAILABLE_1}", genBpStringList(APEX_AVAILABLE_1))
    bpContent = bpContent.replace("{CFLAGS_1}", genBpStringList(CFLAGS_1))
    bpContent = bpContent.replace("{EXPORT_INCLUDE_DIRS}", genBpStringList(EXPORT_INCLUDE_DIRS))
    bpContent = bpContent.replace("{LOCAL_INCLUDE_DIRS_1}", genBpStringList(LOCAL_INCLUDE_DIRS_1))
    bpContent = bpContent.replace("{EXPORT_HEADER_LIB_HEADERS}", genBpStringList(EXPORT_HEADER_LIB_HEADERS))
    bpContent = bpContent.replace("{HEADER_LIBS_1}", genBpStringList(HEADER_LIBS_1))
    bpContent = bpContent.replace("{SHARED_LIBS_1}", genBpStringList(SHARED_LIBS_1))
    bpContent = bpContent.replace("{STATIC_LIBS_1}", genBpStringList(STATIC_LIBS_1))
    bpContent = bpContent.replace("{LICENSE_TEXT}", genBpStringList(LICENSE_TEXT))
    bpContent = bpContent.replace("{LICENSE_KINDS}", genBpStringList(LICENSE_KINDS))
    bpContent = bpContent.replace("{VISIBILITY}", genBpStringList(VISIBILITY, is_single_line=True))
    bpContent = bpContent.replace("{DEFAULT_APPLICABLE_LICENSES}", genBpStringList(DEFAULT_APPLICABLE_LICENSES, is_single_line=True))
    bpContent = bpContent.replace("{UTILS_SRCS}", genBpStringList(existing_utils_srcs))
    bpContent = bpContent.replace("{VVL_SRCS}", genBpStringList(vvlSrcs))

    with open(BP_PATH, "w") as f:
        f.write(bpContent)

    try:
        subprocess.run(["bpfmt", "-w", BP_PATH], check=True)
        print(f"Generated and formatted {BP_PATH}")
    except FileNotFoundError:
        print(f"Generated {BP_PATH} (bpfmt not found for formatting)")
    except subprocess.CalledProcessError as e:
        raise SystemExit(f"Failed to format {BP_PATH}: {e}")
