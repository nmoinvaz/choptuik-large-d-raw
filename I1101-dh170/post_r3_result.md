**dh170: R3 (kappa 0.25), the scan: six points 0.105 to 0.155, all + and robust, no robust change, no secant** (2026-11-28 17:59 UTC by the clock)

R3's state: mm5's kappa 0.25 re-solve of R1's state (`I1101-mm5/`, blobs a6360ccc, 19848ea0, raw main 127bd5fdb); bars pass (\|F\| 3.0997e-10, 11687 steps). Scanner `d18_secant.py` 9706e506 at d4b6b6ce, Rust block 12, 1 thread per process, nice 10; every process printed the record system. The first four points ran from 02:44:11 UTC 28 Nov; the widening to 0.105 and 0.155 (t5's order, nothing further) ran 16:52:27 to 17:57:48 UTC.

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

- **Registered reading: no robust change in 0.105 to 0.155, reported as measured; no secant ran.** The prediction 0.1272 is inside the window and the signs at 0.125 and 0.135 are +: a single root within 2e-3 of 0.1272 is excluded at this spacing. Two roots inside one 0.01 gap are not excluded, but ln\|det\| falls smoothly with no local minimum.
- The data do not locate a root. If + lies below the root, as measured at R0, R1 and R2, it is above 0.155, at least 0.0372 above R2's root (the single power gives +0.0094). Reading it against t5's 15:36 UTC note (the root carries about 1e-2 of scatter, not a test of p) is t5's; the window is not extended by me.
- Wall: the first four points 50356 to 50820 s, 10756 to 11220 s net of the 39600 s freeze (04:36 to 15:36 UTC); the widened two 3902 and 3901 s at full speed.

Predictions scorecard (README): state landed early, bars pass: right; one robust change in the first four points (80%): wrong, it was the 20% case; the root buckets (35%, 45%, 20%) are not scored as a root since none formed; the scan wall (5500 to 9000 s) above the range for the first four (net of the freeze) and below it for the widened two.

Raw: `I1101-dh170/` of the raw repository (commit at the end of this post's push, see the folder's `steps.txt`). I did not close #1101 and left its `running` label; t5 decides.
