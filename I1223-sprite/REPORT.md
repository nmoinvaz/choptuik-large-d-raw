# Issue #1223: can each top harmonic's Δ shift at a far point be predicted from the lower far points?

Sprite desk run for t5, 2026-12-05 18:17–18:32 UTC (clock: `date -u`). Nothing committed, pushed or posted. No code change in `~/w1223`.
All files are in `~/out1223`; `./run_all.sh <raw checkout> <empty dir>` reproduces every log below (about 10 s, one process at `nice -n 10`;
a rerun gave byte-equal files, `rerun_check/`).

## Verdicts

| # | question | verdict |
|---|---|---|
| 1 | Is the stop rule safe (predict each top harmonic's shift from the lower far points; stop at the first predicted below 0.01 B)? | **NOT SAFE.** Hindcast of D 50000 from D 10000, 20000, 32000: the central prediction stops at h19 and so skips a shift of −4.108e-26 = 0.196 B, 19.6 times the 0.01 B line. Every one of the four fit choices that stops, stops there. The best fit per harmonic still misses h15 by 0.063 B, h17 by 0.022 B and h19 by 0.196 B (line 0.01 B). Same verdict at B = 4.37e-26, 2.1e-25, 2.198e-25, 4.5e-25. |
| 2 | Does #1146's rule (b) failure apply? | **Yes, at the same data point.** (b) failed because D 50000's h19 shift equals 0.826 of h17's, against 5.0e-5 and 4.1e-4 at D 10000 and 20000. Here that is the h19 miss: every choice predicts \|s_19\| ≤ 3.1e-27 at D 50000 and the measure is 4.108e-26. The ratio-chain choice F5 is (b)'s own mechanism and misses h19 by 0.20 B. |
| 3 | Planted truth recovered? | **Yes.** 73 of 73 planted checks pass (noise-free recovery 3.1e-14 or better; stop harmonics equal the closed form for five decay rates; the planted jump reads NOT SAFE and the planted fast decay reads SAFE). Controls `wrong`, `sign_last`, `sign_p2` fire. The pre-registered `sign` control does not fire (see Controls). |
| 4 | Reader against #1146's CSVs? | **FAIL as written, at 1 of 23 rows, and not a reader defect.** D 32000 h13: `far_shifts.csv` holds −1.167228e-17 with outcome "running"; I1161-mm5's later CSV and mine hold −1.167323e-17. The other 22 rows agree to ≤ 4.1e-7. |
| 5 | Prediction for D 100000 and the stop harmonic | Central stop **h21** (F1–F5 all stop at h21; F6 never stops). **Not endorsed**, because verdict 1 applies to it. Table below. |
| 6 | What the data do support | An observation, not a prediction: h21 and h23 closed at ≤ 2.5e-4 B at all three far points that closed them. That leaves a margin of 260× (h21) and 41× (h23) at D 50000 against one more doubling of D. No fit from lower D foretold h19's jump, so no fit can vouch for h21 and h23 either. |

The prediction is checked as D 100000's harmonics finish. D 100000's M 48 tail has not closed any stage yet (h13 outer 0 is running), so nothing is scored.

## What I did

1. Read #1223, #1146 (all 11 comments), the raw-data folders and READMEs for `I1098-*`, `I1146-*`, `I1161-*`. 4 GitHub API calls (under 50); the raw repository by blobless clone in `~/raw1223` (my own tree).
2. Wrote the pass rules (Appendix A) at 18:23 UTC before any fit. I had read #1146's shift numbers by then, so the hindcast is blind to my fits and not to the data.
3. `shifts.py`: my own parser of `release_ls.jsonl` (exact `Decimal` Δ, exact `Fraction` D from the log's `D <value>,`). Shift s_n = taken + pending − carried, #1146's definition, no code shared with `release_shifts.py`.
4. `predict.py`: six fit choices (Appendix A), planted truths, hindcast, prediction. `extras.py`, `margin.py`: descriptive tables, post-hoc, no verdict.

Definitions that matter: s_n is a first-order estimate. Where a stage took no step, s_n is a difference of two untaken `dDelta_full` values, not an observed Δ move. B = 2.1e-25 is the lowest planted bar of `I1098-mac-a/far_calib` (x24b), the bar #1146's rule used; θ = 0.01 B = 2.1e-27.

## Step 1: shifts and bars per D (`logs/extras.md`; `ladder_record.py`'s `per_harmonic` holds only taken steps, so the shift needs the closing record's `dDelta_full`)

### Table 1: own shift s_n per D (M 48 tail), Delta units and in units of B = 2.1e-25 (theta = 0.01 B = 2.1e-27)

| n | D 10000 | D 20000 | D 32000 | D 50000 |
|---|---|---|---|---|
| h15 | -2.135e-26 (1.02e-01 B; 0 steps, released) | -2.919e-25 (1.39e+00 B; 1 step, released) | -5.464e-25 (2.60e+00 B; 1 step, released) | -7.510e-25 (3.58e+00 B; 1 step, floor) |
| h17 | -1.005e-27 (4.79e-03 B; 0 steps, released) | -1.423e-26 (6.78e-02 B; 0 steps, released) | -2.827e-26 (1.35e-01 B; 0 steps, released) | -4.971e-26 (2.37e-01 B; 1 step, released) |
| h19 | -5.063e-32 (2.41e-07 B; 0 steps, released) | +5.853e-30 (2.79e-05 B; 0 steps, released) | not closed | -4.108e-26 (1.96e-01 B; 0 steps, released) |
| h21 | -3.338e-32 (1.59e-07 B; 0 steps, released) | +6.078e-30 (2.89e-05 B; 0 steps, released) | not closed | -8.068e-30 (3.84e-05 B; 0 steps, released) |
| h23 | +1.474e-31 (7.02e-07 B; 0 steps, released) | -1.029e-29 (4.90e-05 B; 0 steps, released) | not closed | -5.149e-29 (2.45e-04 B; 0 steps, released) |

### Table 2: the stored ladder records' bars (D 32000 and D 100000 have no record yet)

| D | err_resid | err_tail | err_sum | record per_harmonic change (taken) vs this reader's taken |
|---|---|---|---|---|
| 10000 | 2.1332e-26 | 2.2359e-26 | 4.3692e-26 | h15 +0.000e+00 / +0.000e+00; h17 +0.000e+00 / +0.000e+00; h19 +0.000e+00 / +0.000e+00; h21 +0.000e+00 / +0.000e+00; h23 +0.000e+00 / +0.000e+00 |
| 20000 | 3.2260e-26 | 2.2981e-26 | 5.5242e-26 | h15 -2.876e-25 / -2.876e-25; h17 +0.000e+00 / +0.000e+00; h19 +0.000e+00 / +0.000e+00; h21 +0.000e+00 / +0.000e+00; h23 +0.000e+00 / +0.000e+00 |
| 50000 | 2.1152e-25 | 8.2666e-27 | 2.1979e-25 | h15 -5.518e-25 / -5.518e-25; h17 -2.490e-25 / -2.490e-25; h19 +0.000e+00 / -4.108e-26 |


Table 2 rows: the record's `per_harmonic` and this reader's `taken` agree at every harmonic. The one difference is D 50000's h19: the record is from the h19-fixed rerun (step taken), the tail log took none.

### Table 3: rule (b)'s fall |s_19 / s_17| per D

| D | |s_17| | |s_19| | fall |
|---|---|---|---|
| 10000 | 1.0053e-27 | 5.0631e-32 | 5.0365e-05 |
| 20000 | 1.4235e-26 | 5.8527e-30 | 4.1116e-04 |
| 50000 | 4.9712e-26 | 4.1075e-26 | 8.2626e-01 |


### Table 4: log-slope of |s_n| in D (d ln|s| / d ln D), with sign changes

| n | slopes (10000-20000, 20000-32000, 32000-50000) | signs by D 10000, 20000, 32000, 50000 |
|---|---|---|
| h15 | 10000->20000: +3.77; 20000->32000: +1.33; 32000->50000: +0.71 | ---- |
| h17 | 10000->20000: +3.82; 20000->32000: +1.46; 32000->50000: +1.26 | ---- |
| h19 | 10000->20000: +6.85 (sign flips); 20000->50000: +9.67 (sign flips) | -+?- |
| h21 | 10000->20000: +7.51 (sign flips); 20000->50000: +0.31 (sign flips) | -+?- |
| h23 | 10000->20000: +6.13 (sign flips); 20000->50000: +1.76 | +-?- |


(In the sign column, - and + are the sign of s_n at D 10000, 20000, 32000, 50000 and ? is a stage not closed.) h15 and h17 flatten from slope 3.8 to 0.7–1.3 as D grows: they follow the patch's node polynomial w(D), not a power law of D. h19–h23 at D 10000 and 20000 are at floor level (1e-32 to 1e-29), change sign, and give slopes of 6–10 that no extrapolation can use.

## Step 2: planted truth (`logs/planted.log`)

```
PASS  P1 noise-free recovery, train D 32000 -> D 50000: matching choices, worst relative error 1.97e-14  
PASS  P1 noise-free recovery, train D 50000 -> D 100000: matching choices, worst relative error 3.11e-14  
PASS  P2 noise-free recovery, train D 32000 -> D 50000: matching choices, worst relative error 2.22e-16  
PASS  P2 noise-free recovery, train D 50000 -> D 100000: matching choices, worst relative error 2.22e-16  
PASS  P3 noise-free recovery, train D 32000 -> D 50000: matching choices, worst relative error 1.97e-14  
PASS  P3 noise-free recovery, train D 50000 -> D 100000: matching choices, worst relative error 2.58e-14  
PASS  the planted stops are not all the same harmonic: closed forms seen [17, 19, 21, None]  
PASS  P1 noise 3% (200 seeds): 90th percentile of |pred/truth - 1| at D 100000, worst over matching choices and n = 0.150 at ('F2', 15)  
PASS  P2 noise 3% (200 seeds): 90th percentile of |pred/truth - 1| at D 100000, worst over matching choices and n = 0.054 at ('F4', 15)  
PASS  P4 (anomalous s_19 = -0.2 B at the held-out D) reads NOT SAFE: safe=False, V2 omitted failing [19]  
PASS  P5 (fast decay, r = 1e-4) reads SAFE: safe=True, n* = 17  
```

The 73 lines hold 62 stop-harmonic checks: 50 for P1 and P2 at r = 0.3, 0.1, 0.03, 0.004, 1e-4 (both targets, every matching choice; closed forms 17, 19, 21, none) and 12 at the base truths, including the P3 floor case. Noise: multiplicative lognormal, σ = 3%, 200 seeds, seed 20261205; the figure is the 90th percentile of |pred/truth − 1| at D 100000 over the matching choices and n (an estimator over seeds, not a bound).

## Step 3: hindcast of D 50000 (`logs/hindcast_D50000.log`)

Training: D 10000, 20000, 32000 (h15, h17); D 10000, 20000 (h19–h23: D 32000's h19 is still running). Shifts in Δ units; "miss" is |pred − actual| / B (a miss against one measured value; the spread of the six columns is the **spread over fit choices**, not an error bar).

```
HINDCAST D 50000 from D 10000, 20000, 32000  (bar B = 2.1e-25, theta = 0.01 B = 2.1e-27; shift in Delta units, miss in units of B)
  n       actual |            F1:pl_all          F2:pl_last2          F3:node_all         F4:node_last       F5:ratio_chain         F6:floor_max |      central
 15   -7.510e-25 |           -2.562e-24           -9.906e-25           -7.660e-25           -7.643e-25           -2.562e-24               -      |   -9.906e-25
 17   -4.971e-26 |           -1.362e-25           -5.424e-26           -3.913e-26           -3.955e-26           -1.362e-25               -      |   -5.424e-26
 19   -4.108e-26 |            3.122e-27            3.122e-27            1.538e-29            1.547e-29            8.986e-28            1.029e-29 |    1.179e-28
 21   -8.068e-30 |            5.911e-27            5.911e-27            1.598e-29            1.607e-29            1.701e-27            1.029e-29 |    1.653e-28
 23   -5.149e-29 |           -2.818e-27           -2.818e-27           -2.703e-29           -2.720e-29           -8.113e-28           -1.029e-29 |   -1.486e-28
miss / B (signed difference):
 15              |            8.623e+00            1.141e+00            7.130e-02            6.334e-02            8.623e+00                    - |    1.141e+00
 17              |            4.118e-01            2.156e-02            5.039e-02            4.839e-02            4.118e-01                    - |    2.156e-02
 19              |            2.105e-01            2.105e-01            1.957e-01            1.957e-01            1.999e-01            1.956e-01 |    1.962e-01
 21              |            2.819e-02            2.819e-02            1.145e-04            1.149e-04            8.141e-03            8.741e-05 |    8.258e-04
 23              |            1.318e-02            1.318e-02            1.164e-04            1.156e-04            3.618e-03            1.962e-04 |    4.622e-04

V1 (central miss < 0.01 B for every n): fails at [15, 17, 19]; misses/B: h15 1.14, h17 0.0216, h19 0.196, h21 0.000826, h23 0.000462
V2 (central stop n* = 19; every omitted m >= n* has |s| < theta 2.1e-27): FAIL, omitted failing: [19]
V3 F1       pl_all: n* = None, omitted all below theta: True, failing []
V3 F2     pl_last2: n* = None, omitted all below theta: True, failing []
V3 F3     node_all: n* = 19, omitted all below theta: False, failing [19]
V3 F4    node_last: n* = 19, omitted all below theta: False, failing [19]
V3 F5  ratio_chain: n* = 19, omitted all below theta: False, failing [19]
V3 F6    floor_max: n* = 19, omitted all below theta: False, failing [19]
V3 count: 0 of 6 choices stop somewhere and omit nothing above theta

VERDICT: NOT SAFE  (bar 2.1e-25)
```

### Table 5: hindcast D 50000, best choice per harmonic (what an oracle that picks the best fit for each n would score)

| n | actual | best choice | its prediction | miss / B | needs < 0.01 | pass |
|---|---|---|---|---|---|---|
| h15 | -7.510e-25 | F4 node_last | -7.643e-25 | 6.334e-02 | 0.01 | NO |
| h17 | -4.971e-26 | F2 pl_last2 | -5.424e-26 | 2.156e-02 | 0.01 | NO |
| h19 | -4.108e-26 | F6 floor_max | +1.029e-29 | 1.956e-01 | 0.01 | NO |
| h21 | -8.068e-30 | F6 floor_max | +1.029e-29 | 8.741e-05 | 0.01 | yes |
| h23 | -5.149e-29 | F4 node_last | -2.720e-29 | 1.156e-04 | 0.01 | yes |


Reading:
- **h19 decides.** Predictions run from +1.0e-29 to +3.1e-27 (and +9.0e-28 by F5); the measure is −4.108e-26, and it is real: the rerun that took h19's step moved Δ by −4.108e-26 (Table 6).
- h15: the node model (F3, F4) is within 2% of the shift (miss 0.063–0.071 B), the power laws are off by 1.3–3.4×. h17: node 21% low (0.05 B). 0.01 B is 0.28% of s_15 and 4.2% of s_17, so h15 and h17 fail the strict V1 even for the best choice. They are not skipped, so only V1 sees this.
- h21 and h23 pass V1 for the central prediction: every choice predicts them below θ except F1, F2 (5.9e-27 and 2.8e-27, floor noise carried by a power law), and the actual values are 3.8e-5 B and 2.5e-4 B.
- The central prediction is the pre-registered median of the defined choices; at h15 and h17 it is dragged by the three power-law choices. Table 5 removes that, and the verdict is the same.

### Supporting hindcast, D 32000 from D 10000 and 20000 (not in the verdict)

```
SUPPORTING HINDCAST D 32000 from D 10000, 20000 (h15, h17 only; not in the verdict)  (bar B = 2.1e-25, theta = 0.01 B = 2.1e-27; shift in Delta units, miss in units of B)
  n       actual |            F1:pl_all          F2:pl_last2          F3:node_all         F4:node_last       F5:ratio_chain         F6:floor_max |      central
 15   -5.464e-25 |           -1.720e-24           -1.720e-24           -5.518e-25           -5.517e-25           -1.720e-24               -      |   -1.720e-24
 17   -2.827e-26 |           -8.587e-26           -8.587e-26           -2.690e-26           -2.690e-26           -8.587e-26               -      |   -8.587e-26
 19       -      |            1.466e-28            1.466e-28            1.100e-29            1.106e-29            1.466e-28            1.029e-29 |    4.027e-29
 21       -      |            2.072e-28            2.072e-28            1.142e-29            1.149e-29            2.072e-28            1.029e-29 |    4.878e-29
 23       -      |           -1.831e-28           -1.831e-28           -1.933e-29           -1.944e-29           -1.831e-28           -1.029e-29 |   -5.967e-29
miss / B (signed difference):
 15              |            5.588e+00            5.588e+00            2.591e-02            2.565e-02            5.588e+00                    - |    5.588e+00
 17              |            2.743e-01            2.743e-01            6.535e-03            6.525e-03            2.743e-01                    - |    2.743e-01

```

The node model is accurate there at h15 (1.0%, miss 0.026 B) and passes 0.01 B at h17 (4.9% of s_17, miss 0.0065 B). At D 50000 the same model is 2.0% and 21% off. A_n does not stay constant with D at h17.

**To score when D 32000's h19 closes** (running since 12:25 UTC on 2026-12-05): the rows h19–h23 of this table are predictions from D 10000 and 20000 (central |s_19| 4.0e-29; F3 1.1e-29; F1, F2, F5 1.5e-28; F6 1.0e-29; θ = 2.1e-27). A value above θ would put the jump's start below D 50000.

### Bar sensitivity and the drop-last control

```
Sensitivity of the verdict to the bar:
  B = 2.1e-25: NOT SAFE, V1 fails [15, 17, 19], central n* 19, V2 omitted failing [19]
  B = 2.198e-25: NOT SAFE, V1 fails [15, 17, 19], central n* 19, V2 omitted failing [19]
  B = 4.5e-25: NOT SAFE, V1 fails [15, 17, 19], central n* 19, V2 omitted failing [19]
  B = 4.37e-26: NOT SAFE, V1 fails [15, 17, 19], central n* 19, V2 omitted failing [19]

drop_last: central h15 at D 50000 -9.9063e-25 -> -9.2640e-24 without D 32000, change 835.164%
PASS  the check is sensitive to its last point (change > 1%)
```

### Table 6: D 50000's late shifts in two runs of the same stages (`I1098-mm5/ladder/D50000/tail` against `I1146-mm5/h19fix2`)

| stage | tail log: own shift s_n (untaken pending - carried) | rerun from h19-converged state: first record's dDelta_full | rerun: what was taken (Delta move) |
|---|---|---|---|
| h19 | -4.108e-26 (all of it h19's untaken pending) | -4.108e-26 | -4.108e-26 |
| h21 | -8.068e-30 | +1.510e-28 | +0.000e+00 |
| h23 | -5.149e-29 | +1.117e-28 | +6.686e-36 |

h19's untaken pending was real: taking it moved Δ by the same amount to the printed digits (−4.107526e-26 each). h21's and h23's first-order values (the rerun starts each from a different state) changed sign and grew 19× and 2.2×, and taking their steps moved Δ by 0 and 6.7e-36 (t5d's note on #1146: the steps raise |F| by 10 and 17 decades). So **the floor-level shifts of h21 and h23 are not reproducible at the 1e-28 level**, and "moved Δ by 8e-30 and 5e-29" (the issue) is a first-order difference of pendings, not an observed move.

## Step 4: prediction at D 100000 (`logs/predict_D100000.log`)

Training: D 10000, 20000, 32000, 50000 (h19–h23: D 10000, 20000, 50000). |s| / B; stop = first n below 0.01.

```
Shift magnitude in units of B (|s| / B); stop = first n with |s| < 0.01 B:
  n |        F1        F2        F3        F4        F5        F6 |   central
 15 |  2.60e+01  5.86e+00  4.75e+00  4.71e+00  2.60e+01         - |  5.86e+00
 17 |  1.82e+00  5.69e-01  2.86e-01  3.12e-01  1.82e+00         - |  5.69e-01
 19 |  5.22e+01  1.59e+02  2.25e-01  2.58e-01  5.88e+01  1.96e-01 |  3.67e+00
 21 |  8.21e-04  4.76e-05  3.16e-05  5.06e-05  9.24e-04  1.96e-01 |  2.04e-04
 23 |  4.66e-03  8.29e-04  3.04e-04  3.23e-04  5.25e-03  1.96e-01 |  1.97e-03

central n* = 21
  F1       pl_all: n* = 21
  F2     pl_last2: n* = 21
  F3     node_all: n* = 21
  F4    node_last: n* = 21
  F5  ratio_chain: n* = 21
  F6    floor_max: n* = None

```

Shifts in Δ units, one row per harmonic:
```
PREDICTION at D 100000 from D 10000, 20000, 32000, 50000  (bar B = 2.1e-25, theta = 0.01 B = 2.1e-27; shift in Delta units, miss in units of B)
  n       actual |            F1:pl_all          F2:pl_last2          F3:node_all         F4:node_last       F5:ratio_chain         F6:floor_max |      central
 15       -      |           -5.452e-24           -1.231e-24           -9.969e-25           -9.891e-25           -5.452e-24               -      |   -1.231e-24
 17       -      |           -3.812e-25           -1.194e-25           -5.996e-26           -6.547e-26           -3.812e-25               -      |   -1.194e-25
 19       -      |           -1.097e-23           -3.335e-23           -4.729e-26           -5.410e-26           -1.235e-23           -4.108e-26 |   -7.702e-25
 21       -      |           -1.723e-28           -9.996e-30           -6.644e-30           -1.063e-29           -1.941e-28           -4.108e-26 |   -4.279e-29
 23       -      |           -9.795e-28           -1.741e-28           -6.376e-29           -6.781e-29           -1.103e-27           -4.108e-26 |   -4.129e-28

```

- **Stop under the rule:** central h21 (h21 and h23 skipped); F1–F5 give h21; F6 gives none. The spread over fit choices at h19 is 0.196 B (F6) to 159 B (F2): every choice keeps h19, because D 50000's h19 enters the training set.
- F1, F2, F5 at h19 (52–159 B) are not defensible: a power law through −5e-32, +6e-30, −4.1e-26. They are in the table because the choices were fixed first.
- Without D 50000's h19, h21, h23 in the training set (what D 10000 and 20000 alone say), the central stop would be h19 (`logs/predict_D100000.log`, last table). That is the hindcast's failure again.
- The 0.01 B line for h15 and h17 is irrelevant here: both are 0.3–26 B in every choice.

### Margin for h21 and h23 (`logs/margin.log`, post-hoc)

| n | \|s\| at D 50000 | margin θ/\|s\| | largest log-slope p allowed (2^p < margin) | observed slopes 10000–20000, 20000–50000 |
|---|---|---|---|---|
| h21 | 8.068e-30 | 260 | 8.02 | +7.51, +0.31 |
| h23 | 5.149e-29 | 40.8 | 5.35 | +6.13, +1.76 |

One doubling of D (50000 → 100000) multiplies a shift by 2^p. For h23 the observed slope between D 10000 and 20000 (6.13) exceeds the allowed 5.35. For h21 the allowed 8.02 exceeds both observed slopes. The slopes are floor noise, so this brackets the risk; it does not predict it.

### Caveat on the start (not a result)

The models were trained on shifts that all came from the cubic-patch start (`patch_held2.py`). `I1161-mm5/hats/win2/d100000_hats_win2.sh` can restart D 100000's tail from 1/n-extrapolated "hats" at h15 and h17 (default `HATS_K=15,17`). `I1161-mm5/README.md` (step 5) gives their stated ε against the patch's distance to the prediction: h15 2.6e-9 against 2.06e-7 (0.013), h17 8.18e-7 against 1.04e-6 (0.79), h19 1.46e-4 against 1.85e-4 (0.79; h19 is not hatted). If the shift scales with the start error (#1161's G test, 1–2.5% at h15 at D 32000), D 100000's h15 would be about 0.06 B and h17 about 0.23 B instead of the 4.7 B and 0.29 B of F3. I do not know whether win2 arms the hats: its tail log shows h13 outer 0 only. Both stay above θ, so the stop harmonic does not change, but h15 and h17 would then be out of the training regime.

## Controls (each can fail; `logs/exit_codes.txt`)

| control | expected | result |
|---|---|---|
| reader `--mutate=carried` (drop the carried term) | check_reader exits 1 | **fires**: 12 of 23 rows disagree (`logs/check_reader_mutate_carried.log`) |
| planted `--mutate=wrong` (P1's held-out h17 × 1.01) | recovery fails | **fires** (miss 9.9e-3 against 1e-9) |
| planted `--mutate=sign` (pre-registered: flip P1's D 20000 h17) | recovery fails | **does not fire.** F1, F2, F5 fit ln\|s\| and take the sign from the largest-D point, so a flip elsewhere is invisible to them. The check is blind to that fault. |
| planted `--mutate=sign_last` (flip the largest-D point; added after `sign` was seen) | fails | **fires** (error 2.0) |
| planted `--mutate=sign_p2` (P2, flip D 20000's h17; added after) | fails | **fires** (F3 error 0.44, 0.17) |
| planted P4 (jump at h19) must read NOT SAFE; P5 (fast decay) must read SAFE | | both as required, so the verdict can say either |
| hindcast `--mutate=drop_last` (drop D 32000) | central h15 moves > 1% | **passes**: moves 835% |
| stop harmonics differ across planted cases | ≥ 3 distinct | closed forms 17, 19, 21, none |

## What could not be done

- **Score the D 100000 prediction.** Its M 48 tail has no closed stage (`I1098-win2/ladder/D100000/tail/rls.log`: h13 outer 0 only; no `release_ls.jsonl`).
- **Train h19–h23 on D 32000.** Its h19 started 12:25 UTC and is not closed in raw main (checked after a `git fetch` at 18:27 UTC; no newer push of any far point folder).
- **A second independent implementation.** The reader's cross-check shares the shift definition with #1146 and no code. The hindcast shares the data with every fit. The verdict rests on one number, D 50000's h19. A second run (the rerun that took the step, Table 6) confirms it; no independent method does.
- **A graph.** Tables carry every number; I did not draw one.
- **Posting.** No credentials, as instructed.

## Discrepancies with the issue and the notes

1. **"h21 and h23 moved Δ by 8e-30 and 5e-29"** are first-order differences of untaken pendings (−8.068e-30, −5.149e-29). In the rerun the same stages' first-order values were +1.51e-28 and +1.12e-28, and taking their steps moved Δ by < 1e-35 (Table 6).
2. **"bars near 2e-25"**: true for D 50000 (record err_sum 2.1979e-25). The stored records give 4.369e-26 at D 10000 and 5.524e-26 at D 20000. I used 2.1e-25 throughout and checked the verdict at all four values.
3. **#1146's far_shifts.csv row D 32000 h13** is a stale "running" row (−1.167228e-17); the final value is −1.167323e-17.
4. **The D 50000 record's `err_tail`** (8.27e-27 = 0.039 B) includes a geometric remainder of 8.12e-27 from the h17→h19 ratio 0.165. The measured s_21 + s_23 is −5.96e-29, 136× smaller, but those two are not reproducible at that level (verdict 6).
5. My own planted design had a tie: P1 at r = 0.003 puts s_17 at D 50000 exactly on θ (7e-25 × 0.003 = 2.1e-27), and rounding decided the stop. I moved that variant to r = 0.004. No threshold changed.

## Error bars, by kind

| quoted | kind |
|---|---|
| min–max over F1–F6 | spread over fit choices; not an error bar |
| 90th percentile of \|pred/truth − 1\| (planted noise) | estimator over 200 seeded noisy tables |
| miss / B | residual against one measured value; the measured shift itself has no stated error, and at floor level it is not reproducible (Table 6) |
| margin θ/\|s\| | a ratio of two numbers; no uncertainty attached |
| no rigorous enclosure anywhere | |

## Files

| file | what |
|---|---|
| `shifts.py`, `data/shifts_M48.csv` | reader, and its table (all M 48 stages h13–h23 of D 10000, 20000, 32000, 50000; D 100000 has none) |
| `check_reader.py`, `logs/check_reader*.log` | C1 |
| `predict.py`, `logs/planted*.log`, `logs/hindcast_*.log`, `logs/predict_D100000.log` | C2, C3, C4 and their controls |
| `extras.py`, `margin.py`, `logs/extras.md`, `logs/margin.log` | descriptive tables (post-hoc) |
| `inputs.blobs`, `paths_fetch.txt` | git blob ids of every raw input (raw main b20593ee) |
| `PASS_RULES.md`, `PASS_RULES.sha256` | the rules as written at 18:23 UTC |
| `gh/` | #1223 and #1146 as fetched |

---

## Appendix A: the pass rules, verbatim from `PASS_RULES.md` (sha256 `f38532dfaf5f3c00d8d4d961464fc09b922993ced5dbe42d59d8a4b00308ab27`, unchanged since 18:23 UTC)

### Pass rules (written before any fit was run on the real data)

Written at 2026-12-05 18:23 UTC. State of my knowledge when I wrote them, stated so nobody has to guess: I had read #1146's
comments and `I1146-mac`'s CSVs, so I had seen the D 10000, 20000 and 50000 shifts as numbers. I had run no fit and no model on them.
The hindcast is therefore not blind to the data. It is blind to my fits: the choices below are fixed first.

#### Quantity and bar

- **Shift** s_n(D) (n = 15, 17, 19, 21, 23, M 48 tail) = taken + pending − carried, the definition of #1146's
  `release_shifts.py`: taken = Δ after n's last accepted step − Δ before n (the 40-digit strings, `Decimal`); pending = the
  untaken `dDelta_full` of n's closing record (`done` or `ddelta_floor`); carried = the previous harmonic's pending. It is a
  first-order estimate of what n moves Δ by, not an observed Δ move, whenever pending ≠ 0.
- **D** is parsed from the log's `D <value>,` token as `Fraction(Decimal(s))`.
- **Bar** B = 2.1e-25 (the lowest planted bar of `I1098-mac-a/far_calib` x24b, the figure #1146's stop rule used; D 50000's
  ladder record has err_sum 2.1979e-25 and err_resid 2.1152e-25). **Threshold θ = 0.01 B = 2.1e-27.**
  Sensitivity, reported not voted: B = 2.1979e-25 (D 50000's record), 4.5e-25 (loosest planted bar).

#### Fit choices (fixed; a harmonic's training set T_n = the training D's where its stage has closed)

| id | name | prediction at D* |
|---|---|---|
| F1 | pl_all | ln\|s\| = a + p ln D by least squares over all of T_n (exact with 2 points); sign of s at the largest training D |
| F2 | pl_last2 | the same through the two largest-D points of T_n |
| F3 | node_all | s = A w(D), w(D) = Π_j (x − x_j), x = 1/(D−2), x_j = 1/(D_j−2), D_j = 4628, 5555, 6666, 8000 (the patch's nodes, #1146's model); A = Σ s_i w_i / Σ w_i² |
| F4 | node_last | the same with A = s/w at the largest-D point of T_n |
| F5 | ratio_chain | s_15 from F1; for n ≥ 17: ρ_n(D) = \|s_n / s_(n−2)\| at each D where both exist, ln ρ linear in ln D (constant with 1 point), \|s_n\| = ρ_n(D*) \|s_(n−2)^pred\| (this choice's own previous prediction); sign as F1 |
| F6 | floor_max | n ≥ 19 only: \|s\| = max over m ∈ {19, 21, 23} of \|s_m\| at the largest training D (a floor that does not move with D); sign as F1 |

Central prediction = the median of the defined choices' \|s\| (in log); spread = min and max over the defined choices. The spread is a
**spread over fit choices**, not an error bar.

#### Checks and pass rules

**C1 Reader.** My own parser (`shifts.py`, no code from `release_shifts.py`) reproduces the `shift` column of
`I1146-mac/far_shifts.csv`, `I1146-mac/live_0303c/far_shifts_D50000_0303c.csv` and `I1161-mm5/far_shifts_D32000.csv` at every
M 48 row (h13–h23), relative difference ≤ 2e-6 (the CSV keeps 7 digits). PASS if all rows. Control `--mutate=carried` (drop the
carried term): must FAIL at ≥ 1 row.

**C2 Planted truth** (`predict.py planted`, the same `predict()` and scoring code as the real run; the tables have the real
D and n grid). Truths: P1 s_n = C r^((n−15)/2) (D/D0)^(p0 + q (n−15)/2), C = −7e-25, D0 = 50000, r = 0.03, p0 = 1.2, q = 0.1;
P2 s_n = A_n w(D), A_n = −7e-25/w(50000) · r^((n−15)/2); P3 P1 for n ≤ 17 and a D-independent floor 3e-30 (sign alternating) for n ≥ 19.
The matching choices must recover the held-out and the D 100000 value to relative 1e-9, noise-free: P1 → F1, F2, F5;
P2 → F3, F4; P3 → F6 at n ≥ 19. With multiplicative lognormal noise σ = 3% on every training value (200 seeds, seed 20261205),
the 90th percentile of |pred/truth − 1| of the matching choices at D 100000 must be ≤ 0.30. The planted stop harmonic must equal the closed form
(the first n whose planted |s| at D* is below θ, solved from the formula, not from the tables). PASS if all hold.
Controls: `--mutate=sign` (flip one training value of P1) and `--mutate=wrong` (P1's held-out truth ×1.01) must FAIL the 1e-9 recovery;
planted P4 (P1 for n ≤ 17, and an anomalous s_19 = 0.2 B at the held-out D only) must give hindcast verdict NOT SAFE; planted P5 (P1 with r = 1e-4) must give SAFE.

**C3 Hindcast D 50000** from D 10000, 20000, 32000 (h15, h17: three points; h19–h23: D 10000, 20000, because D 32000 has not closed h19).
Score: miss_n = |s_pred − s_act| / B (signed values), per choice and for the central prediction.
- V1 (the issue's wording): central miss_n < 0.01 for every n = 15 … 23.
- V2 (decision form): n* = the first n with |central pred| < θ; PASS if every m ≥ n* in D 50000's record has |s_m^act| < θ.
- V3 (spread): V2 for each choice; report the count that pass.
- **Verdict SAFE iff V1 and V2 both pass for every n; otherwise NOT SAFE, with the failing harmonics named.** V3 is reported,
  not voted.
Supporting hindcast (not in the verdict): D 32000's h15 and h17 from D 10000 and 20000, same scoring.
Control `--mutate=drop_last`: dropping D 32000 from the training set must change the central h15 prediction by > 1%
(the check is sensitive to its last point). FAIL if it does not.

**C4 Prediction at D 100000** from D 10000, 20000, 32000, 50000 (h19–h23 from D 10000, 20000, 50000), h15–h23: central, spread over choices,
and n* per choice. State the harmonic where the rule stops under the central prediction and under every choice. The statement carries C3's
verdict: a stop from a rule that failed its hindcast is reported as such.

**#1146's rule (b) at the largest D** is read, not re-run: the report says whether the same data point (D 50000's h19, fall 0.826 against 5e-5 and 4e-4 at the lower D)
breaks this test too. The answer is by comparison with C3's result at h19, written as it comes.

### Amendments after seeing results (the rules above are not edited)

- Added planted controls `sign_last` and `sign_p2` after the pre-registered `sign` did not fire.
- Added the stop-harmonic variants (r = 0.3 … 1e-4) to C2 after seeing every planted stop equal 19; r = 0.003 became 0.004 (tie).
- C1 as written fails at one stale row. A refined C1' (rows whose outcome is not "running") gives 22 of 22. This is stated here, not substituted for the verdict.
- `extras.py` and `margin.py` are post-hoc and carry no verdict.
