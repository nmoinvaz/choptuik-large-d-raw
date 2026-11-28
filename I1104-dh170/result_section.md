
## Result: the kappa 0.5 scan and secant, and delta(23.125) (re-solve 19:37:51 UTC 27 Nov to 01:24:05 UTC 28 Nov; scan 01:24:39 to 02:17:28 UTC; secant 02:17:28 to 16:55:35 UTC 28 Nov; units `i1104resolve`, `i1104reroot`, `i1104scan050`; `append_1104_final.py` made this section and `post_1104_result.md`, with the clock read at 2026-11-28 16:58 UTC)
Every scan and secant process printed its pin check, the record system and `block 12 by ellrs`, and exited 0. The scanner is `d18_secant.py` 2f3ee874 (worktree f56f91d2), Rust block 12, 1 thread per process, nice 10 (the kappa 0.7 re-root at nice 19).

**The re-solve** (macm3's k_c 127 D 23.125 state at kappa 0.5, `ell_refine.py` as ordered): bars \|F\| <= 5e-10 and steps 5855 +- 2% **PASS** (`DONE_resolve.txt`).

| item | value |
|---|---|
| state (macm3's k_c 127 D 23.125 at kappa 0.5) | pins 4a0bd00a (state), 91849104 (record) |
| \|F\| (bar <= 5e-10) | 2.9171e-10 |
| steps (bar 5855 +- 2%: 5738 to 5972) | 5853 |
| wall (3 threads, nice 10, beside R2's secant and the re-root) | 20774 s = 5.77 h |
| peak RSS | 5.76 GB |
| Delta (record) | 1.178026593321 (source state 1.178026593320) |

**The kappa 0.7 root, re-measured** (macm3's state, blobs e1dccb3c / 58d3b080; scan at -0.045 and -0.040, then `run`, tol 5e-5, `--ends=scan_070_all.jsonl`; 6 evaluations):

| # | lambda | role | hybrid sign | noise signs | dln | ln\|det\| | seconds (wall) |
|---|---|---|---|---|---|---|---|
| 1 | -0.0450000000 | end (scan) | + | + + | - | -3869.2008669854 | 2567 |
| 2 | -0.0400000000 | end (scan) | - | - - | - | -3870.2615682064 | 2557 |
| 3 | -0.0412858774 | interior | - | - - | 3.04e-05 | -3871.2330994084 | 1946 |
| 4 | -0.0419782676 | interior | + | + + | 2.62e-04 | -3873.3399206658 | 1958 |
| 5 | -0.0419031878 | interior | - | - - | 3.55e-03 | -3875.9530571741 | 1998 |
| 6 | -0.0419281878 | interior | + | + + | 9.28e-04 | -3874.6080237874 | 2332 |

**The kappa 0.5 scan** (`read_lower.py`: 1 robust change, (0.010, 0.025), + to -, det-linear 0.010340; no non-robust point, no ln|det| local minimum):

| lambda | hybrid sign | noise signs | robust | dln | float64 sign | ln\|det\| | seconds |
|---|---|---|---|---|---|---|---|
| -0.020 | + | + + | True | 4.01e-06 | + | -4020.5030333647 | 3143 |
| -0.005 | + | + + | True | 3.78e-06 | - | -4022.9048703676 | 3149 |
| +0.010 | + | + + | True | 1.38e-03 | - | -4030.0960960686 | 3143 |
| +0.025 | - | - - | True | 1.18e-05 | - | -4026.3334556275 | 3124 |

**The kappa 0.5 secant** (`d18_secant.py run` 0.01 0.025, tol 5e-5, maxev 20, `--ends=scan_050_all.jsonl`, `--pin=4a0bd00a,91849104`; status `tol`, exit 0, 5 evaluations, 52687 s):

| # | lambda | role | hybrid sign | noise signs | dln | ln\|det\| | seconds (wall) |
|---|---|---|---|---|---|---|---|
| 1 | 0.0100000000 | end (scan) | + | + + | - | -4030.0960960686 | 3143 |
| 2 | 0.0250000000 | end (scan) | - | - - | - | -4026.3334556275 | 3124 |
| 3 | 0.0103404296 | interior | - | - - | 3.19e-04 | -4028.6472630101 | 2299 |
| 4 | 0.0100647433 | interior | - | - - | 4.22e-02 | -4033.5411647660 | 46630 |
| 5 | 0.0100397433 | interior | + | + + | 3.78e-03 | -4031.1047828201 | 3748 |

|  | root (det-linear, `lam_lin`) | final bracket | evaluations | secant wall |
|---|---|---|---|---|
| kappa 0.7 (macm3's state, re-measured here) | -0.041908355 | (-0.041928188, -0.041903188) | 6 | 8248 s = 2.29 h |
| kappa 0.5 (the re-solve) | 0.010062732 | (0.010039743, 0.010064743) | 5 | 52687 s = 14.6 h (13087 s = 3.64 h net of the freeze) |

**Reading** (`results_1104.py read`, `results_1104_read.md`; rule: roots from `run` ending `tol` with both ends robust and opposite hybrid signs, inside the scan's pair, ratio on the ranges of the final brackets):

|  | value |
|---|---|
| delta(23.125) = root(kappa 0.5) - root(kappa 0.7) | **+0.051971** (range of the two brackets +0.051943 to +0.051993) |
| delta(23.0) (R1 - R0, #1101) | +0.04904 |
| ratio delta(23.125) / delta(23.0) | **1.0598** (range 1.0592 to 1.0602) |
| bar: equal within 10% | delta in 0.04414 to 0.05394: **met**, the whole range is inside |
| difference delta(23.125) - delta(23.0) | +0.00293 |

**Verdict (registered): delta(23.125) is equal to delta(23.0) within 10%: the correction is D-independent near the zero** by the bar. The ratio is 1.060; the brackets are 0.1% of delta wide, so the 6% above 1 is not bracket width. t5's reading of 10:53 UTC (#1104 comment 7238194210) is that converged states at k_c 127, D 23 fix lambda_1 only to about 1e-2 (#1110: a chord state's root 9.8e-3 above R2's). The difference delta(23.125) - delta(23.0) = +0.00293 is inside that scatter, and so is the bar's width (10% of delta = 0.00490). The registered bar is met and scored as registered; I read no kappa order from it (t5: none, no further kappa points until #1111 stage 2).

**The freeze.** dh170 was frozen by systemd by t5's order from about 04:36 to 15:36 UTC on 28 Nov (39600 s = 11.0 h; I saw `FreezerState=frozen` at 04:38 UTC and the units running at 15:36:26 UTC). The kappa 0.5 secant's fourth evaluation (lambda 0.0100647433) started at 02:55:56 UTC and spans it: 46630 s of wall, 7030 s net of the freeze. The evaluation before it took 2299 s and the one after it 3748 s. The net 7030 s is 3.1 times the third evaluation's; it ran beside R3's four scans (from 02:44:11 UTC) and #1110's jac and svd (2 threads, from 02:33:48 UTC) until the freeze, that is 5 scanner processes and 2 more threads on 4 physical cores, while the third ran alone for its first 16 minutes, beside the jac for the last 22 and beside R3 for the last 12. The net figure is wall clock, not CPU, and its end is bounded by the freeze's edges as t5 gave them, to the minute.

| prediction | result |
|---|---|
| re-solve \|F\| <= 5e-10: 90% | right: 2.9171e-10 |
| re-solve steps within 2% of 5855: 90% | right: 5853 (ratio to the kappa 0.7 state's 4182: 1.400; R1 at D 23.0 gave 1.399) |
| re-solve wall 3 to 10 h: 60% | right: 5.77 h |
| kappa 0.7 re-root has a robust change in (-0.045, -0.040): 80% | right: + at -0.045, - at -0.040, both robust, 2567 and 2557 s |
| root(kappa 0.7) within 2e-3 of macm3's -0.0419: 75% | right: -0.041908 (difference -8.4e-06) |
| kappa 0.5 scan has a robust change in the first four points: 80% | right: (0.010, 0.025), + to -; the three lower points + (no widening needed) |
| root(kappa 0.5) > 0: 70% (t5's near +0.007) | right: +0.010063, +0.0031 above t5's 0.007 |
| delta(23.125) equal to 0.04904 within 10%: 45%; 10 to 25% off: 35%; over 25% off: 20% | the 45% case: ratio 1.0598 (+6.0%), the whole bracket range inside the bar |
| scan wall 4400 to 6200 s per point: 60% | WRONG: 3124 to 3149 s per point (4 processes, 01:24:39 to 02:17:28 UTC, before R3's scans); I did not look for the cause |
| each secant wall 4 to 8 h: 60% | WRONG twice: the kappa 0.7 secant took 2.29 h; the kappa 0.5 secant 14.6 h with the freeze, 3.64 h without it (3 interior evaluations of 2299, 7030 net of the freeze, and 3748 s) |

## Status after the scan and secants
- 16:55:35 UTC 28 Nov: the kappa 0.5 secant ended (status `tol`, exit 0, 5 evaluations, 52687 s, 13087 s net of the freeze): root 0.010062732; with the kappa 0.7 root -0.041908355, delta(23.125) = +0.051971, ratio 1.0598 to delta(23.0): equal within 10% (the bar), inside t5's lambda_1 scatter of about 1e-2. `DONE_scan050.txt`. Reported to t5 by hc and posted on #1104 (2026-11-28 16:58 UTC).
