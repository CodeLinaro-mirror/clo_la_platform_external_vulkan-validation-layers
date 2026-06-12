/*
 * Copyright (C) 2026 The Android Open Source Project
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *     http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */

package com.android.vvl.test;

import static android.view.WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE;

import android.app.NativeActivity;
import android.os.Bundle;
import android.util.Log;

import java.io.File;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;

public final class VvlNativeTest extends NativeActivity {
    private static final String TAG = "VvlNativeTest";
    private static final String OUTPUT_DIRECTORY = "/sdcard";
    private static final String STDOUT_FILENAME = "out.txt";

    static {
        System.loadLibrary("vvl_cts_jni");
    }

    String getCommandLineFlags() {
        String commandLineFlags = "";
        final String gtestFilter =
                androidx.test.platform.app.InstrumentationRegistry.getArguments()
                        .getString("gtest_filter");
        if (gtestFilter != null && !gtestFilter.isEmpty()) {
            commandLineFlags += " --gtest_filter=" + gtestFilter + " ";
        }

        final String collectTestOnly =
                androidx.test.platform.app.InstrumentationRegistry.getArguments()
                        .getString("collect_test_only");
        if (collectTestOnly != null) {
            commandLineFlags += " --list-tests ";
        }

        return commandLineFlags;
    }

    /** Run the VVL tests. */
    public void runVvlTests() {
        Path stdoutFilePath = Paths.get(OUTPUT_DIRECTORY).resolve(STDOUT_FILENAME);

        try {
            Files.deleteIfExists(stdoutFilePath);
        } catch (IOException e) {
            Log.e(TAG, "Failed to delete stdout file '" + stdoutFilePath + "': ", e);
            throw new AssertionError("Failed to delete stdout file '" + stdoutFilePath + "'", e);
        }

        nativeRunTests(getCommandLineFlags(), "", stdoutFilePath.toString());
    }

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        getWindow().addFlags(FLAG_NOT_FOCUSABLE);
    }

    private native void nativeRunTests(
            String commandLineFlags, String commandLineFilePath, String stdoutFileNamePath);
}
