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
