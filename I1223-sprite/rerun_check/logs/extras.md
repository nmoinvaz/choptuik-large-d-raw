## Table 1: own shift s_n per D (M 48 tail), Delta units and in units of B = 2.1e-25 (theta = 0.01 B = 2.1e-27)

| n | D 10000 | D 20000 | D 32000 | D 50000 |
|---|---|---|---|---|
| h15 | -2.135e-26 (1.02e-01 B; 0 steps, released) | -2.919e-25 (1.39e+00 B; 1 step, released) | -5.464e-25 (2.60e+00 B; 1 step, released) | -7.510e-25 (3.58e+00 B; 1 step, floor) |
| h17 | -1.005e-27 (4.79e-03 B; 0 steps, released) | -1.423e-26 (6.78e-02 B; 0 steps, released) | -2.827e-26 (1.35e-01 B; 0 steps, released) | -4.971e-26 (2.37e-01 B; 1 step, released) |
| h19 | -5.063e-32 (2.41e-07 B; 0 steps, released) | +5.853e-30 (2.79e-05 B; 0 steps, released) | not closed | -4.108e-26 (1.96e-01 B; 0 steps, released) |
| h21 | -3.338e-32 (1.59e-07 B; 0 steps, released) | +6.078e-30 (2.89e-05 B; 0 steps, released) | not closed | -8.068e-30 (3.84e-05 B; 0 steps, released) |
| h23 | +1.474e-31 (7.02e-07 B; 0 steps, released) | -1.029e-29 (4.90e-05 B; 0 steps, released) | not closed | -5.149e-29 (2.45e-04 B; 0 steps, released) |

## Table 2: the stored ladder records' bars (D 32000 and D 100000 have no record yet)

| D | err_resid | err_tail | err_sum | record per_harmonic change (taken) vs this reader's taken |
|---|---|---|---|---|
| 10000 | 2.1332e-26 | 2.2359e-26 | 4.3692e-26 | h15 +0.000e+00 / +0.000e+00; h17 +0.000e+00 / +0.000e+00; h19 +0.000e+00 / +0.000e+00; h21 +0.000e+00 / +0.000e+00; h23 +0.000e+00 / +0.000e+00 |
| 20000 | 3.2260e-26 | 2.2981e-26 | 5.5242e-26 | h15 -2.876e-25 / -2.876e-25; h17 +0.000e+00 / +0.000e+00; h19 +0.000e+00 / +0.000e+00; h21 +0.000e+00 / +0.000e+00; h23 +0.000e+00 / +0.000e+00 |
| 50000 | 2.1152e-25 | 8.2666e-27 | 2.1979e-25 | h15 -5.518e-25 / -5.518e-25; h17 -2.490e-25 / -2.490e-25; h19 +0.000e+00 / -4.108e-26 |

## Table 3: log-slope of |s_n| in D between consecutive far points (d ln|s| / d ln D), and the sign sequence

| n | slopes (10000-20000, 20000-32000, 32000-50000) | signs by D 10000, 20000, 32000, 50000 |
|---|---|---|
| h15 | 10000->20000: +3.77; 20000->32000: +1.33; 32000->50000: +0.71 | ---- |
| h17 | 10000->20000: +3.82; 20000->32000: +1.46; 32000->50000: +1.26 | ---- |
| h19 | 10000->20000: +6.85 (sign flips); 20000->50000: +9.67 (sign flips) | -+?- |
| h21 | 10000->20000: +7.51 (sign flips); 20000->50000: +0.31 (sign flips) | -+?- |
| h23 | 10000->20000: +6.13 (sign flips); 20000->50000: +1.76 | +-?- |

## Table 4: hindcast D 50000, best choice per harmonic (what an oracle that picks the best fit for each n would score)

| n | actual | best choice | its prediction | miss / B | needs < 0.01 | pass |
|---|---|---|---|---|---|---|
| h15 | -7.510e-25 | F4 node_last | -7.643e-25 | 6.334e-02 | 0.01 | NO |
| h17 | -4.971e-26 | F2 pl_last2 | -5.424e-26 | 2.156e-02 | 0.01 | NO |
| h19 | -4.108e-26 | F6 floor_max | +1.029e-29 | 1.956e-01 | 0.01 | NO |
| h21 | -8.068e-30 | F6 floor_max | +1.029e-29 | 8.741e-05 | 0.01 | yes |
| h23 | -5.149e-29 | F4 node_last | -2.720e-29 | 1.156e-04 | 0.01 | yes |

## Table 6: rule (b)'s fall |s_19 / s_17| per D

| D | |s_17| | |s_19| | fall |
|---|---|---|---|
| 10000 | 1.0053e-27 | 5.0631e-32 | 5.0365e-05 |
| 20000 | 1.4235e-26 | 5.8527e-30 | 4.1116e-04 |
| 50000 | 4.9712e-26 | 4.1075e-26 | 8.2626e-01 |

## Table 5: D 50000's late shifts in two runs of the same stages (tail log; the rerun that took h19's step)

| stage | tail log: own shift s_n (untaken pending - carried) | rerun from h19-converged state: first record's dDelta_full | rerun: what was taken (Delta move) |
|---|---|---|---|
| h19 | -4.108e-26 (all of it h19's untaken pending) | -4.108e-26 | -4.108e-26 |
| h21 | -8.068e-30 | +1.510e-28 | +0.000e+00 |
| h23 | -5.149e-29 | +1.117e-28 | +6.686e-36 |
