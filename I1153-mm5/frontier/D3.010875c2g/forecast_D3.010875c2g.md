# Forecast, `../D3.010875c2/`'s state continued without the max-norm cut (written 2026-12-13 18:44 UTC, before the run; `step 1` of the tangent order runs beside it)

Basis. The state is the one after the copy start's call 1 (max |F| 7.25e-02, max|dz| of that call 9.10, smallest pivot 1.99e-05). Two earlier runs of this walk went on past call 1:
`../D3.0109375c/` (nh3110f to 3.0109375, h 6.25e-5) cut 2.2 at call 1 and converged at call 8; `../D3.010875c/` (nh3110f copy to 3.010875 at h 1.25e-4) cut 2.5, 3.4, 54 over calls 1 to 3 (max |F|
7.81e-2 -> 3.07e-2 -> 8.91e-3 -> 1.65e-4, read from its `run.log`) and its call 4 took a full step 3.05 with lam 1/16 and cut 1.06 (|F| 1.56e-4, Delta 8.5e-7 from Delta0). A step of about 3 at
|F| 1.6e-4 is the pivot 2e-5 at work: the weak direction carries |F|/pivot, and the linear range of the weak direction (0.06 to 0.16) is reached only below max |F| of about 2e-6. If the max norm misleads, this run's 2-norm falls and |F| follows within a call or two.

| quantity | forecast | range |
|---|---|---|
| state 0: max \|F\| | 7.25e-02 | 7.2e-2 to 7.3e-2 (95%); the steps 2366, margin 5.657e-4 (state 1 of `../D3.010875c2/`) |
| call 1 here: full max\|dz\| | 5 | 1.5 to 12 |
| call 1 here: lam | 1 | 1: 55%; 1/2 to 1/4: 25%; 1/8 or less or a line-search failure: 20% |
| call 1 here: cut in max \|F\| | 2.5 | 0.8 to 8; P(cut >= 2) 55% |
| call 1 here: dDelta | -3e-5 | -2e-4 to +1e-5 |
| call 2 and call 3 here: cuts | 3.5 and 20 | max \|F\| after 3 calls 5e-4 (range 2e-5 to 2e-2); the h 1.25e-4 run read 1.65e-4 after its 3 calls from 7.8e-2 |
| P(max \|F\| below 1e-3 after 3 calls: the gate passes) | 0.45 | t5: 0.35 |
| P(a line-search failure or lam <= 1/16 at some call) | 0.4 | |
| P(converges to tol 1e-26 within 8 calls) | 0.15 | t5: 0.3; the earlier h 1.25e-4 run met its wall at 1.6e-4 |
| if it converges: Delta - Delta0 | +1e-6 | within 1e-6: 45% |
| time per call at 8 threads beside the 10-thread job | 37 min | 30 to 45 (lane B's call 2278 s at 8 threads) |
| time to the gate (3 calls) | 112 min | 90 to 140 |
| peak memory | 2 GB | 1.5 to 4 |

Verdict (t5): if the gate passes and the run converges, the copy start's stop at call 1 was the max-norm cut, and the walk goes on with `--min_cut 0`. If it fails the gate, the Jacobian-mismatch cause stays.

## Start scored (18:44:37 UTC, `run.log`, read by me)

state 0: |F| 7.25e-02 (hit), 2366 tilted steps (hit), margin 5.587e-04 (the forecast row said 5.657e-4, which is state 1 of `../D3.01090625c/`, not of `../D3.010875c2/`: my slip, a miss on that figure),
Delta 2.0783418950673731 (-2.38e-5 from Delta0, the call-1 move of `../D3.010875c2/`), end rel 1.30e-05. Start state: `../D3.010875c2/nh310875c2_D3.010875_M320_fail.npz`
(sha256 f94f0b97af0a597d...). Newton call 1 started 18:44:37, 8 threads, hp rev 2a6d787f (this run's code is 2a6d787f's).

## Call 1 scored (ended 19:16:18 UTC, `run.log` and the jsonl, read by me at 19:17), and the call 2 forecast written 19:18 UTC before call 2 ends

Call 1: max |F| 7.25e-02 to 1.05e-02 (cut 6.92), lam 1, max|dz| 3.58, dDelta +2.36e-05, Delta 2.0783654953041335 (-2.30e-07 from Delta0), 1944 s (state build 24 s), RSS 1.86 GB.
Newton's constant c = |F1|/|F0|^2 = 1.99 (the earlier runs of this walk read 47 and 91.6 at their call 1), so c|F1| = 0.021: the quadratic regime.
The line search accepted lam 1 on the 2-norm and the max norm fell too.

| quantity | forecast | actual | score |
|---|---|---|---|
| call 1 max\|dz\| | 5 (1.5 to 12) | 3.58 | hit |
| call 1 lam | 1 (55%) | 1 | hit |
| call 1 cut | 2.5 (0.8 to 8); P(>= 2) 55% | 6.92 | in range, point off by 2.8; the P(>= 2) call hit |
| call 1 dDelta | -3e-05 (-2e-4 to +1e-5) | +2.36e-05 | miss (sign; the range ends at +1e-5) |
| time of call 1 | 37 min (30 to 45) | 32.4 min | hit |
| peak memory | 2 GB | 1.86 GB RSS | hit |

Call 2 (started 19:16:18, 8 threads beside the 10-thread f64g run; the time per call as call 1, 32 min, about 19:50), from the quadratic regime:

| quantity | forecast | range |
|---|---|---|
| call 2 max \|F\| after | 2.2e-04 (c|F|^2 with c 2) | 4e-5 to 2e-3 |
| cut | 48 | 5 to 260 |
| lam | 1 | 1: 70% |
| max\|dz\| | 0.5 | 0.05 to 3 |
| dDelta | +2e-07 | -1e-6 to +1e-6; Delta - Delta0 stays within 1e-6: 75% |
| P(gate passes: max\|F\| < 1e-3 after call 3) | 0.9 | |
| P(converges within 8 calls) | 0.55 | the weak direction at 2e-5 held the h 1.25e-4 run at 1.6e-4 |
| time of call 2 | 32 min | 28 to 40 |

## Call 2 scored (ended 19:52:10 UTC, `run.log`, read by me at 19:52), and the call 3 forecast written 19:52 UTC before call 3 ends

Call 2: max |F| 1.05e-02 to 4.84e-03 (cut 2.17), lam 0.5 (the full step max|dz| 1.02 failed Armijo on the 2-norm once), dDelta +2.49e-06, Delta 2.0783679831763524 (+2.26e-06 from Delta0), 2152 s (36 min, state build 25 s).
Linear prediction (1 - lam) F0 = 5.24e-3; actual 4.84e-3 (0.92 of it). Newton's constant at lam 0.5: |F2|/|F1|^2 = 44 (call 1: 2.0): the quadratic regime of call 1 did not carry on.

| quantity | forecast | actual | score |
|---|---|---|---|
| call 2 max\|F\| after | 2.2e-04 (4e-5 to 2e-3) | 4.84e-03 | miss |
| cut | 48 (5 to 260) | 2.17 | miss |
| lam | 1 (70%) | 0.5 | miss |
| max\|dz\| | 0.5 (0.05 to 3) | 1.02 | hit |
| dDelta | +2e-07 (-1e-6 to +1e-6) | +2.49e-06 | miss |
| Delta - Delta0 within 1e-6 (75%) | | +2.26e-06 | miss (not converged; the bar is at the end) |
| time of call 2 | 32 min (28 to 40) | 36 min | hit |

Call 3 (started 19:52:10, 8 threads alone on the machine now; 36 min, due about 20:28; the gate falls there):

| quantity | forecast | range |
|---|---|---|
| call 3 max \|F\| after | 1.5e-03 | 2e-4 to 4.5e-3 |
| cut | 3.2 | 1.1 to 24 |
| lam | 0.5 | 1: 25%; 1/2: 30%; 1/4 or less: 45% |
| max\|dz\| (full) | 1.0 | 0.2 to 4 |
| dDelta | +1e-06 | -2e-6 to +4e-6 |
| P(gate passes: max\|F\| < 1e-3 after call 3) | 0.35 | |
| P(converges to 1e-26 within 8 calls) | 0.08 | |
| time of call 3 | 34 min | 28 to 40 |

## Call 3 and the run scored (ended 20:27:22 UTC, `run.log`, the json and the jsonl, read by me at 20:27; scored 20:27 UTC)

Call 3: max |F| 4.84e-03 to 4.14e-03 (cut 1.17), lam 1, max|dz| 0.528, dDelta -2.00e-06, Delta 2.0783659852904546 (Delta0 + 2.60e-07), 2078 s (35 min; state build 33 s), RSS 2.74 GB.
Stop: the gate (max |F| 4.14e-3 is not below 1e-3 after 3 calls), `converged False`, 3 steps, 6208 s, exit rc 1. The chain check printed "no False gate F 4.14e-3 d 2.60e-07": no replan started (as ordered).
Newton's constant |F3|/|F2|^2 = 177 (call 2: 44; call 1: 2.0). The full step of 0.53 left 86% of the max |F|: the remainder of the step is as large as the residual it removes.
The state after call 3 is `nh310875c2g_D3.010875_M320_fail.npz` (max |F| 4.14e-3, Delta Delta0 + 2.6e-7, margin 5.585e-4, end rel 4.5e-9). Call history (max |F|): 7.25e-2, 1.05e-2, 4.84e-3, 4.14e-3; lam 1, 1/2, 1; max|dz| 3.58, 1.02, 0.53; Delta - Delta0: -2.30e-7, +2.26e-6, +2.60e-7 at the ends of the calls.

| quantity | forecast | actual | score |
|---|---|---|---|
| call 3 max\|F\| after | 1.5e-03 (2e-4 to 4.5e-3) | 4.14e-03 | in range, at the high end; point off by 2.8 |
| cut | 3.2 (1.1 to 24) | 1.17 | in range, at the low end |
| lam | 0.5 (1: 25%) | 1 | miss on the point |
| max\|dz\| | 1.0 (0.2 to 4) | 0.53 | hit |
| dDelta | +1e-06 (-2e-6 to +4e-6) | -2.00e-06 | at the edge, wrong sign |
| P(gate passes) | 0.35 (first forecast 0.45) | no | miss |
| P(converges) | 0.08 (first forecast 0.15) | no | |
| time of call 3 | 34 min (28 to 40) | 35 min | hit |
| run, 3 calls | 112 min (90 to 140) | 103 min | hit |

Reading: the copy start's call 1 at lam 1 (a step of 9.1) raised max |F| to 7.25e-2; the three calls here took it to 4.1e-3, with cuts 6.9, 2.2, 1.2. The earlier run from nh3110f to 3.010875 (`../D3.010875c/`, h 1.25e-4) read 1.65e-4 after its 3 calls, so this route is worse than that one
at the gate, though both meet the same wall (a full step of 0.5 to 3 with a cut near 1) in the end.
