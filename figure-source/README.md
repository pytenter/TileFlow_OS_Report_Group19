# TileFlow OS diagrams

The eight illustrations in Section 2 are vector PDFs. The LaTeX build reads them from diagrams/ and needs no Python installation.

To edit a diagram, change the corresponding function in figure-source/render.py and run the following commands from the report directory.

    python3 -m pip install reportlab
    python3 figure-source/render.py

The script uses Arial or Liberation Sans if available, with Helvetica as a fallback. Check text positions if changing fonts. It writes only the eight PDFs in diagrams/. Recompile main.tex twice with XeLaTeX.

| Diagram | Section | Function | Subject |
| --- | --- | --- | --- |
| 1 | 2.2 | admission | Admission checks, persistent publication and queue insertion |
| 2 | 2.3 | halo | Interior tile, two-pixel border and 5 × 5 kernel, drawn schematically |
| 3 | 2.5 | dispatch | The recorded dispatch in Section 4.3 |
| 4 | 2.6 | retry | Final reply check and the two attempts in the defense trace |
| 5 | 2.8 | recovery | Journal checks and resumption of an active job |
| 6 | 2.9 | restore | Whole-image restoration by the independent control service |
| 7 | 2.10 | cache | Illustrative A through Q, then A again, separate from Table 17 |
| 8 | 2.11 | deadlock | The three-thread cycle and the safe alternative in Section 4.12 |

Visual reference: [Screen-Agent report figures](https://github.com/pytenter/Screen-Agent/tree/main/figure-source), especially the stack, turn loop and control paths. The new drawings and rendering code were created for TileFlow OS. The diagrams have a separate counter so the original figure citations remain valid.
