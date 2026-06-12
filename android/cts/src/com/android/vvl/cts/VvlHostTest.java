/*
 * Copyright (C) 2026 The Android Open Source Project
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *      http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */

package com.android.vvl.cts;

import com.android.tradefed.device.DeviceNotAvailableException;
import com.android.tradefed.device.ITestDevice;
import com.android.tradefed.log.LogUtil.CLog;
import com.android.tradefed.metrics.proto.MetricMeasurement.Metric;
import com.android.tradefed.result.ITestInvocationListener;
import com.android.tradefed.result.TestDescription;
import com.android.tradefed.testtype.IDeviceTest;
import com.android.tradefed.testtype.IRemoteTest;
import com.android.tradefed.testtype.junit4.BaseHostJUnit4Test;
import com.android.tradefed.testtype.junit4.DeviceTestRunOptions;
import com.android.tradefed.result.skipped.SkipReason;

import java.io.BufferedReader;
import java.util.Objects;
import java.io.File;
import java.io.FileReader;
import java.io.IOException;
import java.util.HashMap;
import java.util.concurrent.TimeUnit;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

public class VvlHostTest extends BaseHostJUnit4Test implements IDeviceTest, IRemoteTest {

    private static final String TAG = "VvlHostTest";
    private static final String VVL_TEST_PKG_NAME = "com.android.vvl.test";
    private static final String STDOUT_FILE_NAME = "out.txt";
    private static final String OUTPUT_DIRECTORY = "/sdcard";

    ITestDevice mDevice;

    @Override
    public void setDevice(ITestDevice device) {
        mDevice = device;
    }

    private TestDescription createTestDescription(String testName) {
        int indexOfFirstPeriod = testName.indexOf('.');
        if (indexOfFirstPeriod == -1) {
            return new TestDescription(getClass().getCanonicalName(), testName);
        }
        final String packageAndClassName =
                getClass().getCanonicalName() + '.' + testName.substring(0, indexOfFirstPeriod);
        final String methodName = testName.substring(indexOfFirstPeriod + 1);
        return new TestDescription(packageAndClassName, methodName);
    }

    private void parseResults(ITestInvocationListener listener, File stdoutFile) {
        Pattern runPattern = Pattern.compile("\\[ RUN      \\] (\\S+)");
        Pattern okPattern = Pattern.compile("\\[       OK \\] (\\S+) \\((\\d+) ms\\)");
        Pattern failedPattern = Pattern.compile("\\[  FAILED  \\] (\\S+) \\((\\d+) ms\\)");
        Pattern skippedPattern = Pattern.compile("\\[  SKIPPED \\] (\\S+) \\((\\d+) ms\\)");

        int testCount = 0;
        try (BufferedReader reader = new BufferedReader(new FileReader(stdoutFile))) {
            String line;
            while ((line = reader.readLine()) != null) {
                if (line.contains("Running") && line.contains("tests from")) {
                    Pattern countPattern = Pattern.compile("Running (\\d+) tests");
                    Matcher m = countPattern.matcher(line);
                    if (m.find()) {
                        testCount = Integer.parseInt(m.group(1));
                    }
                    break;
                }
            }
        } catch (IOException e) {
            CLog.e(TAG, "Failed to pre-parse log file: %s", e);
        }

        listener.testRunStarted("CtsVvlTestCases", testCount);

        TestDescription currentTest = null;
        try (BufferedReader reader = new BufferedReader(new FileReader(stdoutFile))) {
            String line;
            while ((line = reader.readLine()) != null) {
                Matcher runMatcher = runPattern.matcher(line);
                Matcher okMatcher = okPattern.matcher(line);
                Matcher failedMatcher = failedPattern.matcher(line);
                Matcher skippedMatcher = skippedPattern.matcher(line);

                if (runMatcher.find()) {
                    // Catch the case where a new test started before the previous one finished
                    if (currentTest != null) {
                        listener.testFailed(currentTest, "Test crashed (new test started before previous ended)");
                        listener.testEnded(currentTest, new HashMap<String, Metric>());
                    }
                    currentTest = createTestDescription(runMatcher.group(1));
                    listener.testStarted(currentTest);
                } else if (okMatcher.find()) {
                    if (currentTest != null) {
                        listener.testEnded(currentTest, new HashMap<String, Metric>());
                        currentTest = null;
                    }
                } else if (failedMatcher.find()) {
                    if (currentTest != null) {
                        listener.testFailed(currentTest, "Test failed");
                        listener.testEnded(currentTest, new HashMap<String, Metric>());
                        currentTest = null;
                    }
                } else if (skippedMatcher.find()) {
                    if (currentTest != null) {
                        listener.testIgnored(currentTest);
                        listener.testEnded(currentTest, new HashMap<String, Metric>());
                        currentTest = null;
                    }
                }
            }
        } catch (IOException e) {
            CLog.e(TAG, "Failed to parse log file: %s", e);
        } finally {
            // Guarantees we close out any interrupted test no matter what
            if (currentTest != null) {
                listener.testFailed(currentTest, "Test crashed without finishing");
                listener.testEnded(currentTest, new HashMap<String, Metric>());
                currentTest = null;
            }
            
            // Guarantees we tell Tradefed the run is over, preventing hangs
            listener.testRunEnded(0, new HashMap<String, Metric>());
        }
    }

    private boolean isVirtualDevice() throws DeviceNotAvailableException {
        return Objects.equals(mDevice.getProperty("ro.hardware.virtual_device"), "1");
    }

    private String getExcludeFilter() {
        File expectationsFile;
        try {
            expectationsFile = getTestInformation().getDependencyFile("vvl_test_expectations.txt", false);
        } catch (IOException e) {
            CLog.w(TAG, "Expectations file vvl_test_expectations.txt not found: " + e.getMessage());
            return "";
        }

        StringBuilder filter = new StringBuilder("-");
        try (BufferedReader reader = new BufferedReader(new FileReader(expectationsFile))) {
            String line;
            boolean first = true;
            while ((line = reader.readLine()) != null) {
                line = line.trim();
                if (line.isEmpty() || line.startsWith("#") || line.startsWith("//")) {
                    continue;
                }
                if (!first) {
                    filter.append(":");
                }
                filter.append(line);
                first = false;
            }
        } catch (IOException e) {
            CLog.e(TAG, "Failed to read expectations file: %s", e);
            return "";
        }

        String filterStr = filter.toString();
        
        // Prevent exceeding Android's Intent extra size block limits (~1MB)
        // 500,000 characters is a safe threshold.
        if (filterStr.length() > 500000) {
            throw new RuntimeException(
                    "Exclude filter string length (" + filterStr.length() + ") is too long and may exceed intent size limit. "
                    + "Please re-evaluate the test exclusion strategy.");
        }
        
        if (filterStr.equals("-")) {
            return "";
        }
        return filterStr;
    }

    @Override
    public void run(ITestInvocationListener listener) throws DeviceNotAvailableException {
        if (isVirtualDevice()) {
            CLog.i("Skipping invocation: Running on a virtual device");
            listener.invocationSkipped(new SkipReason("Skip test on virtual devices", ""));
            return;
        }

        mDevice.deleteFile(OUTPUT_DIRECTORY + "/" + STDOUT_FILE_NAME);

        DeviceTestRunOptions opts = new DeviceTestRunOptions(VVL_TEST_PKG_NAME);
        opts.setTestClassName("com.android.vvl.test.VvlTest");
        opts.setTestMethodName("testVvl");
        opts.setMaxTimeToOutputMs(TimeUnit.MINUTES.toMillis(60));

        String excludeFilter = getExcludeFilter();
        if (!excludeFilter.isEmpty()) {
            CLog.i(TAG, "Excluding tests via gtest_filter: " + excludeFilter);
            opts.addInstrumentationArg("gtest_filter", excludeFilter);
        }

        runDeviceTests(opts);

        File stdoutFile = mDevice.pullFile(OUTPUT_DIRECTORY + "/" + STDOUT_FILE_NAME);
        if (stdoutFile != null) {
            parseResults(listener, stdoutFile);
        } else {
            CLog.e(TAG, "Failed to pull stdout file from device");
        }
    }
}
