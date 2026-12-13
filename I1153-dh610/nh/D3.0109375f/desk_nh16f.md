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

## Call 1 scored (08:21:33 to 09:19:17 UTC, 16 threads, venv-main b9064340, alone; read from the log at 09:20)
Call 1: |F| 1.88e-03 -> **1.65e-03** (cut 1.14), line-search factor **0.125**, max|dz| 0.615, dDelta +1.31e-07, Delta 2.0793339403767806. Step time `t` **3451.4 s** (wall 3482 s with the state forms). Plan: 4382 steps.
The record's split reads t_call 37.7 s = t_res 36.4 + t_lu 1.17 + t_solve 0.06 + t_jac 0.097 (t_jac is t_call less the other three), so on this kernel the call's timer does not cover the Jacobian: the Jacobian time is not in the row. J + LU is taken as `t` less the residual evaluations, 3451 - 36 = about 3415 s, an inference from the sum, not a reading. On venv-1153 the same fields summed to the step (D3.010875f call 1: t 2601.8 s, t_call 2571.7, t_jac 2562.5).

| quantity | forecast | read | verdict |
|---|---|---|---|
| start \|F\| | 1.4e-03 (0.8e-03 to 2.5e-03) | 1.88e-03 | inside |
| max\|dz\| | 0.45 (0.3 to 0.8) | 0.615 | inside |
| call 1 factor 1 | P 0.6 | 0.125 | miss |
| \|F\| after call 1 | 2e-04 (3e-05 to 1.5e-03) | 1.65e-03 | miss, just above the range |
| J + LU, 16 threads, alone | 1500 s (1000 to 2100), P(below 1969) 0.8 | about 3415 s | miss, 2.3x the forecast |

Per plan step (seconds): seed 1 call 3, 10 threads, venv-1153, nice-10 build beside it: 1969 / 4584 = 0.43. 11 Dec D3.010875, 10 threads, venv-1153: 1246 / 2623 = 0.48. D3.010875f call 1, 16 threads, venv-1153, main build beside it: 2602 / 4432 = 0.59. This call, 16 threads, venv-main, alone: 3451 / 4382 = 0.79. Two things changed between the last two rows (kernel and the load beside it), so the thread count and the kernel are not separated by call 1: call 2 (10 threads, venv-main, unit i1153nh16t10 from 09:19:25) separates them.

The call-1 step against D on this walk (full step, factor 1 unless stated; from the `*_M320.jsonl` rows):

| D | start \|F\| | call 1 factor | \|F\| after call 1 | cut |
|---|---|---|---|---|
| 3.0145 | 4.1e-03 | 1 | 9.3e-06 | 446 |
| 3.0135 | 6.3e-03 | 1 | 1.7e-05 | 369 |
| 3.0125 | 7.4e-03 | 1 | 3.0e-05 | 244 |
| 3.0115 | 9.7e-03 | 1 | 7.0e-05 | 139 |
| 3.01125 | 4.1e-03 | 1 | 1.1e-03 | 3.8 |
| 3.0110 | 6.8e-03 | 1 | 2.1e-02 | 0.33 |
| 3.0109375 | 1.9e-03 | 0.125 | 1.65e-03 | 1.14 |
| 3.010875 | 4.1e-03 | 0.125 | 3.7e-03 | 1.11 |
| 3.01075 | 9.8e-03 | 0.25 | 1.8e-02 | 0.54 |

The cut of the full step falls from 139 at 3.0115 to 3.8 at 3.01125 and to a rise at 3.0110, while the smallest pivot sits at 2.0e-05 to 2.9e-05 at every point, so the Newton step's linear model fails faster in D than the start |F| falls with h (halving h from 1.25e-4 gave a start 0.45 of the last, the cubic 0.375). At 3.0110 call 1 took a full step that raised |F| to 2.1e-02 and the walk still converged (|F| 6.8e-03, 2.1e-02, 2.1e-03, 4.8e-05, ...); why that record shows factor 1 with a rise is not examined here. The factor 0.125 here moved |F| by 0.875 to four digits (1.6454e-03 against 0.875 x 1.8804e-03 = 1.6453e-03), so the nonlinearity sits in the full step and the two halvings after it, not in the step at 1/8.

## Call 2 scored, call 3 forecast (read from the log at 10:09 UTC 13 Dec)
Handover: unit i1153nh16 stopped at 09:19:22 (call 1 ended 09:19:17, its ckpt saved before the call 2 line), `pilot_point_main.sh ... 10` started 09:19:25 as unit i1153nh16t10, "resuming from the checkpoint after 1 steps", call 2 from 09:19:28.
Call 2 (10 threads, venv-main, alone, 09:19:28 to 10:08:57): max|F| 1.65e-03 -> **1.68e-03** (cut 0.98), factor 0.125, max|dz| **0.227** (call 1 0.615), dDelta -4.81e-07, Delta 2.0793334589328549. Step time `t` **2955.9 s** (wall 2972 s). The line search takes the 2-norm, so max|F| can rise at an accepted factor.

Kernel against threads, seconds per plan step (call 2 here is the first row with 10 threads on venv-main):

| run | threads | kernel | t (s) | plan steps | s/step |
|---|---|---|---|---|---|
| nh3110f call 3 | 10 | venv-1153, nice-10 build beside | 1969 | 4584 | 0.43 |
| D3.010875 (11 Dec) call 1 | 10 | venv-1153 | 1246 | 2623 | 0.48 |
| D3.010875f call 1 | 16 | venv-1153, main build beside | 2602 | 4432 | 0.59 |
| D3.0109375f call 1 | 16 | venv-main, alone | 3451 | 4382 | 0.79 |
| D3.0109375f call 2 | 10 | venv-main, alone | 2956 | 4382 | 0.67 |

Against the rule (J + LU not below 1969 s at 10 threads means the kernel goes back to venv-1153): 2956 s against 1969 x 4382/4584 = 1882 s, 1.57x slower. The thread count alone costs 1.17x (0.79 against 0.67 on venv-main), and the kernel 1.35x to 1.55x (venv-main against venv-1153 at 16 and at 10 threads). Not measured: which part of the call is slower on venv-main, since its record's t_jac does not cover the Jacobian (t_call 36.9 s of t 2956 s).

Forecasts. Call 3 (running on venv-main at 10 threads from 10:08:57): `t` 2950 s (2800 to 3100), ends 10:58 (10:55 to 11:02); max|F| after 1.7e-03 (1.0e-03 to 2.5e-03); factor 0.125 or lower P 0.7; max|dz| 0.1 (0.03 to 0.25); the gate stops the run (|F| above 1e-03 after 3 calls) P 0.9.
Next start if the gate stops it: h = 3.125e-5 (D 3.01096875), cubic ratio 0.425 of this start, so |F| 8.0e-04, times the 1.21 by which this build ran above the cubic: about 1.0e-03 (5e-04 to 1.6e-03).

## Call 3 scored: the gate stops the run (read from the log at 10:58 UTC 13 Dec)
Call 3 (10 threads, venv-main, alone, 10:08:57 to 10:58:20): max|F| 1.68e-03 -> **2.02e-03** (cut 0.83), factor **0.25**, max|dz| **0.362**, dDelta -7.22e-07, Delta 2.0793327372522064. Step time `t` **2950.1 s**, wall 5935 s for the three calls. The gate stopped the run: "|F| 1.7e-03 -> 2.0e-03 at call 3: the jump's stop rule (gate; min cut 0, |F| below 0.001 after 3 calls)", converged False.

| quantity | forecast | read |
|---|---|---|
| step time t | 2950 s (2800 to 3100) | 2950.1 s, inside |
| ends | 10:58 (10:55 to 11:02) | 10:58:20, inside |
| max\|F\| after | 1.7e-03 (1.0e-03 to 2.5e-03) | 2.02e-03, inside |
| factor 0.125 or lower, P 0.7 | | 0.25, missed |
| max\|dz\| | 0.1 (0.03 to 0.25) | 0.362, missed |
| the gate stops the run, P 0.9 | | stopped, hit |

Three calls: max|F| 1.88e-03, 1.65e-03, 1.68e-03, 2.02e-03 (states 0 to 3), factors 0.125, 0.125, 0.25, max|dz| 0.615, 0.227, 0.362. No call cut max|F| by 3x, so the halving rule applies, but t5's hc of 10:10 holds the next point until mm5's weak-direction scan reports.
