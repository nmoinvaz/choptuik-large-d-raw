# Forecast, D 3.0109375 (h = 6.25e-5), written 08:20 UTC 13 Dec before the build starts

Start history on this walk (start |F| of the pilot, then what happened; from the `*_M320.jsonl` files of `../D3.0*`):

| D | start \|F\| | call 1 max\|dz\| | call 1 lam | result |
|---|---|---|---|---|
| 3.015 | 5.0e-03 | 0.44 | 1 | converged, 4 calls |
| 3.0145 | 4.1e-03 | 0.51 | 1 | converged, 4 calls |
| 3.014 | 5.1e-03 | 0.73 | 1 | converged, 4 calls |
| 3.0135 | 6.3e-03 | 1.0 | 1 | converged, 4 calls |
| 3.013 | 7.2e-03 | 1.4 | 1 | converged, 4 calls |
| 3.0125 | 7.4e-03 | 1.9 | 1 | converged, 4 calls |
| 3.012 | 7.6e-03 | 2.7 | 1 | converged, 4 calls |
| 3.0115 | 9.7e-03 | 3.7 | 1 | converged, 5 calls |
| 3.01125 | 4.1e-03 | 1.8 | 1 | converged, 5 calls |
| 3.0110 | 6.8e-03 | 1.3 | 1 | converged, 7 calls; \|F\| rose to 2.1e-02 at call 1 and was 2.1e-03 after call 2 |
| 3.01075 | 9.8e-03 | 2.2 | 0.25 | gate stop at call 3, \|F\| 5.3e-03 (11 Dec, step 2.5e-4, the same recipe from the single-replan seeds 3.0110r, 3.01125r, 3.0115r) |
| 3.010875 | 4.1e-03 | 1.2 | 0.125 | gate stop; fresh seeds and old seeds agree: 3.74e-03 after call 1 |

The start |F| alone does not separate the cases: 4.1e-03 converged at 3.01125 and 3.0145 and failed at 3.010875. What separates them is the distance in D to the point where call 1's full step still lowers |F|. Every converged point had factor 1 at call 1, every failed one had 0.25 or less. The largest max|dz| with factor 1 is 3.7 (at 3.0115), and it falls with D: 1.3 at 3.0110 (with a rise of |F|), against 1.2 failing at 3.010875. So the radius at 3.010875 is below 1.2 and at 3.0110 about 1.3 or more.

Start estimate. The error of the quadratic through Z1, Z2, Z3 goes with (x - Z1)(x - Z2)(x - Z3): 2.93e-11 at h = 1.25e-4 and 1.10e-11 at h = 6.25e-5, a ratio 0.375. So the start |F| 4.14e-03 of D 3.010875 scales to 1.55e-03. The one cross-check on the walk, D 3.01075 (ratio 3.2 to 3.010875, predicted 1.3e-02), read 9.8e-03, 0.74 of the cubic scaling (11 Dec build, same recipe, the single-replan seeds). max|dz| scales with the same error if the step is linear in it: 1.18 x 0.375 = 0.44, inside every dz that took a full step. It is a guess that the radius at 3.0109375 lies between those at 3.010875 (below 1.2) and 3.0110 (1.3), so 0.44 has a factor of about 2.7 to spare, and the guess is why the answer is not sure.

## Forecasts
| quantity | forecast (range) | P |
|---|---|---|
| build, 3 controls and the start | 2 min (1.5 to 4 min); sign and zero exit 1, plain start far above the held one; HOLD, B1, B2 pass | 0.95 |
| start \|F\| | 1.4e-03 (0.8e-03 to 2.5e-03) | below 3e-03: 0.85 |
| call 1 max\|dz\| | 0.45 (0.3 to 0.8) | below 1.0: 0.8 |
| call 1 factor | 1 | 0.6 |
| call 1 \|F\| after | 2e-04 (3e-05 to 1.5e-03), a cut of 7 | cut over 3: 0.6 |
| call 1 J + LU at 16 threads, alone | 1500 s (1000 to 2100) | below 1969 s: 0.8 |
| converged (\|F\| below 1e-20) within 8 calls, gate passed | 5 calls (4 to 7; the walk's converged points took 4 or 5, 3.0110 took 7) | 0.55 |
| gate stop at call 3 | | 0.3 |
| full replan then re-converges in 2 calls, plan changes by under 2x | | 0.7 |

Clock: build 08:22 to 08:25, pilot call 1 ends about 08:50, call 5 ends about 10:50 (9:55 to 12:00; 5 calls of 1500 s from 08:25), replan and re-converge about 2 h more.
The thread timing: call 1 alone is the first clean 16-thread number on this machine (call 1 of D3.010875f ran beside the main build and the acceptance: 2572 s, not clean).

## Build scored (08:21 UTC)
Build 08:19:14 to 08:21:02 (108 s, forecast 2 min): sign and zero controls exit 1, plain parabola start |F| 2.855e+02 against 1.880e-03 held, HOLD, B1 (margin 5.8962e-04) and B2 (difference 3.43e-10) pass, rev b9064340 (main kernel). Start |F| **1.880e-03** (1811 tilted steps), forecast 1.4e-03 (0.8e-03 to 2.5e-03): inside, 1.34x high; the cubic scaling of 4.14e-03 gave 1.55e-03, so it is 1.21x above that. Pilot unit i1153nh16 from 08:21:14, 16 threads, alone (venv-main).
