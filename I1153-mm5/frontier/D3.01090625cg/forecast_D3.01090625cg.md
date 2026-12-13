# Forecast D3.01090625cg, written 20:29 UTC before the run starts

Disclosure: written after D3.010875c2g's result (gate failed, 4.14e-3) and t5's forecast (P gate 0.3).
Basis: `../D3.01090625c/` call 1: max |F| 1.955e-2 to 3.502e-2 at lam 1 (cut 0.558), max|dz| 4.43, c 91.6, dDelta -1.59e-6, pivot 1.986e-5. The c2 analogue at twice the distance: 3.92e-2 to 7.25e-2, dz 9.10;
its continuation c2g: 7.25e-2, 1.05e-2, 4.84e-3, 4.14e-3 (lam 1, 1/2, 1; dz 3.58, 1.02, 0.53; c 2.0, 44, 177).
If everything scaled with h, this run runs at half of c2g's max|dz| and max|F| until the wall (max|F| 4e-3 / 2 = 2e-3 if linear in h; 1e-3 if quadratic). So the gate (1e-3) is at the edge.

| Quantity | Mine (range) | t5 |
|---|---|---|
| state 0: max\|F\|, steps, margin | 3.50e-2 (3.4e-2 to 3.6e-2), 2366, 5.657e-4 (state 1 of `../D3.01090625c/`) | |
| call 1: full max\|dz\| | 1.8 (0.7 to 5) | |
| call 1: lam | 1 (P 0.6; 1/2: 0.25; less: 0.15) | |
| call 1: max\|F\| after | 5e-3 (1e-3 to 2e-2) | |
| call 1: cut | 7 (1.7 to 35) | |
| call 1: dDelta | +1e-6 (-3e-6 to +3e-6) | |
| calls 2 and 3: cuts | 2.5 and 1.5 | |
| max\|F\| after 3 calls | 1.2e-3 (1.5e-4 to 5e-3) | |
| P(gate passes: max\|F\| < 1e-3 after 3 calls) | 0.30 | 0.3 |
| P(converges to 1e-26 within 8 calls) | 0.08 | |
| Delta - Delta0 at the end of call 3 within 1e-6 | 0.5 | |
| time per call, 8 threads beside the 10-thread job | 36 min (30 to 42) | |
| time to the gate (3 calls) | 108 min (90 to 126), about 22:20 | |
| peak memory | 2.8 GB RSS (2 to 4) | |

## Start scored (20:29:37 UTC, `run.log`, read by me)

State 0: max |F| 3.50e-02 (hit), 2366 tilted steps (hit), margin 5.657e-04 (hit), Delta 2.0788484958523337 (Delta0 - 1.59e-06, the call-1 move of `../D3.01090625c/`), end rel 6.51e-06, 27 s. Code rev in the log: 449a5924, jac f64. Call 1 started 20:29:37.

## Call 1 scored (ended 21:00:40 UTC, 1821 s; read by me at 21:01 from `run.log`)

`newton 0: |F| 3.50e-02 |dz| 1.91e+00 lam 1 dDelta +2.80e-06 Delta 2.078851299862462 piv 2.0e-05..1.8e+01 t 1821.4s`, then state 1: max |F| 2.88e-03, Delta 2.0788512998624618, end rel 2.37e-08, 41 s.
Cut 12.2, c = |F1| / |F0|^2 = 2.35 (c2g's call 1: 2.0). Delta minus Delta0 = +1.212e-06 (start: -1.592e-06): over the bar of 1e-6 after call 1, which is not the gate.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| max\|dz\| | 1.8 (0.7 to 5) | 1.91 | hit |
| lam | 1, P 0.6 | 1 | hit |
| max\|F\| after | 5e-3 (1e-3 to 2e-2) | 2.88e-3 | hit |
| cut | 7 (1.7 to 35) | 12.2 | hit |
| dDelta | +1e-6 (-3e-6 to +3e-6) | +2.80e-6 | hit, at the top of the range |
| time | 36 min (30 to 42) | 30.4 min | hit, at the bottom of the range |

## Forecast for call 2 (written 21:01 UTC, call 2 started 21:00:40, before it ends)

Basis: c2g's call 2 took lam 0.5, max|dz| 1.02, c 44 at |F0| 1.05e-2; here |F0| is 2.88e-3 and call 1 had the smaller c. The step goes with the residual it starts from: c2g's max|dz| fell 3.6x for a 6.9x cut,
so I take max|dz| about 1.91 x 2.88e-3 / 3.50e-2 x 2 = 0.3. That is outside the linear range (max|dz| 0.06 to 0.16 needs max|F| of about 2e-6).

| quantity | forecast | range |
|---|---|---|
| max\|dz\| | 0.3 | 0.1 to 1.0 |
| lam | 1, P 0.55 | 0.5 P 0.35, other 0.10 |
| max\|F\| after call 2 | 8e-4 | 1.2e-4 to 2.5e-3 |
| cut of call 2 | 3.6 | 1.15 to 24 |
| c of call 2 | 12 | 1.5 to 150 |
| dDelta | 0 | -3e-6 to +3e-6 |
| Delta - Delta0 after call 2 within 1e-6 | 0.5 | |
| time | 30.5 min (28 to 34), ends about 21:31 | |
| max\|F\| after call 2 below 1e-3 | 0.55 | |
| P(gate passes: max\|F\| below 1e-3 after 3 calls), was 0.30 | 0.50 | t5's 0.3 |
| P(converges to 1e-26 within 8 calls), was 0.08 | 0.12 | |
| gate time (call 3 ends) | about 22:02 | 21:58 to 22:10 |

## Call 2 scored (ended 21:30:21 UTC, 1757 s; read by me at 21:30 from `run.log`)

`newton 0: |F| 2.88e-03 |dz| 1.67e-01 lam 1 dDelta -1.03e-06 Delta 2.078850269076758 piv 2.0e-05..1.8e+01 t 1756.8s`, then state 2: max |F| 2.53e-04, Delta 2.0788502690767583, end rel 1.04e-09, 24 s.
Cut 11.4, c = |F1| / |F0|^2 = 30.5 (call 1: 2.35). Delta minus Delta0 = +1.815e-07, inside the bar of 1e-6. max|dz| / |F0| is 58 (call 1: 55).

| quantity | forecast | actual | verdict |
|---|---|---|---|
| max\|dz\| | 0.3 (0.1 to 1.0) | 0.167 | hit, low end |
| lam | 1, P 0.55 | 1 | hit |
| max\|F\| after call 2 | 8e-4 (1.2e-4 to 2.5e-3) | 2.53e-4 | hit, low end |
| cut | 3.6 (1.15 to 24) | 11.4 | hit |
| c | 12 (1.5 to 150) | 30.5 | hit |
| dDelta | 0 (-3e-6 to +3e-6) | -1.03e-06 | hit |
| Delta - Delta0 within 1e-6 (P 0.5) | | +1.8e-07, yes | hit |
| max\|F\| after call 2 below 1e-3 (P 0.55) | | yes | hit |
| time | 30.5 min (28 to 34), ends about 21:31 | 29.3 min, ends 21:30:21 | hit |

My basis for max|dz| (1.91 x |F| ratio x 2) was 1.8x too high: max|dz| / |F0| is 55 and 58 at the two calls, so max|dz| goes with |F0| and not faster.

## Forecast for call 3 (written 21:31 UTC, call 3 started 21:30:21, before it ends)

Basis: max|dz| / |F0| held at 55 and 58, so max|dz| = 57 x 2.53e-4 = 1.4e-2. c went 2.35, 30.5; in Newton's regime c settles, here it may keep rising as the weak direction enters, so I take 30 (5 to 150):
|F| after = c x (2.53e-4)^2 = 1.9e-6 (3e-7 to 1e-5). The gate (3 calls, max|F| 1e-3) is passed at call 3 unless |F| rises 4x; the run then goes on to call 4 and beyond (it_max 8) to 1e-26.

| quantity | forecast | range |
|---|---|---|
| max\|dz\| | 1.4e-2 | 7e-3 to 4e-2 |
| lam | 1, P 0.9 | |
| max\|F\| after call 3 | 1.9e-6 | 3e-7 to 1e-5 |
| cut | 130 | 25 to 800 |
| c of call 3 | 30 | 5 to 150 |
| dDelta | 0 | within 1e-6, P 0.9 |
| Delta - Delta0 after call 3 within 1e-6 | 0.85 | |
| time | 29.5 min (27 to 34), ends about 22:00 | 21:57 to 22:05 |
| P(gate passes: max\|F\| below 1e-3 and Delta within 1e-6 after call 3), was 0.50 | 0.93 | t5's 0.3 |
| calls in all to reach \|F\| below 1e-26 | 6 (5 to 8) | P(within it_max 8) 0.85 |
| end of the run, if so | about 23:30 (23:00 to 00:30) | |
| the replan nh31090625cgr starts after | P 0.8 | |

## Call 3 scored (ended 21:53:37 UTC, 1370 s; read by me at 21:53 from `run.log`): THE GATE PASSED

`newton 0: |F| 2.53e-04 |dz| 1.10e-02 lam 1 dDelta -2.18e-08 Delta 2.078850247272392 piv 2.0e-05..1.8e+01 t 1370.4s`, then state 3: max |F| 9.81e-08, Delta 2.0788502472723920, end rel 9.49e-13, 26 s.
Cut 2579, c = |F1| / |F0|^2 = 1.53. Delta minus Delta0 = +1.597e-07. Max |F| below 1e-3 and Delta within 1e-6 after 3 calls: the run goes on (call 4 of at most 8 started 21:53:37).

| quantity | forecast | actual | verdict |
|---|---|---|---|
| max\|dz\| | 1.4e-2 (7e-3 to 4e-2) | 1.10e-2 | hit |
| lam | 1, P 0.9 | 1 | hit |
| max\|F\| after call 3 | 1.9e-6 (3e-7 to 1e-5) | 9.81e-8 | miss, 3x below the range |
| cut | 130 (25 to 800) | 2579 | miss, above |
| c | 30 (5 to 150) | 1.53 | miss, below |
| dDelta | within 1e-6, P 0.9 | -2.18e-08 | hit |
| Delta - Delta0 within 1e-6 (P 0.85) | | +1.6e-07, yes | hit |
| P(gate passes) 0.93 | | passed | hit |
| time | 29.5 min (27 to 34), ends about 22:00 | 22.8 min, ends 21:53:37 | miss, 4 min under: calls 1 and 2 shared the cores with tangent_fd and tangent_h (10 threads); call 3 had the machine to itself |

c is 1.5 here against 30 at call 2: |F| fell 2579x on a step of max|dz| 1.1e-2 (max|dz| / |F0| 43.5, against 55 and 58): the step is in Newton's quadratic regime. c of the nh3109375c run at the same |F| (1.2e-4 to 7.2e-8): 4.7.
Gate result for t5: max |F| 9.81e-8 after 3 calls, Delta - Delta0 +1.6e-7.

## Forecast for call 4 (written 21:54 UTC, call 4 started 21:53:37, before it ends)

Basis: nh3109375c's calls from |F| 1.2e-4: 7.156e-8 (c 4.7), 2.434e-14 (c 4.75), 1.034e-26 (c 17.5); here call 3 left 9.81e-8 at c 1.5. max|dz| / |F0| fell 58 to 43.5, so I take 35.

| quantity | forecast | range |
|---|---|---|
| max\|dz\| | 3.4e-6 | 2e-6 to 6e-6 |
| lam | 1, P 0.97 | |
| max\|F\| after call 4 | 5e-14 | 8e-15 to 5e-13 |
| c of call 4 | 5 | 0.8 to 50 |
| dDelta | -1e-11 | within 1e-9, P 0.85 |
| Delta - Delta0 after call 4 | +1.597e-07 | unchanged to 1e-9, P 0.9 |
| time | 23 min (21 to 26), ends about 22:16:30 | 22:14 to 22:20 |
| max\|F\| below 1e-26 after call 5 (reason tol or floor) | P 0.5 | |
| converged by call 6 | P 0.9 | by it_max 8: 0.97 |
| end of the run | about 23:03 (22:40 to 23:30), then the chain check and the replan nh31090625cgr | |

## Call 4 scored (ended 22:17:01 UTC, 1378 s; read by me at 22:17 from `run.log`)

`newton 0: |F| 9.81e-08 |dz| 4.27e-06 lam 1 dDelta -1.47e-11 Delta 2.078850247257694 piv 2.0e-05..1.8e+01 t 1377.7s`, then state 4: max |F| 5.79e-14, Delta 2.0788502472576935, end rel 1.39e-19, 26 s.
Cut 1.69e6, c = 6.02. Delta minus Delta0 = +1.596e-07 (unchanged to 1e-10).

| quantity | forecast | actual | verdict |
|---|---|---|---|
| max\|dz\| | 3.4e-6 (2e-6 to 6e-6) | 4.27e-6 | hit |
| lam | 1, P 0.97 | 1 | hit |
| max\|F\| after call 4 | 5e-14 (8e-15 to 5e-13) | 5.79e-14 | hit |
| c | 5 (0.8 to 50) | 6.02 | hit |
| dDelta | -1e-11 (within 1e-9) | -1.47e-11 | hit |
| Delta - Delta0 | +1.597e-07 (unchanged to 1e-9) | +1.596e-07 | hit |
| time | 23 min (21 to 26), ends about 22:16:30 | 23.0 min, ends 22:17:01 | hit |

## Forecast for call 5 (written 22:17 UTC, call 5 started 22:17:01, before it ends)

Basis: max|dz| / |F0| 43.5 at call 3 and 43.5 at call 4 (4.27e-6 / 9.81e-8); dDelta / |F0| -8.6e-5 and -1.5e-4. c of nh3109375c at the same step: 17.5 (|F| 2.4e-14 -> 1.03e-26); here c 1.5, 6.0.
The tol is 1e-26, so call 5 ends at c x 3.35e-27: below tol only for c below 3.

| quantity | forecast | range |
|---|---|---|
| max\|dz\| | 2.5e-12 | 1.5e-12 to 5e-12 |
| lam | 1, P 0.97 | |
| max\|F\| after call 5 | 3e-26 | 6e-27 to 1.5e-25 |
| P(max\|F\| after call 5 below 1e-26, the run ends by tol) | 0.2 | |
| c of call 5 | 9 | 2 to 45 |
| dDelta | -9e-18 | -2e-17 to -3e-18 |
| Delta - Delta0 | +1.596e-07 | unchanged to 1e-16 |
| time | 23 min (21 to 26), ends about 22:40 | 22:38 to 22:43 |
| max\|F\| after call 6 below 1e-26 (reason tol, converged True) | 0.9 | floor 0.07, other 0.03 |
| end of the run (call 6) | about 23:03 | 23:00 to 23:07 |

## Call 5 scored (ended 22:40:09 UTC, 1363 s; read by me at 22:40 from `run.log`)

`newton 0: |F| 5.79e-14 |dz| 2.60e-12 lam 1 dDelta -7.78e-18 Delta 2.078850247257694 piv 2.0e-05..1.8e+01 t 1363.3s`, then state 5: max |F| 1.32e-26, Delta 2.0788502472576935 (+1.38e-16), end rel 6.01e-30, 25 s.
Cut 4.39e12, c = 3.94. Max |F| 1.32e-26 is above the tol 1e-26: the run goes on to call 6.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| max\|dz\| | 2.5e-12 (1.5e-12 to 5e-12) | 2.60e-12 | hit |
| lam | 1, P 0.97 | 1 | hit |
| max\|F\| after call 5 | 3e-26 (6e-27 to 1.5e-25) | 1.32e-26 | hit |
| P(below 1e-26, the run ends by tol) | 0.2 | no (1.32e-26) | hit (the 0.8 side) |
| c | 9 (2 to 45) | 3.94 | hit |
| dDelta | -9e-18 (-2e-17 to -3e-18) | -7.78e-18 | hit |
| Delta - Delta0 | +1.596e-07 (unchanged to 1e-16) | unchanged | hit |
| time | 23 min (21 to 26), ends about 22:40 | 22.7 min, ends 22:40:09 | hit |

## Forecast for call 6 (written 22:40 UTC, call 6 started 22:40:09, before it ends)

Basis: max|dz| / |F0| was 43.5, 43.5, 44.9 at calls 3, 4, 5. The residual's evaluation floor sits near 1e-28 to 1e-30 (cf's replanned state: 1.27e-28 at its own D; this call 5's end rel 6.01e-30), so call 6 reaches the floor, not c |F|^2.

| quantity | forecast | range |
|---|---|---|
| max\|dz\| | 6e-25 | 3e-25 to 1.5e-24 |
| lam | 1, P 0.95 | |
| max\|F\| after call 6 | 3e-28 | 1e-30 to 1e-26 |
| P(max\|F\| below 1e-26, reason tol, converged True) | 0.88 | floor rule 0.08, other 0.04 |
| dDelta | -2e-30 | -1e-29 to -1e-31 |
| time | 23 min (21 to 26), ends about 23:03 | 23:01 to 23:07 |
| the chain check says yes, nh31090625cgr starts | 0.95 (Delta - Delta0 +1.6e-7, bar 1e-6) | |
| then I launch D3.010875h (10 threads) | about 23:05 | |

## Call 6 scored, and the run (ended 23:03:26 UTC; read by me at 23:03 from `run.log`, the json and `probe_stop.txt`): CONVERGED

`newton 0: |F| 1.32e-26 |dz| 1.09e-23 lam 1 dDelta +6.79e-30 Delta 2.078850247257694 piv 2.0e-05..1.8e+01 t 1362.4s`, then state 6 (23:03:15): max |F| 6.27e-29, Delta 2.0788502472576935 (+1.38e-16), end rel 2.62e-31, 24 s.
Run: `nh31090625cg_D3.010906_M320: tol, converged True, Delta 2.0788502472576936552546305980671239880175464839407, |F| 6.27e-29, 6 steps, 9258 s`. Cut 211, c = 3.6e+23 (at the floor, not a quadratic step). Delta - Delta0 = +1.596324093450223337824839870e-7 (bar 1e-6). Chain check (`chk_rp.py`): yes True tol, the replan `nh31090625cgr` started 23:03:26 on 8 threads (at the state 2366 tilted steps to 2431 in 13 s, every segment replanned).

| quantity | forecast | actual | verdict |
|---|---|---|---|
| max\|dz\| | 6e-25 (3e-25 to 1.5e-24) | 1.09e-23 | miss, 7x above the range: max\|dz\| / \|F0\| is 826, not 45; the step is at the evaluation floor, not the Newton step of a state 1.3e-26 from the root |
| lam | 1, P 0.95 | 1 | hit |
| max\|F\| after call 6 | 3e-28 (1e-30 to 1e-26) | 6.27e-29 | hit |
| converged, reason tol | 0.88 | tol, True | hit |
| dDelta | -2e-30 (-1e-29 to -1e-31) | +6.79e-30 | miss (sign; the size is inside the range) |
| time | 23 min (21 to 26), ends about 23:03 | 22.7 min, ends 23:03:15 (run end 23:03:26) | hit |
| chain check yes, replan starts | 0.95 | yes, started 23:03:26 | hit |

Run-level (forecast written 21:31, at call 3): about 6 calls in all (6, hit), end about 23:30 (23:03, 27 min early: calls 3 to 6 took 1370, 1378, 1363, 1362 s, my 29.5 min was the contested time of calls 1 and 2), the replan starts P 0.8 (hit), Delta within 1e-6 (hit, +1.6e-7).
Walk: 3.50e-2 (the c run's _fail state), 2.88e-3, 2.53e-4, 9.81e-8, 5.79e-14, 1.32e-26, 6.27e-29: calls 1 to 5 followed c |F|^2 with c 2.35, 30.5, 1.5, 6.0, 3.9; the last call is at the floor of the residual (about 6e-29).
Answer to the README's question: at the half step (h 3.125e-5 from cf, 6.25e-5 from 3.011) the basin is wide enough: the walk converges from the c start's max|F| 3.5e-2 in 6 calls and 2.6 h at 8 threads.

## Replan nh31090625cgr scored (23:03:26 to 23:04:21 UTC, 55 s; read by me at 23:04 from `run_rp.out`): converged, no Newton call

Disclosure: I forecast only that the replan starts (P 0.95); I wrote no forecast of its result, so this is a record, not a score.
At the state: 2366 tilted steps to 2431 (13 s); every segment replanned, steps per segment 5219 to 5367. State 0 on the new plan: max |F| 6.27e-29 (the same as cg's end), Delta 2.0788502472576935 (+1.38e-16), 2431 tilted steps, margin 5.657e-4, end rel 2.12e-31, 27 s. `|F| 6.27e-29 < 1e-26: no Newton call`. Run: `nh31090625cgr_D3.010906_M320: tol, converged True, Delta 2.0788502472576936552546305980671239880175464839407, |F| 6.27e-29, 0 steps, 55 s`, rc 0. The replan changes the plan, not the point: Delta is cg's to every digit.
