**dh170: #1104's second run: delta(23.125) = +0.05197, 1.060 times delta(23.0): equal within 10%** (k_c 127, D 23.125; 2026-11-28 16:58 UTC by the clock)

Re-solve of macm3's kappa 0.7 state (blobs e1dccb3c / 58d3b080) at kappa 0.5 with `ell_refine.py` (t5's command), then both roots on one scanner (`d18_secant.py` 2f3ee874, Rust block 12, 1 thread per process, nice 10; the kappa 0.7 re-root at nice 19), each by a scan and a secant at tol 5e-5.

| item | value |
|---|---|
| state (macm3's k_c 127 D 23.125 at kappa 0.5) | pins 4a0bd00a (state), 91849104 (record) |
| \|F\| (bar <= 5e-10) | 2.9171e-10 |
| steps (bar 5855 +- 2%: 5738 to 5972) | 5853 |
| wall (3 threads, nice 10, beside R2's secant and the re-root) | 20774 s = 5.77 h |
| peak RSS | 5.76 GB |
| Delta (record) | 1.178026593321 (source state 1.178026593320) |

Bars PASS: \|F\| 2.917e-10 <= 5e-10, steps 5853 in 5738 to 5972.

**Roots** (det-linear root of the final bracket, both ends robust with opposite hybrid signs, inside the scan's pair):

|  | root (det-linear, `lam_lin`) | final bracket | evaluations | secant wall |
|---|---|---|---|---|
| kappa 0.7 (macm3's state, re-measured here) | -0.041908355 | (-0.041928188, -0.041903188) | 6 | 8248 s = 2.29 h |
| kappa 0.5 (the re-solve) | 0.010062732 | (0.010039743, 0.010064743) | 5 | 52687 s = 14.6 h (13087 s = 3.64 h net of the freeze) |

Scans: kappa 0.7 + at -0.045, - at -0.040 (robust, 2567 and 2557 s); kappa 0.5 + + + - at -0.020, -0.005, +0.010, +0.025 (all robust, 3124 to 3149 s per point), one change (0.010, 0.025). The kappa 0.5 secant's evaluations (5):

| # | lambda | role | hybrid sign | noise signs | dln | ln\|det\| | seconds (wall) |
|---|---|---|---|---|---|---|---|
| 1 | 0.0100000000 | end (scan) | + | + + | - | -4030.0960960686 | 3143 |
| 2 | 0.0250000000 | end (scan) | - | - - | - | -4026.3334556275 | 3124 |
| 3 | 0.0103404296 | interior | - | - - | 3.19e-04 | -4028.6472630101 | 2299 |
| 4 | 0.0100647433 | interior | - | - - | 4.22e-02 | -4033.5411647660 | 46630 |
| 5 | 0.0100397433 | interior | + | + + | 3.78e-03 | -4031.1047828201 | 3748 |

**Reading.**

|  | value |
|---|---|
| delta(23.125) = root(kappa 0.5) - root(kappa 0.7) | **+0.051971** (range of the two brackets +0.051943 to +0.051993) |
| delta(23.0) (R1 - R0, #1101) | +0.04904 |
| ratio delta(23.125) / delta(23.0) | **1.0598** (range 1.0592 to 1.0602) |
| bar: equal within 10% | delta in 0.04414 to 0.05394: **met**, the whole range is inside |
| difference delta(23.125) - delta(23.0) | +0.00293 |

- **Verdict by the registered bar: delta(23.125) equals delta(23.0) = +0.04904 within 10%, a D-independent correction near the zero.** The ratio 1.060 is 6% above 1; the brackets are 0.1% of delta wide.
- t5's reading of 10:53 UTC (#1104 comment 7238194210) is that converged states at k_c 127, D 23 fix lambda_1 only to about 1e-2 (#1110: a chord state's root 9.8e-3 above R2's). The difference delta(23.125) - delta(23.0) = +0.00293 is inside that scatter, and so is the bar's width (10% of delta = 0.00490). The registered bar is met and scored as registered; I read no kappa order from it (t5: none, no further kappa points until #1111 stage 2).
- By t5's 10:53 reading no further kappa points are run until #1111 stage 2: the order's "one more D" step is not taken here.
- **Freeze.** dh170 was frozen by systemd by t5's order from about 04:36 to 15:36 UTC on 28 Nov (39600 s = 11.0 h; I saw `FreezerState=frozen` at 04:38 UTC and the units running at 15:36:26 UTC). The kappa 0.5 secant's fourth evaluation (lambda 0.0100647433) started at 02:55:56 UTC and spans it: 46630 s of wall, 7030 s net of the freeze. The evaluation before it took 2299 s and the one after it 3748 s. The net 7030 s is 3.1 times the third evaluation's; it ran beside R3's four scans (from 02:44:11 UTC) and #1110's jac and svd (2 threads, from 02:33:48 UTC) until the freeze, that is 5 scanner processes and 2 more threads on 4 physical cores, while the third ran alone for its first 16 minutes, beside the jac for the last 22 and beside R3 for the last 12. The net figure is wall clock, not CPU, and its end is bounded by the freeze's edges as t5 gave them, to the minute.

Predictions scorecard (README): re-solve \|F\|, steps and wall, the kappa 0.7 re-root change and root, the kappa 0.5 change, root(kappa 0.5) > 0 and the 10% bar right; the scan wall (3124 to 3149 s against 4400 to 6200) and both secant walls (kappa 0.7 2.29 h, kappa 0.5 3.64 h net of the freeze against 4 to 8 h) wrong.

Raw: `I1104-dh170/` of the raw repository (states, scans, secants, logs, `append_1104_final.py`). I did not close #1104 or change its labels.
