# Forecast D3.010890625q, written 23:27 UTC before the run (not yet launched)

Disclosure: written after h's call 1 (23:25:38: lam 0.5, max|dz| 5.41, |F| 1.96e-2 to 8.04e-2) and after t5's 23:26 forecast (q passes its gate P 0.5); before any line of this run.
Basis: the copy's |F| is linear in h (about 636 |h|): 9.9e-3 at h 1.5625e-5. Lane B (`../D3.01090625c/`, h 3.125e-5 from cf): call 1 lam 1, max|dz| 4.43, 1.95e-2 to 3.50e-2 (c = |F1| / |F0|^2 = 92); h (`../D3.010875h/`, h 3.125e-5 from cg): lam 0.5, max|dz| 5.41, 1.96e-2 to 8.04e-2. cg's calls 1 to 3: c 2.35, 30.5, 1.5. max|dz| / |F0| was 227 at lane B and 276 at h.
At half the step the nonlinear part of the first step falls with |F0|^2: c |F0|^2 with c 92 to 200 and |F0| 9.9e-3 gives 9e-3 to 2e-2 at lam 1.
Third-derivative miss of t5's parabola: its error goes with the product of the distances to the three nodes: 8.0e-14 here against 2.4e-13 at h, so a third of h's (t5's expectation for h: 4e-8).
Both runs together: 18 threads on 18 cores; cg's calls 1 and 2 (8 threads, 10 busy beside) took 1821 and 1757 s.

| quantity | forecast | range |
|---|---|---|
| state 0: max\|F\|, tilted steps | 9.9e-3, 2431 (the replan's plan; P 0.9) | 8e-3 to 1.3e-2 |
| state 0 time | 35 s | 25 to 60 |
| call 1: max\|dz\| | 2.6 | 1.6 to 4.5 |
| call 1: lam | 1, P 0.65 | |
| call 1: max\|F\| after | 1.1e-2 | 3e-3 to 4e-2 (P(below the state's 9.9e-3) 0.45) |
| call 1: dDelta | +1e-6 | -4e-6 to +4e-6 |
| call 2: max\|F\| after | 8e-4 | 5e-5 to 8e-3 |
| call 3: max\|F\| after | 2e-5 | 1e-7 to 3e-3 |
| P(max\|F\| <= 1e-3 after call 3: the gate passes) | 0.6 | (t5: 0.5) |
| P(converges by call 7, given the pass) | 0.8 | |
| time per call, 8 threads beside h's 10 | 30 min (26 to 36) | |
| Delta - Delta0 at the end (if it converges) | +1e-8 | within 1e-7 P 0.7; within 1e-6 P 0.95 |
| gate stop after call 3 (if it fails) | about 01:10 UTC | 00:55 to 01:25 |
| the run ends (if it converges at call 6 or 7) | about 02:45 UTC | 02:10 to 03:30 |

## Launch and start scored (launched 23:27:38 UTC; state 0 at 23:28:20, read by me at 23:28 from `run.log`)

Start file `../D3.01090625cg/nh31090625cgr_D3.010906_M320.npz`, 8 threads, hp rev 449a5924, A 0.00145, jac f64.
State 0: max |F| 9.80e-03, Delta 2.0786082394041330 (-4.12e-17 low part), 2431 tilted steps, margin 5.649e-04, min(c-x) -2.381e-03, end rel 7.24e-04, 39 s. Call 1 of at most 8 started 23:28:20.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| state 0 max\|F\| | 9.9e-3 (8e-3 to 1.3e-2) | 9.80e-3 | hit |
| tilted steps | 2431 (P 0.9) | 2431 | hit |
| state 0 time | 35 s (25 to 60) | 39 s | hit |

## Call 1 scored (ended 00:08:03 UTC, 2342 s; read by me at 00:08 from `run.log`)

`newton 0: |F| 9.80e-03 |dz| 2.26e+00 lam 1 dDelta +9.04e-06 Delta 2.078617277690872 piv 2.0e-05..1.8e+01 t 2341.6s`, then state 1: max |F| 9.56e-02, Delta 2.0786172776908716 (+1.67e-16), 2431 tilted steps, margin 5.621e-04, end rel 6.11e-06, 41 s.
`|F| 9.80e-03 -> 9.56e-02: a cut of 0.103 with max|dz| 2.26e+00 above 1e-12 is not a floor`; the run goes on (min_cut 0). Delta minus Delta0 = +9.04e-06. c = |F1| / |F0|^2 = 995; max|dz| / |F0| = 231.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| max\|dz\| | 2.6 (1.6 to 4.5) | 2.26 | hit |
| lam | 1, P 0.65 | 1 | hit |
| max\|F\| after | 1.1e-2 (3e-3 to 4e-2) | 9.56e-2 | miss, 2.4x above the range |
| P(below the state's 9.9e-3) | 0.45 | rose 9.8x | miss |
| dDelta | +1e-6 (-4e-6 to +4e-6) | +9.04e-6 | miss, above |
| time | 30 min (26 to 36), ends about 23:58 | 39.0 min, ends 00:08:03 | miss: h (10 threads) beside it the whole call (h's call 2 29.1 min against 21.1 alone); this call took 2342 s |

Reading. The rise is not smaller at the quarter step: |F| after call 1 is 1.96e-2 to 8.04e-2 at h (x4.1, lam 0.5), 1.95e-2 to 3.50e-2 at lane B (x1.8, lam 1), 9.80e-3 to 9.56e-2 here (x9.8, lam 1). A full step of max|dz| 2.3 to 5.4 leaves max|F| at 0.03 to 0.1 whatever the start |F| (1e-2 to 2e-2). My forecast took the first-step error as c |F0|^2 with a constant c (92 to 200); c here is 995. The error is not quadratic in |F0|; max|dz| / |F0| is 231 here and 227, 276 at the other two.
Delta moves +9.0e-6 above Delta0 as h's did (+5.7e-6, +2.5e-5 after two calls).

## Forecast for call 2 (written 00:08 UTC, call 2 started 00:08:03, before it ends)

Basis: h's call 2 from 8.04e-2 (lam 1, max|dz| 12.8, rose to 8.77e-2, dDelta +1.93e-5); this state is 9.56e-2.
h's call 3 (started 23:55:19) ends at its gate about 00:24; q has the machine from then on (8 threads alone: cg's calls 3 to 6 took 1363 to 1378 s).

| quantity | forecast | range |
|---|---|---|
| max\|dz\| | 9 | 2.5 to 25 |
| lam | 1, P 0.45 (0.5: P 0.3; below: P 0.25) | |
| max\|F\| after | 8e-2 | 1e-2 to 3e-1 |
| P(max\|F\| after below the state's 9.56e-2) | 0.45 | |
| dDelta | +1e-5 | -3e-5 to +5e-5 |
| time | 30 min (25 to 36), ends about 00:38 | 00:33 to 00:45 |
| P(max\|F\| <= 1e-3 after call 3: q's gate passes), revised from 0.6 | 0.04 | |
| the gate stops q after call 3 | about 01:10 (01:00 to 01:25), P 0.96 | |

## Call 2 scored (ended 00:45:37 UTC, 2254 s; read by me at 00:46 from `run.log`)

`newton 0: |F| 9.56e-02 |dz| 1.02e+01 lam 0.25 dDelta +1.78e-05 Delta 2.078635047984016 piv 2.0e-05..2.1e+01 t 2254.0s`, then state 2: max |F| 6.49e-02, Delta 2.0786350479840161 (+9.69e-17), 2431 tilted steps, margin 5.620e-04, end rel 4.65e-06 (41 s).
`|F| 9.56e-02 -> 6.49e-02: a cut of 1.47 with max|dz| 1.02e+01 above 1e-12 is not a floor`; the run goes on. Delta minus Delta0 is +1.78e-5 plus call 1's +9.0e-6, about +2.7e-5.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| max\|dz\| | 9 (2.5 to 25) | 10.2 | hit |
| lam | 1 P 0.45; 0.5 P 0.3; below P 0.25 | 0.25 | hit, in the branch of P 0.25 |
| max\|F\| after | 8e-2 (1e-2 to 3e-1) | 6.49e-2 | hit |
| max\|F\| below the state's 9.56e-2 | P 0.45 | yes | event happened |
| dDelta | +1e-5 (-3e-5 to +5e-5) | +1.78e-5 | hit |
| time | 30 min (25 to 36), ends about 00:38 (00:33 to 00:45) | 37.6 min, ended 00:45:37 | miss, 1 minute past the range: the forecast was written at 00:08, before t5's 00:12 order put the gamma job on the other 10 threads from 00:26:51; the 18 cores were full |

## Forecast for call 3 (written 00:47 UTC, call 3 started 00:46:17, before it ends)

Basis: call 2 from 6.49e-2 (lam 0.25, max|dz| 10.2). h's three calls rose, rose, fell from 1.96e-2 to 7.87e-2 at the same pattern. The gamma job shares the cores (10 + 8 threads).

| quantity | forecast | range |
|---|---|---|
| max\|dz\| | 10 | 3 to 30 |
| lam | 0.25 P 0.4; 0.5 P 0.25; 1 P 0.2; below 0.25 P 0.15 | |
| max\|F\| after | 5e-2 | 5e-3 to 2e-1 |
| P(max\|F\| <= 1e-3 after call 3: q's gate passes) | 0.03 | |
| dDelta | +1e-5 | -3e-5 to +5e-5 |
| time | 38 min (33 to 45), ends about 01:24 | 01:19 to 01:31 |
| the gate stops q after call 3 | about 01:25 (01:20 to 01:32), P 0.97 | |

## Call 3 scored, and the gate stop (ended 01:25:40 UTC, 2321 s; read by me at 01:25 from `run.log` and the json)

`newton 0: |F| 6.49e-02 |dz| 2.66e+00 lam 1 dDelta -7.06e-06 Delta 2.078627992968763 piv 2.0e-05..1.8e+01  t 2321.2s`, then state 3: max |F| 5.60e-03, Delta 2.0786279929687628 (+5.82e-17), 2431 tilted steps, margin 5.620e-04, end rel 1.48e-07 (42 s).
The run ended by its gate (reason `gate`, converged False, 3 calls, 7082 s, rc 1): `|F| 6.5e-02 -> 5.6e-03 at call 3: ... |F| below 0.001 after 3 calls`. Delta minus Delta0 is +1.975e-5, above the 1e-6 bar, so no replan (chain check: no).
`_fail.npz` holds state 3 (max |F| 5.60e-3), not the state of call 2.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| max\|dz\| | 10 (3 to 30) | 2.66 | miss, 0.34 below the range |
| lam | 0.25 P 0.4; 0.5 P 0.25; 1 P 0.2; below 0.25 P 0.15 | 1 | hit, in the branch of P 0.2 |
| max\|F\| after | 5e-2 (5e-3 to 2e-1) | 5.60e-3 | hit, at the low edge: 9 times below the point value |
| P(max\|F\| <= 1e-3, the gate passes) | 0.03 | no (5.6e-3) | event of P 0.97 happened |
| dDelta | +1e-5 (-3e-5 to +5e-5) | -7.06e-6 | in range, sign missed |
| time | 38 min (33 to 45), ends about 01:24 (01:19 to 01:31) | 38.7 min, ended 01:25:40 | hit |
| the gate stops q after call 3 | about 01:25 (01:20 to 01:32), P 0.97 | 01:25:40 | hit |

What the three calls show (the Armijo path from 9.80e-3):

| call | max\|F\| before -> after | lam | max\|dz\| | dDelta | after / before^2 |
|---|---|---|---|---|---|
| 1 | 9.80e-3 -> 9.56e-2 | 1 | 2.26 | +9.04e-6 | 1000 |
| 2 | 9.56e-2 -> 6.49e-2 | 0.25 | 10.2 | +1.78e-5 | 7.1 |
| 3 | 6.49e-2 -> 5.60e-3 | 1 | 2.66 | -7.06e-6 | 1.33 |

Call 3 fell 11.6 times at lam 1 with a step of max |dz| 2.66, the smallest of the walk since call 1. Quadratic behavior would give about 4e-5 at call 4 if the ratio held at 1.3 (it fell from 1000 to 7 to 1.3, so it may not).
The gate (kept as written by t5's 00:12 order) ended the run before call 4 could show it. The decision on a continuation from `_fail.npz` is t5's.
