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
    "deps", "Vulkan-Headers",
)
BP_PATH = os.path.join(TARGET_DIR, "Android.bp")

# === Template ===
EXPORT_INCLUDE_DIRS = ['include']

APEX_AVAILABLE = ['com.android.graphics']

SRCS = ['registry/vk.xml']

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
// be lost! Modify scripts/gen_vulkan_headers_bp.py instead.

cc_library_headers {
    name: "vulkan_headers_vvl",
    export_include_dirs: [{EXPORT_INCLUDE_DIRS}],
    vendor_available: true,
    host_supported: true,
    sdk_version: "24",
    apex_available: [
{APEX_AVAILABLE}    ],
    min_sdk_version: "36",
}

filegroup {
    name: "vulkan_headers_registry_vvl",
    srcs: [{SRCS}],
}
"""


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

    with open(BP_PATH, "w") as f:
        bp_content = TEMPLATE
        bp_content = bp_content.replace("{SRCS}", genBpStringList(SRCS, is_single_line=True))
        bp_content = bp_content.replace("{APEX_AVAILABLE}", genBpStringList(APEX_AVAILABLE))
        bp_content = bp_content.replace("{EXPORT_INCLUDE_DIRS}", genBpStringList(EXPORT_INCLUDE_DIRS, is_single_line=True))
        f.write(bp_content)

    try:
        subprocess.run(["bpfmt", "-w", BP_PATH], check=True)
        print(f"Generated and formatted {BP_PATH}")
    except FileNotFoundError:
        print(f"Generated {BP_PATH} (bpfmt not found for formatting)")
    except subprocess.CalledProcessError as e:
        raise SystemExit(f"Failed to format {BP_PATH}: {e}")
