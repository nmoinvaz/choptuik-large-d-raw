# Forecast, copy start at D 3.010875 from nh3109375cf, h 6.25e-5 (written 2026-12-13 17:19 UTC, before the start check and the run)

Basis: the same step from the nh3110f seed (`../D3.0109375c/`, rev 59e8fc15, series Delta0): |F| 3.886e-2, 1.755e-2, 2.592e-3, 1.23e-4,
7.2e-8, 2.43e-14, 1.03e-26, 6.2e-28, 1.27e-28 over calls 0 to 8; cuts 2.2, 6.8, 21, 1.7e3, 3e6, 2.4e12; c = |F_new|/|F_old|^2 = 11.6,
8.4, 18, 4.7, 4.8, 17. Call time 33 to 35 min at 8 threads on the 2013-step plan beside a 10-thread job (`../D3.010875c/`, calls 1 to 4).
t5's start check here: |F| 3.92e-02 (0.9% above 3.886e-2), 2366 tilted steps, margin 5.697e-04. If this point behaves as D 3.0109375 did,
call 1 cuts by 2.18 (the line search is not needed), which clears `--min_cut 2` by 9%. The h 1.25e-4 start at |F| 7.8e-2 did not: its
calls cut 2.5, 3.4, 54 and then the full step (3.05, gain 125x call 3's) broke the linear model.

| quantity | forecast | range |
|---|---|---|
| start check: state 0 \|F\|, tilted steps, margin | 3.92e-02, 2366, 5.697e-04 | match to 3 digits: 85% |
| call 1: line-search factor | 1.0 | 1.0: 85% |
| call 1: cut in \|F\| | 2.15 | 1.8 to 2.6; P(cut >= 2) 70% |
| call 1: full max\|dz\| | 9 | 6 to 14 (h 6.25e-5 call 1 of the nh3110f run: 8.9, see its log) |
| call 1: c | 11.5 | 8 to 15 |
| call 1: dDelta | -3e-5 | -6e-5 to -1e-5 |
| P(run goes on past call 1) | 70% | |
| if it goes on: ends by tol after call 6 or 7 | 80% | after 6: 35%, after 7: 45%; floor rule at 8: 10%; it_max with \|F\| above 1e-26: 10% |
| if it goes on: \|F\| at calls 2, 3, 4, 5 | 3e-3, 1.5e-4, 1e-7, 5e-14 | each within a factor 5, to the second call 10 |
| if converged: Delta - Delta0 | +3e-7 | within 1e-6: 85% (the nh3110f run ended +2.1e-7 from a series Delta0) |
| call time at 8 threads beside the 10-thread lane A job | 40 min | 33 to 55 (2366 steps against 2013) |
| run wall clock to its end | 4.6 h | 3.5 to 7 (if it goes on) |
| peak memory | 3 GB | 2 to 6 |

Verdict rule (t5, 17:17): the race scores which start converges. Lane B's start converges at h 6.25e-5 if it ends by tol or the floor with
Delta within 1e-6 of Delta0. A call 1 cut under 2 stops it by `--min_cut 2` at call 1 and says the copy start fails at this D too.

## Start check and launch (read 17:20 UTC)

Start check (`chk/chk.log`, `--it_max 0`, 2 threads, hp b9389911, 17:19:47 to 17:20:17, 30 s, 505 MB; rc 1 is the it_max exit): state 0 |F| 3.92e-02,
Delta 2.0783657248774485 (+1.46e-16 from Delta0), 2366 tilted steps, margin 5.697e-04. t5's numbers (3.92e-02, 2366, 5.697e-04): hit on all three.
`chain.sh` launched the pilot at 17:20:17 (8 threads, `run.log`). Call 1 ends about 18:01 (17:20:50 plus 40 min; range 17:55 to 18:15).

## Score after call 1 (read 17:56 UTC; call 1 ended 17:56:11, `run.log`, `nh310875c2_D3.010875_M320.{log,jsonl,json}`)

The run ended at call 1 by `--min_cut 2` (reason cut, converged False, rc 1): |F| 3.92e-02 -> 7.25e-02 at lam 1, a cut of 0.54 (the step made |F| larger). 2154 s wall.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| call 1: line-search factor | 1.0 (85%) | 1.0 (Armijo accepts on the 2-norm `rnorm`, which fell by the code; the reported \|F\| is the max norm `dd_norm`, which rose) | hit |
| call 1: cut in \|F\| | 2.15 (1.8 to 2.6; P(cut >= 2) 70%) | 0.54 | miss (the 30% case, and below the range) |
| call 1: full max\|dz\| | 9 (6 to 14) | 9.10 | hit |
| call 1: c = \|F1\|/\|F0\|^2 | 11.5 (8 to 15) | 47.2 | miss (4x the nh3110f run's 11.6 at the same step) |
| call 1: dDelta | -3e-5 (-6e-5 to -1e-5) | -2.38e-5 | hit |
| P(run goes on past call 1) | 70% | stopped | miss (the 30% case) |
| call time at 8 threads | 40 min (33 to 55) | 35.0 min (call 2098 s, run 2154 s) | hit |
| peak memory | 3 GB (2 to 6) | 2.0 GB max RSS (pilot 1914 MB) | hit, at the bottom of the range |
| if converged: Delta - Delta0 | n/a | n/a | not reached |

Result: the copy start from nh3109375cf at h 6.25e-5 does not converge at D 3.010875: its first full Newton step (max|dz| 9.10, smallest pivot 1.99e-05)
raises |F| by 1.85. Delta moved -2.38e-5 to 2.0783418950673731 (-2.38e-5 from Delta0). The state is kept (`nh310875c2_D3.010875_M320_fail.npz`, `_ckpt.npz`;
no converged state, no replan). The `_fail.npz` is not read.
