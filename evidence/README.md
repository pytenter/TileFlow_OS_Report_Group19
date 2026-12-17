# Experimental data for the seventh edition

The Linux runs used source revision 897cc99 and the archived Group 19 test records on 16 December 2026. The separate allocation probe ran on 17 December.

* trials.csv contains 18 observations from 02_Test_and_Acceptance/checks/trials.csv. Each bar in Diagram 20 is the median of three runs. The mean bar uses the average of three job turnaround times within each run.
* observations.json contains the storage layout from checks/storage.json, the job 1 tile 6 events from events.csv and the two attempts from checks/acceptance.json. Times are in milliseconds relative to event 1. Attempt start and end times describe different observations from dispatch and commit.
* recycle.csv reports a separate disk-module probe on macOS 26.6 arm64 with Apple Clang 21, SDK 26.5, C++17. File size is 635,084 bytes. The disk image contains only the root, /jobs, /jobs/1 and at most one test file. This test exercises the submitted disk implementation. It does not run the Linux server.

## Reproduce the disk probe

With a C++17 compiler, start in 01_Source_and_Run from the submission package. Replace REPORT with the path to the extracted LaTeX directory.

    REPORT=/path/to/report
    sh "$REPORT/evidence/run.sh" > observed.csv
    diff -u "$REPORT/evidence/recycle.csv" observed.csv

The script creates a private temporary image and removes it on exit. It checks the input size, payloads, free inode counts, bitmap after deletion and reuse of the same inode and all payload and index addresses. Different allocation policies could choose other free addresses. The test describes this revision only.

On macOS the build includes compat.hpp to provide an aborting stub for the Linux renameat2 call in the unused offline copier. The probe never calls that copier. It also suppresses the platform-specific dev_t narrowing diagnostic. No source file in the submission is edited. If the local Apple tools select the wrong SDK, select the installed SDK before compiling. On the recorded machine we used

    export SDKROOT=/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk

For the full server evidence run python3 verify_evidence.py from the separately supplied 02_Test_and_Acceptance directory.
