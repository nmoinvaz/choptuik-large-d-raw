# Forecast D3.010875h, written 22:20 UTC before the run (not yet launched)

Disclosure: written after cg's calls 1 to 4 and before its call 5 (22:17 to about 22:40) and before any line of this run. t5's Delta0 (22:18) is read as given; no number of this run is known.
Basis: lane B's `../D3.01090625c/` (the same h 3.125e-5 copy of cf: state 0 max|F| 1.95e-2, call 1 lam 1 to 3.50e-2, max|dz| 4.43, dDelta -1.59e-6, 2199.9 s at 8 threads while 10 threads ran another job) and `../D3.01090625cg/` (calls 1 to 4: 3.50e-2 to 2.88e-3 (c 2.35), 2.53e-4 (c 30.5), 9.81e-8 (c 1.5), 5.79e-14 (c 6.0); calls 1 and 2 shared the machine and took 1821 and 1757 s, calls 3 and 4 alone 1370 and 1378 s). The copy's |F| is about 636 |h| = 2.0e-2.
Here call 1 starts at the copy's |F| (as c did) and, with min_cut 0, is kept; the cg walk follows from its state at 3.5e-2, so I expect one call more than cg: calls 2, 3, 4, 5, 6 as cg's 1, 2, 3, 4, 5, and the end by tol at call 7.
The cg replan (8 threads) runs beside this job (10 threads), so the calls take cg's calls 1 and 2 time.

| quantity | forecast | range |
|---|---|---|
| state 0: max\|F\|, tilted steps, margin | 2.0e-2, 2366, 5.7e-4 | 1.7e-2 to 2.6e-2; steps 2366 P 0.9 |
| state 0 time at 10 threads (with the replan beside) | 45 s | 35 to 70 |
| call 1: max\|dz\| | 4.8 | 3 to 9 |
| call 1: lam | 1, P 0.7 | |
| call 1: max\|F\| after | 4e-2 | 2.5e-2 to 8e-2 (rise, cut 0.5 with a range 0.25 to 0.8) |
| call 1: dDelta | -2e-6 | -5e-7 to -8e-6 |
| call 2: max\|F\| after | 4e-3 | 5e-4 to 2e-2 |
| call 3: max\|F\| after | 4e-4 | 1e-5 to 3e-3 |
| P(max\|F\| <= 1e-3 after call 3: the gate passes) | 0.55 | |
| call 4: max\|F\| after (given a pass) | 2e-7 | 1e-9 to 1e-5 |
| call 5: max\|F\| after (given a pass) | 1e-13 | 1e-15 to 1e-10 |
| call 6: max\|F\| after (given a pass) | 3e-26 | 1e-27 to 1e-23 |
| P(converges by call 7, reason tol) | 0.5 | by it_max 8: 0.6 |
| time per call, 10 threads beside the replan | 29 min | 24 to 36 |
| Delta - Delta0 at the end (if it converges) | +1e-7 | -5e-7 to +5e-7; within 1e-6 P 0.85 |
| the run ends | about 02:20 UTC | 01:50 to 03:10 |
| if the gate fails: the run stops after call 3 | about 00:40 UTC | |
| P(the chain check says yes and the replan starts) | 0.45 | |

Reading rule for the score: the replan starts only after convergence and a Delta within 1e-6 of Delta0; a gate stop or a Delta miss ends the chain with no replan (probe_stop.txt).

## Launch and start scored (launched 23:03:41 UTC after cg converged 23:03:26 and its replan started; state 0 at 23:04:09, read by me at 23:04 from `run.log`)

Start file `../D3.01090625cg/nh31090625cg_D3.010906_M320.npz`, 10 threads, hp rev 449a5924 (main 449a59248), A 0.00145, jac f64. Launched 23:03:41, 2 minutes before my 23:05 plan, the replan being up 15 s after cg's end.
State 0: max |F| 1.96e-02, Delta 2.0783661505638693 (-1.27e-16 low part), 2366 tilted steps, margin 5.641e-04, min(c-x) -2.382e-03, end rel 1.45e-03, 25 s. Call 1 of at most 8 started 23:04:09.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| state 0 max\|F\| | 2.0e-2 (1.7e-2 to 2.6e-2) | 1.96e-2 | hit |
| tilted steps | 2366 (P 0.9) | 2366 | hit |
| margin | 5.7e-4 | 5.641e-4 | hit |
| state 0 time | 45 s (35 to 70) | 25 s | miss, below (the replan's first 13 s plan step is not on the same cores yet) |

## Call 1 scored (ended 23:25:38 UTC, 1264 s; read by me at 23:25 from `run.log`)

`newton 0: |F| 1.96e-02 |dz| 5.41e+00 lam 0.5 dDelta +5.74e-06 Delta 2.078371893895871 piv 2.0e-05..1.8e+01 t 1263.8s`, then state 1: max |F| 8.04e-02, Delta 2.0783718938958708 (-1.43e-16), 2366 tilted steps, margin 5.613e-04, end rel 7.25e-04, 25 s.
`|F| 1.96e-02 -> 8.04e-02: a cut of 0.244 with max|dz| 5.41e+00 above 1e-12 is not a floor`; the run goes on (min_cut 0). Delta minus Delta0 = +5.74e-06 (the end bar of 1e-6 is for convergence, not for this call).

| quantity | forecast | actual | verdict |
|---|---|---|---|
| max\|dz\| | 4.8 (3 to 9) | 5.41 | hit |
| lam | 1, P 0.7 | 0.5 | miss (the line search halves the step; c's call 1 took lam 1) |
| max\|F\| after | 4e-2 (2.5e-2 to 8e-2) | 8.04e-2 | miss, at the top edge (8.04e-2 against 8e-2) |
| cut | 0.5 (0.25 to 0.8) | 0.244 | miss, just below |
| dDelta | -2e-6 (-5e-7 to -8e-6) | +5.74e-6 | miss, wrong sign |
| time | 29 min (24 to 36) | 21.1 min | miss, below: the replan finished at 23:04:21 and the machine had 8 idle threads; calls 3 to 6 of cg (alone) took 22.8 min at 8 threads |

Reading. The step is larger than at c (max|dz| 5.41 against 4.43, at |F0| 1.96e-2 and 1.95e-2) and the residual at lam 0.5 is higher than c's at lam 1 (8.04e-2 against 3.50e-2): the nonlinearity along the step is stronger at D 3.010875 than at 3.01090625, as at c2 (h 6.25e-5: lam 1, max|dz| 9.10, 3.92e-2 to 7.25e-2). So the copy's walk is in the c2 regime (c2g stalled at 4e-3 after 3 calls).

## Forecast for call 2 (written 23:26 UTC, call 2 started 23:25:38, before it ends)

Basis: cg's call 1 from 3.50e-2 (lam 1, max|dz| 1.91, to 2.88e-3, c 2.35) and c2g's calls (3.92e-2 to 7.25e-2, 1.05e-2 at lam 1; stalled at 4e-3). max|dz| / |F0| was 276 here at call 1 against 55 at cg's call 1.

| quantity | forecast | range |
|---|---|---|
| max\|dz\| | 3.5 | 2.2 to 6 |
| lam | 1, P 0.5 (0.5: P 0.3; below: P 0.2) | |
| max\|F\| after | 3e-2 | 5e-3 to 1.2e-1 |
| P(max\|F\| after call 2 below the state's 8.04e-2) | 0.8 | |
| dDelta | -4e-6 | -1.5e-5 to +2e-6 |
| Delta - Delta0 after | +1.5e-6 | -1e-5 to +6e-6; within 1e-6 P 0.25 |
| time | 21 min (19 to 25), ends about 23:47 | 23:44 to 23:51 |
| P(max\|F\| <= 1e-3 after call 3, the gate passes), revised from 0.55 | 0.15 | |
| P(converges by call 8) | 0.15 | |
| if the gate fails: the run stops after call 3, about 00:30 UTC | P 0.85 | |

## Call 2 scored (ended 23:55:19 UTC, 1745 s; read by me at 23:55 from `run.log`)

`newton 0: |F| 8.04e-02 |dz| 1.28e+01 lam 1 dDelta +1.93e-05 Delta 2.078391205794405 piv 2.0e-05..1.8e+01 t 1745.0s`, then state 2: max |F| 8.77e-02, Delta 2.0783912057944045 (+3.24e-17), 2366 tilted steps, margin 5.584e-04, end rel 8.83e-06, 36 s.
`|F| 8.04e-02 -> 8.77e-02: a cut of 0.916 with max|dz| 1.28e+01 above 1e-12 is not a floor`; the run goes on (min_cut 0). Delta minus Delta0 = +2.5e-05 (call 1: +5.74e-06): moving away from Delta0. c = |F1| / |F0|^2 = 13.6; max|dz| / |F0| = 159.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| max\|dz\| | 3.5 (2.2 to 6) | 12.8 | miss, 2x above the range: the step grew from 5.41 |
| lam | 1, P 0.5 | 1 | hit |
| max\|F\| after | 3e-2 (5e-3 to 1.2e-1) | 8.77e-2 | in range, at the upper end |
| P(max\|F\| after below the state's 8.04e-2) | 0.8 | rose to 8.77e-2 | miss |
| dDelta | -4e-6 (-1.5e-5 to +2e-6) | +1.93e-5 | miss, wrong sign and above |
| Delta - Delta0 after | +1.5e-6 (-1e-5 to +6e-6) | +2.5e-5 | miss |
| time | 21 min (19 to 25), ends about 23:47 | 29.1 min, ends 23:55:19 | miss: q (8 threads) started 23:27:38 and shared the cores (18 threads on 18); call 1 alone took 21.1 min |

Reading. Two calls in, max|F| went 1.96e-2, 8.04e-2, 8.77e-2 and the step 5.41, 12.8. This is c2g's picture (3 calls, stalled at 4e-3 at h 6.25e-5) with a smaller start, so a walk at h 3.125e-5 from cg is not in the basin of the plain Newton step. Newton's step is no longer shrinking: the walk is not converging.

## Forecast for call 3 (written 23:55 UTC, call 3 started 23:55:19, before it ends)

| quantity | forecast | range |
|---|---|---|
| max\|dz\| | 10 | 3 to 30 |
| lam | 0.5 P 0.35; 1 P 0.35; below 0.5 P 0.3 | |
| max\|F\| after | 6e-2 | 5e-3 to 3e-1 |
| P(max\|F\| <= 1e-3 after call 3: the gate passes) | 0.02 | |
| dDelta | +1e-5 | -3e-5 to +5e-5 |
| time | 29 min (24 to 33; q beside it), ends about 00:24 | 00:19 to 00:29 |
| the run stops at the gate (reason gate) | P 0.97 | |

## Call 3 scored and the stop (call ended 00:26:05, 1846 s; gate stop 00:26:42; read by me at 00:26 from `run.log`)

`newton 0: |F| 8.77e-02 |dz| 1.09e+01 lam 0.25 dDelta -1.27e-05 Delta 2.078378532555814 piv 2.0e-05..3.2e+01 t 1846.4s`, then state 3: max |F| 7.87e-02, Delta 2.0783785325558140, 2366 tilted steps, margin 5.585e-04, end rel 6.72e-06 (36 s).
`|F| 8.8e-02 -> 7.9e-02 at call 3: the jump's stop rule (gate; min cut 0, |F| below 0.001 after 3 calls)`. The run ended `gate, converged False`, 3 steps, 4981 s, max resident set 2.82 GB, `job rc 1`. `chk_rp.py` said no: the chain did not start the replan (`probe_stop.txt`). Delta minus Delta0 at the stop is +1.238e-5 (the fail file's Delta; not a converged value).

| quantity | forecast | actual | verdict |
|---|---|---|---|
| max\|dz\| | 10 (3 to 30) | 10.9 | hit |
| lam | 0.5 P 0.35; 1 P 0.35; below 0.5 P 0.3 | 0.25 | hit, in the branch of P 0.3 |
| max\|F\| after | 6e-2 (5e-3 to 3e-1) | 7.87e-2 | hit |
| the gate passes | P 0.02 | no | hit |
| dDelta | +1e-5 (-3e-5 to +5e-5) | -1.27e-5 | miss on the sign, inside the range |
| call time | 29 min (24 to 33), ends about 00:24 (00:19 to 00:29) | 30.8 min, ended 00:26:05 | hit on the range for the time, 2 minutes after the point |
| the run stops at the gate | P 0.97 | stopped at 00:26:42 | hit |

Reading of the three calls (all at h 3.125e-5 from cg, lam 0.5, 1, 0.25): max |F| 1.96e-2 -> 8.04e-2 -> 8.77e-2 -> 7.87e-2, max |dz| 5.4, 12.8, 10.9, Delta moves +5.7e-6, +1.9e-5, -1.3e-5. The walk does not converge from the copy start at h 3.125e-5. Per t5's rule of 23:26, q (h 1.5625e-5) now decides whether the walk can go on at that h.
