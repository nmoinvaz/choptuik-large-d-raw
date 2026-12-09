# desk: leave-one-out of the start predictor, then 3.019 at M 320 (t5's order, 2026-12-09)

Predictions written before any number below was computed. Clock at writing: see the first line of this block's commit.

Facts already in the logs (march/*.jsonl, m318/*.jsonl), before the LOO:

| D | start \|F\| (quad z, series Delta) | first Newton \|dz\| | \|F\| after call 1 | cut |
|---|---|---|---|---|
| 3.028 | 1.00e-2 | 0.59 | 1.6e-5 | 610 |
| 3.026 | 2.11e-2 | 0.99 | 5.4e-5 | 390 |
| 3.024 | 3.58e-2 | 2.22 | 1.5e-4 | 230 |
| 3.022 | 4.10e-2 | 3.11 | 2.2e-4 | 190 |
| 3.020 | 5.88e-2 | 6.13 | 4.0e-4 | 147 |
| 3.018 | 8.04e-2 | 13.8 | 2.5e-3 | 32 |

3.018 used the parabola through the converged states at 3.020, 3.022, 3.024 (`pilot.extrapolate_quad`, weights from P) for z, and Delta from the
M 512 series. The "quadratic through the last three converged states" is that same z predictor, so the two t5 names are one predictor in z. They differ
only in Delta: the series value (used) or the parabola's. The first Newton |dz| grew by 1.7, 2.2, 1.4, 2.0, 2.25 per 0.002: 13.8 at 3.018 is the trend
(2.25x), not an outlier. What broke at 3.018 is the cut of call 1 (32, against 147 at 3.020 and 190 at 3.022).

## Predictions, step 1 (norms over the whole 26881-vector, Delta included; max-abs over the vector)

LOO targets with a full triple of converged M 320 states above them: 3.022 (from 3.024, 3.026, 3.028) and 3.020 (from 3.022, 3.024, 3.026).

| quantity | prediction | wrong if |
|---|---|---|
| quad predictor, 3.020: 2-norm of z_conv - z_pred | 6 (4 to 9), within 30% of the first Newton \|dz\| 6.13 | outside 4 to 9 |
| quad, 3.022: same | 3 (2 to 4.5), the first Newton \|dz\| was 3.11 | outside 2 to 4.5 |
| quad, 3.020: max-abs, and where | 2 (0.7 to 5), in a p1 or c0 harmonic below 20, not in the tail | in a harmonic above 100 |
| ratio secant / quad 2-norm at 3.020 | 3 (1.5 to 10) | outside |
| ratio copy / secant 2-norm at 3.020 | 3 (1.5 to 10) | outside |
| growth quad 3.022 -> 3.020 of the 2-norm | 2.0 (1.5 to 2.6) | outside |
| the 2-norm to the extrapolated 3.018 (needs a converged state: not known) | not computed | |
| \|F\| at the predicted state | quad + series Delta: the logged 5.88e-2 (3.020), 4.10e-2 (3.022). Quad + quad Delta: within 2x of those (0.7x to 2x) with probability 0.7. Secant and copy: not evaluated (a pilot-format state and a chart build per predictor, an hour of work for no decision: no predictor change is on the table apart from Delta) | |
| mq 3.024 against mqr 3.024 (same D, converged with another plan) 2-norm | below 1e-6 (both converged to 1e-28; the plan only changes the quadrature) | above 1e-4 means the chart enters the dz |

Controls (to be run and printed): (1) my numpy parabola must reproduce the stored start state `mqs_D3.0200` / `mqs_D3.0220` (excluding Delta) to 1e-9;
(2) with the weights a and b swapped it must differ from it by more than 1e-3 (the control fires).

## Predictions, step 2: D 3.019 at M 320 from the parabola through 3.020, 3.022, 3.024 (Delta from the M 512 series)

P3 = (3.019 - 3.020)(3.019 - 3.022)(3.019 - 3.024) = -1.5e-8, against 4.8e-8 at 3.018, so 0.31 of 3.018's.

| quantity | prediction | wrong if | basis |
|---|---|---|---|
| start \|F\| | 0.026 (0.015 to 0.045); K3 1.7e6 | outside 0.015 to 0.045 | K3 x P3 |
| start steps | 1800 (1770 to 1850) | outside | 1889 at 3.020, 1824 at 3.018 |
| first Newton \|dz\| | 4.5 (3 to 7) | outside | 13.8 x 0.31 |
| \|F\| after call 1 | 3e-4 (1e-4 to 1e-3), cut 90 | above 1e-3 | cuts 147 at 3.020, 32 at 3.018 |
| calls to \|F\| < 1e-12 | 6 (4 to 8) | floor_cut fires before: probability 0.4 | 3.020 stalled at 1.1e-5 after 3 calls |
| converged | probability 0.55 inside the 3 h cap | | |
| wall per call, 6 threads | 1310 s (1250 to 1400) | outside | 1302, 1312 s idle |
| converged Delta | 2.19098 (2.1908 to 2.1912): the mean of the 3.020 solve and the predicted 3.018 solve (2.2033045, 2.178377) plus 1/8 of their second difference with 3.022 | outside | chord 2.190841, curvature +1.4e-4 |
| first-Jacobian pivot | 4.1e-5 (3.5e-5 to 5e-5) | below 1e-6 stops | |
| converged margin_min | 5.6e-4 (5.5 to 5.7e-4); stop below 2.8e-4 | | |

## Step 1 scored (`loo_predictor.py`, `loo_predictor.csv`, `.out`; controls: parabola reproduces the stored start to 1.7e-16 at 3.022 and 1.1e-16 at 3.020; `--mutate=swap` misses by 27 and 34 and exits 1)

Norms over the whole 26881-vector. dDelta of the parabola is -7.9e-5 (3.022) and -9.3e-5 (3.020); the march used the series Delta instead (4e-5 off at 3.020).

| D | predictor | \|z_conv - z_pred\|_2 | max-abs, block, harmonic |
|---|---|---|---|
| 3.022 | copy of 3.024 | 221 | 82.5, p1, 1 |
| 3.022 | secant (3.024, 3.026) | 22.8 | 11.3, p1, 1 |
| 3.022 | parabola (3.024, 3.026, 3.028) | 3.95 | 2.15, p1, 51 |
| 3.020 | copy of 3.022 | 247 | 96.7, p1, 1 |
| 3.020 | secant (3.022, 3.024) | 27.8 | 14.2, p1, 1 |
| 3.020 | parabola (3.022, 3.024, 3.026) | 5.39 | 2.86, p1, 57 |

| quantity | predicted | measured | verdict |
|---|---|---|---|
| parabola 2-norm at 3.020 | 6 (4 to 9) | 5.39 (first Newton \|dz\| 6.13) | in |
| parabola 2-norm at 3.022 | 3 (2 to 4.5) | 3.95 (first Newton 3.11) | in |
| parabola max-abs at 3.020, where | 2 (0.7 to 5), harmonic below 20 | 2.86, p1 harmonic 57 | size in, place missed (not above 100) |
| secant / parabola at 3.020 | 3 (1.5 to 10) | 5.2 | in |
| copy / secant at 3.020 | 3 (1.5 to 10) | 8.9 | in |
| growth of the parabola's 2-norm, 3.022 to 3.020 | 2.0 (1.5 to 2.6) | 1.37 | miss, below |
| mq 3.024 against mqr 3.024 | below 1e-6 | 0 (identical bits) | in, trivially |
| \|F\| with the parabola's Delta | within 2x of the series-Delta value | not evaluated | |

Reading. 3.018 used the parabola in z (the same as t5's "quadratic through the last three"), with the series Delta; its start |F| was 0.080, and 2.5e-3 after call 1. The predictor's error grows slowly (1.37 per 0.002, 5.39 at 3.020, so about 7.4 expected at 3.018),
but the first Newton step does not follow it: it is 0.79 (3.022), 1.14 (3.020) of that error, and at 3.018 13.8, about 1.9 times the expected 7.4. Newton overshoots more as D falls. So the weak point is the Newton step, not the predictor,
and the better remedy is a smaller step in D (3.019: the parabola's error scales with P3, 0.31 of 3.018's, so about 2.3).

## Step 2 scored (3.019 converged at 09:48 UTC, 5 calls, 6619 s, |F| 7.2e-29; the session stopped in the home internet outage 08:10 to 16:38, the run did not)

| quantity | predicted | measured | verdict |
|---|---|---|---|
| start \|F\| | 0.026 (0.015 to 0.045) | 0.0239 (K3 1.59e6) | in |
| start steps | 1800 (1770 to 1850) | 1838 | in |
| first Newton \|dz\| | 4.5 (3 to 7) | 1.18 | miss, 3.8x below |
| \|F\| after call 1 | 3e-4 (1e-4 to 1e-3), cut 90 | 8.07e-5, cut 296 | miss, below the range |
| \|F\| after calls 2 to 5 | not predicted | 6.6e-7, 4.5e-13, 6.4e-22, 7.2e-29 (|dz| 1.09, 7.5e-4, 1.3e-8) | |
| calls to < 1e-12 | 6 (4 to 8) | 4 | in; floor_cut did not fire |
| converged Delta | 2.19098 (2.1908 to 2.1912) | 2.19098734551 | in |
| wall per call | 1310 s (1250 to 1400) | 1303, 1300, 1322, 1323, 1323 | in |
| first-Jacobian pivot | 4.1e-5 (3.5 to 5e-5) | 3.1e-5 | miss, below (stop line 1e-6 not near) |
| converged margin_min | 5.6e-4 (5.5 to 5.7e-4) | 5.665e-4 | in |
| controls | sign and zero builds must fail B1 | both printed B1: FAIL (-1.6e-3 and -8.7e-3 against bar 4e-4) | fired. The `rc` words in `i1153m319.out` ("rc 0") are the date's, a bug of `run_m319.sh` (`$?` read inside the command substitution): read the B1 lines |

First-step |dz| per unit of P3 (1e-8): 3.024 0.040, 3.022 0.065, 3.020 0.128, 3.019 0.079, 3.018 (old, from 3.020/22/24) 0.29. The 3.018 value is out of line with its neighbours.

## Predictions, jac_diag at the converged 3.019 state (written 16:41 UTC, the run started 16:39)

| quantity | prediction | wrong if |
|---|---|---|
| sigma_min | 2.6e-7 (2.3 to 3.3e-7), continuing 8.2, 11.3, 15.2, 21.3 e-8 (steps accelerating) | outside 2e-7 to 4e-7 |
| pairing | the weakest 6 in pairs within 2%, probability 0.8 | an unpaired value below 1.5e-7: the unpaired modes of the 3.018 fail state (1.2e-8 at harmonic 203, 5.8e-8 at 219) are then present at a solved state, probability 0.15 |
| section, harmonics | centre 1.000, p1 harmonics 280 to 315 | a weak mode at harmonic below 250 |

## Predictions, D 3.018 from the parabola through 3.019, 3.020, 3.022 (Delta from the M 512 series; tag m318b), k3 1.7e6

P3 = (3.018 - 3.019)(3.018 - 3.020)(3.018 - 3.022) = -8.0e-9, 0.17 of the former 4.8e-8.

| quantity | prediction | wrong if |
|---|---|---|
| start \|F\| | 0.0136 (0.008 to 0.025) | outside |
| first Newton \|dz\| | 1.3 (0.5 to 4) | above 4 (the 3.018 anomaly is then not the predictor's distance) |
| \|F\| after call 1 | 1e-4 (3e-5 to 1e-3); P(cut >= 100) = 0.6 | above 1e-3 |
| outcome | converges within 6 calls with probability 0.5; floor_cut stop 0.3; other 0.2 | |
| converged Delta | 2.178377 (2.178375 to 2.178380) | outside: that would be the series offset (-0.99 x tail_est) failing |
| first-Jacobian pivot | 3.5e-5 (2.8 to 5e-5) | below 1e-6 stops |
| converged margin_min | 5.66e-4 (5.55 to 5.75e-4); stop below 2.8e-4 | |
| wall per call | 1310 s | |

## jac_diag at the converged 3.019 state: scored (17:02 UTC, 9 Dec 2026)

State `m319/m319r_D3.0190_M320.npz` (the replanned converged 3.019), unit `i1153diag319`, 6 threads, hp rev a449041d, outputs `m319/diag/diag319_*`.

| quantity | predicted | measured |
|---|---|---|
| sigma_min | 2.6e-7 (2.3 to 3.3e-7) | 2.4594e-7 (inside) |
| pairing | pairs | pairs: (2.4594, 2.4685), (3.650, 3.672), (4.185, 4.201), (5.408, 5.429) e-7 |
| section | centre 1.000 | centre 1.0 for all eight, nodes 0.0 |
| harmonics of the weakest | 280 to 315 | p1 311/313 (weakest), 283/285, 295/297, 293-297 (inside) |
| unpaired mode below 1.5e-7 | p 0.15 | none: the eight weakest are four pairs, all above 2.4e-7 |

Trend of sigma_min at 3.026, 3.024, 3.022, 3.020, 3.019: 8.2e-8, 1.13e-7, 1.52e-7, 2.13e-7, 2.46e-7. The ratio per 0.002 is 1.38, 1.35, 1.40, and 1.155 per 0.001 (1.33 per 0.002).
The unpaired modes of the 3.018 fail state (1.2e-8 at harmonic 203, 5.8e-8 at 219) are not at 3.019. This is the f64 spectrum of a converged state (error bar: none, a single eigen/singular-value computation with the iteration count in the log; the "8 iterations" columns agree to 4 digits or better except sigma 6, 0.1%).

## 3.018 from 3.019/3.020/3.022: scored (19:03 UTC, 9 Dec 2026; tag m318b, folder `m318b/`, unit `i1153m318b`)

Start: Z1 `m319/m319r_D3.0190_M320.npz`, Z2 `march/mqfr_D3.0200_M320.npz`, Z3 `march/mq_D3.0220_M320.npz`, Delta0 from the M 512 series. Controls: the sign and zero builds fail B1 (m318bs_sign_build.out, m318bs_zero_build.out), the real build passed B1 and B2. 6 threads, hp rev a449041d.
Converged in 5 Newton calls, reason tol (|F| 8.62e-30 below 1e-28), Delta 2.17837800601469063150247345900. The replan at the state's own plan (1718 steps) kept the same |F| in 0 calls (`m318br_*`).

| quantity | predicted | measured |
|---|---|---|
| start \|F\| | 0.0136 (0.008 to 0.025) | 0.01871 (inside; K3 2.34e6 against 1.7e6) |
| first \|dz\| | 1.3 (0.5 to 4) | 0.891 (inside) |
| \|F\| after call 1 | about 1e-4 | 6.58e-5 |
| converges within 6 calls | p 0.5 | yes, 5 calls: \|F\| 6.58e-5, 1.32e-7, 8.39e-14, 8.62e-23, 8.62e-30; dz 0.891, 0.519, 1.4e-4, 1.5e-9, 1.6e-18 |
| floor_cut stop | p 0.3 | did not fire |
| converged Delta | 2.178377 (2.178375 to 2.178380) | 2.178378006 (inside) |
| pivot | 3.5e-5 | 4.01e-5 (4.0147e-5 at calls 2 to 5) |
| margin | 5.66e-4 | 5.723e-4 |
| wall per call | 1310 s | 1564, 1461, 1329, 1329, 1324 s (call 1 and 2 beside the hp build) |

First |dz| per 1e-8 of P3 = (D-D1)(D-D2)(D-D3): 3.019 (P3 1.5e-8) 0.79; this 3.018 (P3 8e-9) 1.11; the old 3.018 (P3 4.8e-8) 2.9. The new start sits within 1.4x of 3.019, the old one was 3.7x out of line.
Reading: 3.018 is solvable at M 320 from the nearer nodes. The old attempt started from a parabola through 3.020/3.022/3.024, 0.002 to 0.006 from 3.018, and its first Newton step overshot; this one starts from nodes 0.001 to 0.004 away and converges. Not a fold at M 320 down to 3.018.
