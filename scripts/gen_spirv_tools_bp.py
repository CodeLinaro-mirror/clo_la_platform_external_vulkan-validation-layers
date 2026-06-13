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
import subprocess

# === Target configuration ===
TARGET_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "deps", "SPIRV-Tools",
)
BP_PATH = os.path.join(TARGET_DIR, "Android.bp")

# === Source configuration ===
SRC_ROOTS = [
    "source",
    "source/util",
    "source/val",
    "source/opt",
    "source/link",
]
INCLUDE_EXTENSIONS = [".cpp"]
EXCLUDE_SOURCES = [
    "source/mimalloc.cpp",
    "source/pch_source.cpp",
    "source/opt/pch_source_opt.cpp",
]

# Source roots for each static library
LIB_SPIRV_TOOLS_ROOTS = ["source", "source/util", "source/val"]
LIB_SPIRV_TOOLS_OPT_ROOTS = ["source/opt"]
LIB_SPIRV_TOOLS_LINK_ROOTS = ["source/link"]

# === Template ===
DEFAULT_APPLICABLE_LICENSES = ['external_vulkan-validation-layers_deps_SPIRV-Tools_license']

VISIBILITY = [':__subpackages__']

LICENSE_KINDS = ['SPDX-license-identifier-Apache-2.0']

LICENSE_TEXT = ['LICENSE']

SRCS_1 = [
    "tools/as/as.cpp",
    "tools/io.cpp",
    "tools/util/flags.cpp",
]

CFLAGS_1 = ['-Wno-implicit-fallthrough']

STATIC_LIBS = ['SPIRV-Tools_source_libSPIRV-Tools_a_vvl']

LOCAL_INCLUDE_DIRS_1 = [
    "",
    "include",
]

GENERATED_HEADERS_1 = [
    "SPIRV-Tools_DebugInfo_h_vvl",
    "SPIRV-Tools_NonSemanticShaderDebugInfo100_h_vvl",
    "SPIRV-Tools_OpenCLDebugInfo100_h_vvl",
    "SPIRV-Tools_build-version_inc_vvl",
    "SPIRV-Tools_core_tables_body_vvl",
    "SPIRV-Tools_core_tables_header_vvl",
    "SPIRV-Tools_generators_inc_vvl",
]

HEADER_LIBS_1 = ['SPIRV-Headers-includes_vvl']

CFLAGS_2 = ['-Wno-implicit-fallthrough']

LOCAL_INCLUDE_DIRS_2 = [
    "",
    "include",
]

GENERATED_HEADERS_2 = [
    "SPIRV-Tools_DebugInfo_h_vvl",
    "SPIRV-Tools_NonSemanticShaderDebugInfo100_h_vvl",
    "SPIRV-Tools_OpenCLDebugInfo100_h_vvl",
    "SPIRV-Tools_build-version_inc_vvl",
    "SPIRV-Tools_core_tables_body_vvl",
    "SPIRV-Tools_core_tables_header_vvl",
    "SPIRV-Tools_generators_inc_vvl",
]

EXPORT_INCLUDE_DIRS_1 = ['include']

EXPORT_HEADER_LIB_HEADERS_1 = ['SPIRV-Headers-includes_vvl']

HEADER_LIBS_2 = ['SPIRV-Headers-includes_vvl']

APEX_AVAILABLE_1 = ['com.android.graphics']

SRCS_2 = [
    "utils/Table/*.py",
    "utils/update_build_version.py",
]

SRCS_3 = ['CHANGES']

OUT_1 = ['build-version.inc']

TOOLS_1 = ['SPIRV-Tools_utils_update_build_version_py_vvl']

APEX_AVAILABLE_2 = ['com.android.graphics']

SRCS_4 = [
    "utils/Table/*.py",
    "utils/generate_language_headers.py",
]

SRCS_5 = [':SpirvHeaders_include_spirv_unified1_extinst_opencl_debuginfo_100_grammar_json_vvl']

OUT_2 = ['OpenCLDebugInfo100.h']

TOOLS_2 = ['SPIRV-Tools_utils_generate_language_headers_py_vvl']

APEX_AVAILABLE_3 = ['com.android.graphics']

SRCS_6 = [':SpirvHeaders_include_spirv_unified1_extinst_nonsemantic_shader_debuginfo_100_grammar_json_vvl']

OUT_3 = ['NonSemanticShaderDebugInfo100.h']

TOOLS_3 = ['SPIRV-Tools_utils_generate_language_headers_py_vvl']

APEX_AVAILABLE_4 = ['com.android.graphics']

SRCS_7 = [':SpirvHeaders_include_spirv_unified1_extinst_debuginfo_grammar_json_vvl']

OUT_4 = ['DebugInfo.h']

TOOLS_4 = ['SPIRV-Tools_utils_generate_language_headers_py_vvl']

APEX_AVAILABLE_5 = ['com.android.graphics']

OUT_5 = ['core_tables_header.inc']

APEX_AVAILABLE_6 = ['com.android.graphics']

SRCS_8 = [
    "utils/Table/*.py",
    "utils/ggt.py",
]

SRCS_9 = [
    ":SpirvHeaders_include_spirv_unified1_extinst_arm_motion-engine_100_grammar_json_vvl",
    ":SpirvHeaders_include_spirv_unified1_extinst_debuginfo_grammar_json_vvl",
    ":SpirvHeaders_include_spirv_unified1_extinst_glsl_std_450_grammar_json_vvl",
    ":SpirvHeaders_include_spirv_unified1_extinst_nonsemantic_clspvreflection_grammar_json_vvl",
    ":SpirvHeaders_include_spirv_unified1_extinst_nonsemantic_shader_debuginfo_100_grammar_json_vvl",
    ":SpirvHeaders_include_spirv_unified1_extinst_nonsemantic_vkspreflection_grammar_json_vvl",
    ":SpirvHeaders_include_spirv_unified1_extinst_opencl_debuginfo_100_grammar_json_vvl",
    ":SpirvHeaders_include_spirv_unified1_extinst_opencl_std_100_grammar_json_vvl",
    ":SpirvHeaders_include_spirv_unified1_extinst_spv-amd-gcn-shader_grammar_json_vvl",
    ":SpirvHeaders_include_spirv_unified1_extinst_spv-amd-shader-ballot_grammar_json_vvl",
    ":SpirvHeaders_include_spirv_unified1_extinst_spv-amd-shader-explicit-vertex-parameter_grammar_json_vvl",
    ":SpirvHeaders_include_spirv_unified1_extinst_spv-amd-shader-trinary-minmax_grammar_json_vvl",
    ":SpirvHeaders_include_spirv_unified1_extinst_tosa_001000_1_grammar_json_vvl",
    ":SpirvHeaders_include_spirv_unified1_spirv_core_grammar_json_vvl",
]

OUT_6 = [
    "n2s/core_tables_body.inc",
    "n2s/core_tables_header.inc",
]

TOOLS_5 = ['SPIRV-Tools_utils_ggt_py_vvl']

APEX_AVAILABLE_7 = ['com.android.graphics']

OUT_7 = ['core_tables_body.inc']

APEX_AVAILABLE_8 = ['com.android.graphics']

SRCS_10 = [
    "utils/Table/*.py",
    "utils/generate_registry_tables.py",
]

SRCS_11 = [':SpirvHeaders_include_spirv_spir-v_xml_vvl']

OUT_8 = ['generators.inc']

TOOLS_6 = ['SPIRV-Tools_utils_generate_registry_tables_py_vvl']

APEX_AVAILABLE_9 = ['com.android.graphics']

CFLAGS_3 = ['-Wno-implicit-fallthrough']

LOCAL_INCLUDE_DIRS_3 = [
    "",
    "include",
]

GENERATED_HEADERS_3 = [
    "SPIRV-Tools_DebugInfo_h_vvl",
    "SPIRV-Tools_NonSemanticShaderDebugInfo100_h_vvl",
    "SPIRV-Tools_OpenCLDebugInfo100_h_vvl",
    "SPIRV-Tools_build-version_inc_vvl",
    "SPIRV-Tools_core_tables_body_vvl",
    "SPIRV-Tools_core_tables_header_vvl",
    "SPIRV-Tools_generators_inc_vvl",
]

EXPORT_INCLUDE_DIRS_2 = ['include']

EXPORT_HEADER_LIB_HEADERS_2 = ['SPIRV-Headers-includes_vvl']

HEADER_LIBS_3 = ['SPIRV-Headers-includes_vvl']

APEX_AVAILABLE_10 = ['com.android.graphics']

CFLAGS_4 = ['-Wno-implicit-fallthrough']

LOCAL_INCLUDE_DIRS_4 = [
    "",
    "include",
]

GENERATED_HEADERS_4 = [
    "SPIRV-Tools_DebugInfo_h_vvl",
    "SPIRV-Tools_NonSemanticShaderDebugInfo100_h_vvl",
    "SPIRV-Tools_OpenCLDebugInfo100_h_vvl",
    "SPIRV-Tools_build-version_inc_vvl",
    "SPIRV-Tools_core_tables_body_vvl",
    "SPIRV-Tools_core_tables_header_vvl",
    "SPIRV-Tools_generators_inc_vvl",
]

EXPORT_INCLUDE_DIRS_3 = ['include']

EXPORT_HEADER_LIB_HEADERS_3 = ['SPIRV-Headers-includes_vvl']

HEADER_LIBS_4 = ['SPIRV-Headers-includes_vvl']

APEX_AVAILABLE_11 = ['com.android.graphics']

EXPORT_INCLUDE_DIRS_4 = ['include']

APEX_AVAILABLE_12 = ['com.android.graphics']

HEADER_LIBS_5 = ['SPIRV-Headers-includes-unified1_vvl']

GENERATED_HEADERS_5 = [
    "SPIRV-Tools_core_tables_body_vvl",
    "SPIRV-Tools_core_tables_header_vvl",
]

EXPORT_INCLUDE_DIRS_5 = ['.']

EXPORT_HEADER_LIB_HEADERS_4 = ['SPIRV-Headers-includes-unified1_vvl']

EXPORT_GENERATED_HEADERS = [
    "SPIRV-Tools_core_tables_body_vvl",
    "SPIRV-Tools_core_tables_header_vvl",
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
// be lost! Modify scripts/gen_spirv_tools_bp.py instead.

package {
    default_applicable_licenses: [{DEFAULT_APPLICABLE_LICENSES}],
}

license {
    name: "external_vulkan-validation-layers_deps_SPIRV-Tools_license",
    visibility: [{VISIBILITY}],
    license_kinds: [{LICENSE_KINDS}],
    license_text: [{LICENSE_TEXT}],
}

cc_binary_host {
    name: "spirv-as_vvl",
    srcs: [
{SRCS_1}    ],
    cflags: [{CFLAGS_1}],
    static_libs: [{STATIC_LIBS}],
    local_include_dirs: [
{LOCAL_INCLUDE_DIRS_1}    ],
    generated_headers: [
{GENERATED_HEADERS_1}    ],
    header_libs: [{HEADER_LIBS_1}],
}

cc_library_static {
    name: "SPIRV-Tools_source_libSPIRV-Tools_a_vvl",
    srcs: [
{LIB_SPIRV_TOOLS_SRCS}    ],
    cflags: [{CFLAGS_2}],
    local_include_dirs: [
{LOCAL_INCLUDE_DIRS_2}    ],
    generated_headers: [
{GENERATED_HEADERS_2}    ],
    export_include_dirs: [{EXPORT_INCLUDE_DIRS_1}],
    export_header_lib_headers: [{EXPORT_HEADER_LIB_HEADERS_1}],
    vendor_available: true,
    host_supported: true,
    sdk_version: "current",
    stl: "c++_static",
    header_libs: [{HEADER_LIBS_2}],
    apex_available: [
{APEX_AVAILABLE_1}    ],
    min_sdk_version: "36",
}

python_binary_host {
    name: "SPIRV-Tools_utils_update_build_version_py_vvl",
    main: "utils/update_build_version.py",
    srcs: [
{SRCS_2}    ],
}

cc_genrule {
    name: "SPIRV-Tools_build-version_inc_vvl",
    cmd: "python3 $(location) $(location CHANGES) $(location build-version.inc)",
    srcs: [{SRCS_3}],
    out: [{OUT_1}],
    tools: [{TOOLS_1}],
    vendor_available: true,
    host_supported: true,
    sdk_version: "current",
    apex_available: [
{APEX_AVAILABLE_2}    ],
}

python_binary_host {
    name: "SPIRV-Tools_utils_generate_language_headers_py_vvl",
    main: "utils/generate_language_headers.py",
    srcs: [
{SRCS_4}    ],
}

cc_genrule {
    name: "SPIRV-Tools_OpenCLDebugInfo100_h_vvl",
    cmd: "python3 $(location) --extinst-grammar=$(location :SpirvHeaders_include_spirv_unified1_extinst_opencl_debuginfo_100_grammar_json_vvl) --extinst-output-path=$(location OpenCLDebugInfo100.h)",
    srcs: [{SRCS_5}],
    out: [{OUT_2}],
    tools: [{TOOLS_2}],
    vendor_available: true,
    host_supported: true,
    sdk_version: "current",
    apex_available: [
{APEX_AVAILABLE_3}    ],
}

cc_genrule {
    name: "SPIRV-Tools_NonSemanticShaderDebugInfo100_h_vvl",
    cmd: "python3 $(location) --extinst-grammar=$(location :SpirvHeaders_include_spirv_unified1_extinst_nonsemantic_shader_debuginfo_100_grammar_json_vvl) --extinst-output-path=$(location NonSemanticShaderDebugInfo100.h)",
    srcs: [{SRCS_6}],
    out: [{OUT_3}],
    tools: [{TOOLS_3}],
    vendor_available: true,
    host_supported: true,
    sdk_version: "current",
    apex_available: [
{APEX_AVAILABLE_4}    ],
}

cc_genrule {
    name: "SPIRV-Tools_DebugInfo_h_vvl",
    cmd: "python3 $(location) --extinst-grammar=$(location :SpirvHeaders_include_spirv_unified1_extinst_debuginfo_grammar_json_vvl) --extinst-output-path=$(location DebugInfo.h)",
    srcs: [{SRCS_7}],
    out: [{OUT_4}],
    tools: [{TOOLS_4}],
    vendor_available: true,
    host_supported: true,
    sdk_version: "current",
    apex_available: [
{APEX_AVAILABLE_5}    ],
}

cc_genrule {
    name: "SPIRV-Tools_core_tables_header_vvl",
    cmd: "cp $(in) $(out)",
    srcs: [":SPIRV-Tools_n2s_core_tables_body_inc_vvl{n2s/core_tables_header.inc}"],
    out: [{OUT_5}],
    vendor_available: true,
    host_supported: true,
    sdk_version: "current",
    apex_available: [
{APEX_AVAILABLE_6}    ],
}

python_binary_host {
    name: "SPIRV-Tools_utils_ggt_py_vvl",
    main: "utils/ggt.py",
    srcs: [
{SRCS_8}    ],
}

cc_genrule {
    name: "SPIRV-Tools_n2s_core_tables_body_inc_vvl",
    cmd: "python3 $(location) --core-tables-body-output=$(location n2s/core_tables_body.inc) --core-tables-header-output=$(location n2s/core_tables_header.inc) --spirv-core-grammar=$(location :SpirvHeaders_include_spirv_unified1_spirv_core_grammar_json_vvl) --extinst=,$(location :SpirvHeaders_include_spirv_unified1_extinst_glsl_std_450_grammar_json_vvl) --extinst=,$(location :SpirvHeaders_include_spirv_unified1_extinst_opencl_std_100_grammar_json_vvl) --extinst=CLDEBUG100_,$(location :SpirvHeaders_include_spirv_unified1_extinst_opencl_debuginfo_100_grammar_json_vvl) --extinst=SHDEBUG100_,$(location :SpirvHeaders_include_spirv_unified1_extinst_nonsemantic_shader_debuginfo_100_grammar_json_vvl) --extinst=,$(location :SpirvHeaders_include_spirv_unified1_extinst_spv-amd-shader-explicit-vertex-parameter_grammar_json_vvl) --extinst=,$(location :SpirvHeaders_include_spirv_unified1_extinst_spv-amd-shader-trinary-minmax_grammar_json_vvl) --extinst=,$(location :SpirvHeaders_include_spirv_unified1_extinst_spv-amd-gcn-shader_grammar_json_vvl) --extinst=,$(location :SpirvHeaders_include_spirv_unified1_extinst_spv-amd-shader-ballot_grammar_json_vvl) --extinst=,$(location :SpirvHeaders_include_spirv_unified1_extinst_debuginfo_grammar_json_vvl) --extinst=,$(location :SpirvHeaders_include_spirv_unified1_extinst_nonsemantic_clspvreflection_grammar_json_vvl) --extinst=,$(location :SpirvHeaders_include_spirv_unified1_extinst_nonsemantic_vkspreflection_grammar_json_vvl) --extinst=TOSA_,$(location :SpirvHeaders_include_spirv_unified1_extinst_tosa_001000_1_grammar_json_vvl) --extinst=,$(location :SpirvHeaders_include_spirv_unified1_extinst_arm_motion-engine_100_grammar_json_vvl)",
    srcs: [
{SRCS_9}    ],
    out: [
{OUT_6}    ],
    tools: [{TOOLS_5}],
    vendor_available: true,
    host_supported: true,
    sdk_version: "current",
    apex_available: [
{APEX_AVAILABLE_7}    ],
}

cc_genrule {
    name: "SPIRV-Tools_core_tables_body_vvl",
    cmd: "cp $(in) $(out)",
    srcs: [":SPIRV-Tools_n2s_core_tables_body_inc_vvl{n2s/core_tables_body.inc}"],
    out: [{OUT_7}],
    vendor_available: true,
    host_supported: true,
    sdk_version: "current",
    apex_available: [
{APEX_AVAILABLE_8}    ],
}

python_binary_host {
    name: "SPIRV-Tools_utils_generate_registry_tables_py_vvl",
    main: "utils/generate_registry_tables.py",
    srcs: [
{SRCS_10}    ],
}

cc_genrule {
    name: "SPIRV-Tools_generators_inc_vvl",
    cmd: "python3 $(location) --xml=$(location :SpirvHeaders_include_spirv_spir-v_xml_vvl) --generator-output=$(location generators.inc)",
    srcs: [{SRCS_11}],
    out: [{OUT_8}],
    tools: [{TOOLS_6}],
    vendor_available: true,
    host_supported: true,
    sdk_version: "current",
    apex_available: [
{APEX_AVAILABLE_9}    ],
}

cc_library_static {
    name: "SPIRV-Tools_source_opt_libSPIRV-Tools-opt_a_vvl",
    srcs: [
{LIB_SPIRV_TOOLS_OPT_SRCS}    ],
    cflags: [{CFLAGS_3}],
    local_include_dirs: [
{LOCAL_INCLUDE_DIRS_3}    ],
    generated_headers: [
{GENERATED_HEADERS_3}    ],
    export_include_dirs: [{EXPORT_INCLUDE_DIRS_2}],
    export_header_lib_headers: [{EXPORT_HEADER_LIB_HEADERS_2}],
    vendor_available: true,
    sdk_version: "current",
    stl: "c++_static",
    header_libs: [{HEADER_LIBS_3}],
    apex_available: [
{APEX_AVAILABLE_10}    ],
    min_sdk_version: "36",
}

cc_library_static {
    name: "SPIRV-Tools_source_link_libSPIRV-Tools-link_a_vvl",
    srcs: [
{LIB_SPIRV_TOOLS_LINK_SRCS}    ],
    cflags: [{CFLAGS_4}],
    local_include_dirs: [
{LOCAL_INCLUDE_DIRS_4}    ],
    generated_headers: [
{GENERATED_HEADERS_4}    ],
    export_include_dirs: [{EXPORT_INCLUDE_DIRS_3}],
    export_header_lib_headers: [{EXPORT_HEADER_LIB_HEADERS_3}],
    vendor_available: true,
    sdk_version: "current",
    stl: "c++_static",
    header_libs: [{HEADER_LIBS_4}],
    apex_available: [
{APEX_AVAILABLE_11}    ],
    min_sdk_version: "36",
}

cc_library_headers {
    name: "SPIRV-Tools-includes_vvl",
    export_include_dirs: [{EXPORT_INCLUDE_DIRS_4}],
    vendor_available: true,
    host_supported: true,
    sdk_version: "current",
    apex_available: [
{APEX_AVAILABLE_12}    ],
    min_sdk_version: "36",
}

cc_library_headers {
    name: "SPIRV-Tools-sources_vvl",
    header_libs: [{HEADER_LIBS_5}],
    generated_headers: [
{GENERATED_HEADERS_5}    ],
    export_include_dirs: [{EXPORT_INCLUDE_DIRS_5}],
    export_header_lib_headers: [{EXPORT_HEADER_LIB_HEADERS_4}],
    export_generated_headers: [
{EXPORT_GENERATED_HEADERS}    ],
    vendor_available: true,
    sdk_version: "current",
}
"""


# === Helper functions ===
def getSourceFiles(srcRoots):
    sources = []
    for srcRoot in srcRoots:
        baseDir = os.path.join(TARGET_DIR, srcRoot)
        if not os.path.exists(baseDir):
            continue
        for f in sorted(os.listdir(baseDir)):
            absPath = os.path.join(baseDir, f)
            if not os.path.isfile(absPath):
                continue
            ext = os.path.splitext(f)[1]
            if ext not in INCLUDE_EXTENSIONS:
                continue
            relPath = os.path.join(srcRoot, f)
            if relPath in EXCLUDE_SOURCES:
                continue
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
        raise SystemExit(f"Error: Target directory {TARGET_DIR} does not exist.")

    libSpirvToolsSrcs = getSourceFiles(LIB_SPIRV_TOOLS_ROOTS)
    libSpirvToolsOptSrcs = getSourceFiles(LIB_SPIRV_TOOLS_OPT_ROOTS)
    libSpirvToolsLinkSrcs = getSourceFiles(LIB_SPIRV_TOOLS_LINK_ROOTS)

    bpContent = TEMPLATE
    bpContent = bpContent.replace("{EXPORT_GENERATED_HEADERS}", genBpStringList(EXPORT_GENERATED_HEADERS))
    bpContent = bpContent.replace("{EXPORT_HEADER_LIB_HEADERS_4}", genBpStringList(EXPORT_HEADER_LIB_HEADERS_4, is_single_line=True))
    bpContent = bpContent.replace("{EXPORT_INCLUDE_DIRS_5}", genBpStringList(EXPORT_INCLUDE_DIRS_5, is_single_line=True))
    bpContent = bpContent.replace("{GENERATED_HEADERS_5}", genBpStringList(GENERATED_HEADERS_5))
    bpContent = bpContent.replace("{HEADER_LIBS_5}", genBpStringList(HEADER_LIBS_5, is_single_line=True))
    bpContent = bpContent.replace("{APEX_AVAILABLE_12}", genBpStringList(APEX_AVAILABLE_12))
    bpContent = bpContent.replace("{EXPORT_INCLUDE_DIRS_4}", genBpStringList(EXPORT_INCLUDE_DIRS_4, is_single_line=True))
    bpContent = bpContent.replace("{APEX_AVAILABLE_11}", genBpStringList(APEX_AVAILABLE_11))
    bpContent = bpContent.replace("{HEADER_LIBS_4}", genBpStringList(HEADER_LIBS_4, is_single_line=True))
    bpContent = bpContent.replace("{EXPORT_HEADER_LIB_HEADERS_3}", genBpStringList(EXPORT_HEADER_LIB_HEADERS_3, is_single_line=True))
    bpContent = bpContent.replace("{EXPORT_INCLUDE_DIRS_3}", genBpStringList(EXPORT_INCLUDE_DIRS_3, is_single_line=True))
    bpContent = bpContent.replace("{GENERATED_HEADERS_4}", genBpStringList(GENERATED_HEADERS_4))
    bpContent = bpContent.replace("{LOCAL_INCLUDE_DIRS_4}", genBpStringList(LOCAL_INCLUDE_DIRS_4))
    bpContent = bpContent.replace("{CFLAGS_4}", genBpStringList(CFLAGS_4, is_single_line=True))
    bpContent = bpContent.replace("{APEX_AVAILABLE_10}", genBpStringList(APEX_AVAILABLE_10))
    bpContent = bpContent.replace("{HEADER_LIBS_3}", genBpStringList(HEADER_LIBS_3, is_single_line=True))
    bpContent = bpContent.replace("{EXPORT_HEADER_LIB_HEADERS_2}", genBpStringList(EXPORT_HEADER_LIB_HEADERS_2, is_single_line=True))
    bpContent = bpContent.replace("{EXPORT_INCLUDE_DIRS_2}", genBpStringList(EXPORT_INCLUDE_DIRS_2, is_single_line=True))
    bpContent = bpContent.replace("{GENERATED_HEADERS_3}", genBpStringList(GENERATED_HEADERS_3))
    bpContent = bpContent.replace("{LOCAL_INCLUDE_DIRS_3}", genBpStringList(LOCAL_INCLUDE_DIRS_3))
    bpContent = bpContent.replace("{CFLAGS_3}", genBpStringList(CFLAGS_3, is_single_line=True))
    bpContent = bpContent.replace("{APEX_AVAILABLE_9}", genBpStringList(APEX_AVAILABLE_9))
    bpContent = bpContent.replace("{TOOLS_6}", genBpStringList(TOOLS_6, is_single_line=True))
    bpContent = bpContent.replace("{OUT_8}", genBpStringList(OUT_8, is_single_line=True))
    bpContent = bpContent.replace("{SRCS_11}", genBpStringList(SRCS_11, is_single_line=True))
    bpContent = bpContent.replace("{SRCS_10}", genBpStringList(SRCS_10))
    bpContent = bpContent.replace("{APEX_AVAILABLE_8}", genBpStringList(APEX_AVAILABLE_8))
    bpContent = bpContent.replace("{OUT_7}", genBpStringList(OUT_7, is_single_line=True))
    bpContent = bpContent.replace("{APEX_AVAILABLE_7}", genBpStringList(APEX_AVAILABLE_7))
    bpContent = bpContent.replace("{TOOLS_5}", genBpStringList(TOOLS_5, is_single_line=True))
    bpContent = bpContent.replace("{OUT_6}", genBpStringList(OUT_6))
    bpContent = bpContent.replace("{SRCS_9}", genBpStringList(SRCS_9))
    bpContent = bpContent.replace("{SRCS_8}", genBpStringList(SRCS_8))
    bpContent = bpContent.replace("{APEX_AVAILABLE_6}", genBpStringList(APEX_AVAILABLE_6))
    bpContent = bpContent.replace("{OUT_5}", genBpStringList(OUT_5, is_single_line=True))
    bpContent = bpContent.replace("{APEX_AVAILABLE_5}", genBpStringList(APEX_AVAILABLE_5))
    bpContent = bpContent.replace("{TOOLS_4}", genBpStringList(TOOLS_4, is_single_line=True))
    bpContent = bpContent.replace("{OUT_4}", genBpStringList(OUT_4, is_single_line=True))
    bpContent = bpContent.replace("{SRCS_7}", genBpStringList(SRCS_7, is_single_line=True))
    bpContent = bpContent.replace("{APEX_AVAILABLE_4}", genBpStringList(APEX_AVAILABLE_4))
    bpContent = bpContent.replace("{TOOLS_3}", genBpStringList(TOOLS_3, is_single_line=True))
    bpContent = bpContent.replace("{OUT_3}", genBpStringList(OUT_3, is_single_line=True))
    bpContent = bpContent.replace("{SRCS_6}", genBpStringList(SRCS_6, is_single_line=True))
    bpContent = bpContent.replace("{APEX_AVAILABLE_3}", genBpStringList(APEX_AVAILABLE_3))
    bpContent = bpContent.replace("{TOOLS_2}", genBpStringList(TOOLS_2, is_single_line=True))
    bpContent = bpContent.replace("{OUT_2}", genBpStringList(OUT_2, is_single_line=True))
    bpContent = bpContent.replace("{SRCS_5}", genBpStringList(SRCS_5, is_single_line=True))
    bpContent = bpContent.replace("{SRCS_4}", genBpStringList(SRCS_4))
    bpContent = bpContent.replace("{APEX_AVAILABLE_2}", genBpStringList(APEX_AVAILABLE_2))
    bpContent = bpContent.replace("{TOOLS_1}", genBpStringList(TOOLS_1, is_single_line=True))
    bpContent = bpContent.replace("{OUT_1}", genBpStringList(OUT_1, is_single_line=True))
    bpContent = bpContent.replace("{SRCS_3}", genBpStringList(SRCS_3, is_single_line=True))
    bpContent = bpContent.replace("{SRCS_2}", genBpStringList(SRCS_2))
    bpContent = bpContent.replace("{APEX_AVAILABLE_1}", genBpStringList(APEX_AVAILABLE_1))
    bpContent = bpContent.replace("{HEADER_LIBS_2}", genBpStringList(HEADER_LIBS_2, is_single_line=True))
    bpContent = bpContent.replace("{EXPORT_HEADER_LIB_HEADERS_1}", genBpStringList(EXPORT_HEADER_LIB_HEADERS_1, is_single_line=True))
    bpContent = bpContent.replace("{EXPORT_INCLUDE_DIRS_1}", genBpStringList(EXPORT_INCLUDE_DIRS_1, is_single_line=True))
    bpContent = bpContent.replace("{GENERATED_HEADERS_2}", genBpStringList(GENERATED_HEADERS_2))
    bpContent = bpContent.replace("{LOCAL_INCLUDE_DIRS_2}", genBpStringList(LOCAL_INCLUDE_DIRS_2))
    bpContent = bpContent.replace("{CFLAGS_2}", genBpStringList(CFLAGS_2, is_single_line=True))
    bpContent = bpContent.replace("{HEADER_LIBS_1}", genBpStringList(HEADER_LIBS_1, is_single_line=True))
    bpContent = bpContent.replace("{GENERATED_HEADERS_1}", genBpStringList(GENERATED_HEADERS_1))
    bpContent = bpContent.replace("{LOCAL_INCLUDE_DIRS_1}", genBpStringList(LOCAL_INCLUDE_DIRS_1))
    bpContent = bpContent.replace("{STATIC_LIBS}", genBpStringList(STATIC_LIBS, is_single_line=True))
    bpContent = bpContent.replace("{CFLAGS_1}", genBpStringList(CFLAGS_1, is_single_line=True))
    bpContent = bpContent.replace("{SRCS_1}", genBpStringList(SRCS_1))
    bpContent = bpContent.replace("{LICENSE_TEXT}", genBpStringList(LICENSE_TEXT, is_single_line=True))
    bpContent = bpContent.replace("{LICENSE_KINDS}", genBpStringList(LICENSE_KINDS, is_single_line=True))
    bpContent = bpContent.replace("{VISIBILITY}", genBpStringList(VISIBILITY, is_single_line=True))
    bpContent = bpContent.replace("{DEFAULT_APPLICABLE_LICENSES}", genBpStringList(DEFAULT_APPLICABLE_LICENSES, is_single_line=True))
    bpContent = bpContent.replace(
        "{LIB_SPIRV_TOOLS_SRCS}", genBpStringList(libSpirvToolsSrcs)
    )
    bpContent = bpContent.replace(
        "{LIB_SPIRV_TOOLS_OPT_SRCS}", genBpStringList(libSpirvToolsOptSrcs)
    )
    bpContent = bpContent.replace(
        "{LIB_SPIRV_TOOLS_LINK_SRCS}", genBpStringList(libSpirvToolsLinkSrcs)
    )

    with open(BP_PATH, "w") as f:
        f.write(bpContent)

    try:
        subprocess.run(["bpfmt", "-w", BP_PATH], check=True)
        print(f"Generated and formatted {BP_PATH}")
    except FileNotFoundError:
        print(f"Generated {BP_PATH} (bpfmt not found for formatting)")
    except subprocess.CalledProcessError as e:
        raise SystemExit(f"Failed to format {BP_PATH}: {e}")
