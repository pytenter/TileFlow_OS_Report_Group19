# TileFlow OS diagrams

The 22 illustrations in Sections 2–4 are vector PDFs. The LaTeX build reads them from diagrams/ and needs no Python installation.

To edit a diagram, change the corresponding function in figure-source/render.py and run the following commands from the report directory.

    python3 -m pip install reportlab
    python3 figure-source/render.py

The script uses Arial or Liberation Sans if available, with Helvetica as a fallback. Check text positions if changing fonts. It writes only the 22 PDFs in diagrams/. Recompile main.tex twice with XeLaTeX.

| Diagram | Section | Function | Subject |
| --- | --- | --- | --- |
| 1 | 2.2 | admission | Admission checks, persistent publication and queue insertion |
| 2 | 2.3 | halo | Interior tile, two-pixel border and 5 × 5 kernel, drawn schematically |
| 3 | 2.5 | dispatch | The recorded dispatch in Section 4.3 |
| 4 | 2.6 | retry | Final reply check and the two attempts in the defense trace |
| 5 | 2.7 | addresses | Source inode and bitmap in a 16 MiB image |
| 6 | 2.8 | recovery | Journal checks and resumption of an active job |
| 7 | 2.9 | restore | Whole-image restoration by the independent control service |
| 8 | 2.10 | cache | Illustrative A through Q, then A again, separate from Table 21 |
| 9 | 2.11 | deadlock | The three-thread cycle and the safe alternative in Section 4.12 |
| 10 | 3.1 | build_checks | Linux build and CTest checks |
| 11 | 3.2 | launch_paths | Disk initialization, reopening and browser connections |
| 12 | 3.3 | demo_lanes | Two-account priority demonstration |
| 13 | 3.4 | benchmark_gate | Eligibility of each scheduling trial |
| 14 | 4.1 | state_transfer | Idle delta and full response sizes |
| 15 | 4.2 | access_tests | Two direct access checks |
| 16 | 4.4 | retries | Event sequences for two interrupted tiles |
| 17 | 4.4 | trace_timing | Retry intervals for job 1, tile 6 |
| 18 | 4.6 | release | File, directory and index blocks released |
| 19 | 4.8 | disk_limits | Tile and final image write failures |
| 20 | 4.9 | policy_panel | Six policies across 18 runs |
| 21 | 4.11 | fifo_faults | FIFO order and the final five page accesses |
| 22 | 4.14 | evidence_checks | Serial and parallel output checks |

The renderer reads the CSV and JSON files from ../evidence relative to this source folder. Keep those inputs with the project. See the [experiment notes](../evidence/README.md).

Visual reference: [Screen-Agent report figures](https://github.com/pytenter/Screen-Agent/tree/main/figure-source), especially the stack, turn loop and control paths. The new drawings and rendering code were created for TileFlow OS. The diagrams have a separate counter so the original figure citations remain valid.
