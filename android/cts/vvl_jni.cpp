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

#include <jni.h>
#include <string>
#include <vector>
#include <sstream>
#include <iostream>
#include <android/log.h>
#include "layer_validation_tests.h"
#include "test_framework.h"

#define LOG_TAG "VvlCtsJni"
#define LOGI(...) __android_log_print(ANDROID_LOG_INFO, LOG_TAG, __VA_ARGS__)
#define LOGE(...) __android_log_print(ANDROID_LOG_ERROR, LOG_TAG, __VA_ARGS__)

extern "C" JNIEXPORT void JNICALL
Java_com_android_vvl_test_VvlNativeTest_nativeRunTests(
    JNIEnv *env, jobject thiz, jstring jCommandLineFlags, jstring jCommandLineFilePath, jstring jStdoutFileNamePath) {
    
    const char *commandLineFlags = env->GetStringUTFChars(jCommandLineFlags, nullptr);
    const char *stdoutFileNamePath = env->GetStringUTFChars(jStdoutFileNamePath, nullptr);

    LOGI("Running VVL tests with flags: %s", commandLineFlags);
    LOGI("Redirecting stdout to: %s", stdoutFileNamePath);

    // Redirect stdout to the specified file
    FILE *file = fopen(stdoutFileNamePath, "w");
    if (file) {
        dup2(fileno(file), STDOUT_FILENO);
        dup2(fileno(file), STDERR_FILENO);
        fclose(file);
    } else {
        LOGE("Failed to open stdout file: %s", stdoutFileNamePath);
    }

    // Split command line flags into argv
    std::vector<char *> argv;
    std::vector<char *> allocated_args;
    argv.push_back((char *)"vvl_tests");
    
    std::string flags(commandLineFlags);
    std::istringstream iss(flags);
    std::string s;
    while (iss >> s) {
        char *arg = new char[s.size() + 1];
        strcpy(arg, s.c_str());
        argv.push_back(arg);
        allocated_args.push_back(arg);
    }

    int argc = argv.size();

    // Initialize Google Test
    ::testing::InitGoogleTest(&argc, argv.data());

    // Initialize LunarG Test Framework
    VkTestFramework::InitArgs(&argc, argv.data());

    // Add Global Test Environment (handles glslang and vk::InitCore)
    ::testing::AddGlobalTestEnvironment(new TestEnvironment);

    // Run tests
    int result = RUN_ALL_TESTS();
    LOGI("VVL tests finished with result: %d", result);

    for (char *arg : allocated_args) {
        delete[] arg;
    }

    env->ReleaseStringUTFChars(jCommandLineFlags, commandLineFlags);
    env->ReleaseStringUTFChars(jStdoutFileNamePath, stdoutFileNamePath);
}


