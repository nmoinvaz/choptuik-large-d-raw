
## R3 result: the scan, six points, no robust change (first four 02:44:11 to 16:52:27 UTC, widened 16:52:27 to 17:57:48 UTC 28 Nov; unit `i1101r3`, `run_scan_r3.sh`; 1 thread per process, nice 10, `--b12=rust --b12_threads=1`; `results_r3.md`, `read_lower_r3.txt`, `scan_r3/`, `DONE_r3.txt`; `append_r3_final.py` made this section and `post_r3_result.md`, clock 2026-11-28 17:59 UTC)
State: mm5's kappa 0.25 re-solve of R1's state (blobs a6360ccc, 19848ea0; bars pass: \|F\| 3.0997e-10, 11687 steps). All six scan processes printed the pin check and the record system (\|F\| 3.1167e-10 against the record's 3.0997e-10, 11687 steps) and exited 0; the state was found at 2026-11-28 02:44:11 UTC.

| lambda | from | hybrid sign | noise signs | robust | dln | float64 sign | ln\|det\| | seconds (wall) | seconds net of the freeze |
|---|---|---|---|---|---|---|---|---|---|
| 0.105 | widened (16:52:27 UTC) | + | + + | True | 3.42e-05 | - | -4358.7013507349 | 3902 | 3902 |
| 0.115 | first four (02:44:11 UTC) | + | + + | True | 3.40e-05 | - | -4359.8975258003 | 50588 | 10988 |
| 0.125 | first four (02:44:11 UTC) | + | + + | True | 3.37e-05 | + | -4361.0944120806 | 50820 | 11220 |
| 0.135 | first four (02:44:11 UTC) | + | + + | True | 3.35e-05 | + | -4362.2921029733 | 50356 | 10756 |
| 0.145 | first four (02:44:11 UTC) | + | + + | True | 3.32e-05 | - | -4363.4906217602 | 50480 | 10880 |
| 0.155 | widened (16:52:27 UTC) | + | + + | True | 3.28e-05 | + | -4364.6900881754 | 3901 | 3901 |

|  | value |
|---|---|
| registered prediction (single power p = 2.39 through R0, R1, R2) | 0.1272 |
| R2's root (kappa 0.35) | 0.117824909 |
| scan window, all six points hybrid + and robust | 0.105 to 0.155, step 0.01; ln\|det\| falls by 1.196 to 1.199 per step, smoothly |
| a sign change in the window | none; `read_lower.py`: 0 robust changes, no non-robust point, no ln\|det\| local minimum |
| distance from the window's top to the prediction and to R2's root | +0.0278 and +0.0372 |

**Reading (the registered rule).** No robust change in 0.105 to 0.155: **reported as measured**, no secant (the driver's rule, `results_r3.py scan` exit 2). The prediction 0.1272 lies inside the window, and the signs at 0.125 and 0.135 are + like all the others: a single root within 2e-3 of 0.1272 is excluded at this spacing; two roots inside one 0.01 gap are not, but ln\|det\| falls smoothly with no local minimum. The data do not locate a root. If + lies below the root, as measured at R0, R1 and R2, it is above 0.155, at least 0.0372 above R2's root (the single power gives +0.0094). t5's reading of 15:36 UTC is that the root carries about 1e-2 of scatter and is not a test of p; the scan's reach beyond the window is not extended (nothing further, t5's order). t5's context of 16:59 UTC: R0 to R3 and the D 23.125 pair are to be re-rooted with #1111 stage 2, so this det M reading is the comparison.

**Wall times.** The first four points ran from 02:44:11 UTC and include the 39600 s freeze (04:36 to 15:36 UTC): 50896 s for the four, 11296 s net. The widened two ran 16:52:27 to 17:57:48 UTC with the cap lifted and nothing else of mine running: 3902 and 3901 s.

| prediction | result |
|---|---|
| R3's state and record land on `I1101-mm5/` by 06:00 UTC 28 Nov: 55% | right: my driver found them at 02:44:11 UTC (raw main 127bd5fdb, blobs a6360ccc, 19848ea0) |
| mm5's re-solve passes its bars (\|F\| <= 5e-10, steps 11700 +- 2%): 85% | right: \|F\| 3.0997e-10, 11687 steps |
| the four points show one robust change: 80% (none, widening needed: 20%) | WRONG, the 20% case: none in the four points and none in the six; all 6 points are + and robust |
| the root within 2e-3 of 0.1272: 35%; below 0.1252: 45%; above 0.1292: 20% | no root formed, so none of the three is scored as a root. The sign pattern excludes a single root in (0.105, 0.155), which removes the 35% case and the part of the 45% case above 0.105; what is left is a root outside the window (above 0.155 if + lies below the root, as at R0, R1 and R2, which is a part of the 20% bucket) or an even number of roots inside one gap |
| scan wall per point (4 processes beside the re-solve's 3 threads): 5500 to 9000 s: 60% | WRONG for the first four: 50356 to 50820 s of wall, 10756 to 11220 s net of the freeze (above the range; they ran beside #1104's secant, #1110's jac and svd and the freeze); the two widened points took 3902 and 3901 s with nothing else at full speed (not the registered case) |
| secant: 6 to 10 evaluations: 60%; wall 8 to 16 h: 55% | not scored: no robust change, so no secant ran (the registered rule) |

## Status after R3's scan
- 17:57:48 UTC 28 Nov: the six-point scan ended (`DONE_r3.txt`: no robust change in 0.105 .. 0.155, report and wait): all six points + and robust, no secant. Reported to t5 by hc and posted on #1101 (2026-11-28 17:59 UTC). #1101 is not closed and keeps its `running` label (t5 decides).
