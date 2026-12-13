# Forecast, --junk 8 on the held start at D 3.010875 (written 2026-12-13 18:02 UTC, before the run)

Basis: the same start without junk (`../D3.010875p/`): call 1 full max|dz| 2.49, smallest pivot 2.02e-05, lam 1/16, |F| 1.344e-03 -> 1.260e-03 (cut 1.07).
t5 (18:00): P(converges) 0.2; F590 put 9% and 5% of |dz|^2 in the weak six at dh610's failed starts. If the weak directions without Delta content carry
a fraction p of |dz|^2, the removal leaves |dz| = 2.49 sqrt(1 - p): p = 0.09 gives 2.38, a step still 40x past the linear range of about 0.06 to 0.16
(the accepted 1/16 step is 0.155). The overshoot is then in the Delta-carrying or the strong directions, and the cut stays near 1.

| quantity | forecast | range |
|---|---|---|
| state 0 \|F\|, tilted steps, margin | 1.34e-03, 2172, 5.915e-04 | the same as `../D3.010875p/` (the same start): 95% |
| directions removed of the 8 | 7 | 5 to 8 |
| smallest removed sigma | 3e-7 | 1e-8 to 3e-6 |
| call 1: dz_full | 2.49 | 2.4 to 2.6 (the same step as without junk) |
| call 1: dz after the removal | 2.3 | 1.2 to 2.49; P(dz < 0.5 dz_full) 12% |
| call 1: lam | 1/16 | 1/16 or less 60%; 1/8 to 1/4: 25%; 1/2 or 1: 15% |
| call 1: cut in \|F\| | 1.1 | 1.0 to 1.5 (cut >= 2: 15%) |
| P(run goes past call 1) | 15% | |
| P(converges) | 12% | (t5: 20%) |
| if it converges: Delta - Delta0 | +3e-7 | within 1e-6: 80% |
| call time at 10 threads | 40 min | 28 to 70 (the junk basis adds its own solves) |
| peak memory | 2 GB | 1.5 to 4 |

Verdict (t5): if the junk run does not converge, the overshoot is not in the weak directions without Delta content, and the walk's next method is
Levenberg-Marquardt (t5 is wiring `driver.lm_solve` into the pilot). If it converges, stop and report.

## Start scored (18:02:51 UTC, `run.log`, read by me)

state 0: |F| 1.34e-03, 2172 tilted steps, margin 5.915e-04, Delta +1.46e-16 from Delta0: the same line as `../D3.010875p/run.log` (hit). Newton call 1 started 18:02:51.

## Call 1 scored (18:33:57 UTC, `run.log` and the json, read by me; the run ended by `--min_cut 2` after 1 call, 1891 s)

`junk_call` removed no direction: of the 8 weakest right singular directions, none has a Delta component below `--junk_delta_max` 1e-9, so the removed set is empty
(`junk` 0, `junk_sigma` []). The 8 kept directions have sigma 1.7e-6, 1.5e-6, 1.5e-6, 1.3e-6, 1.3e-6, 1.0e-6, 1.0e-6, 7.2e-7. The step is the whole step: dz_full = dz = 2.488.
The run is the same call as `../D3.010875p/` (lam 1/16, |F| 1.344e-03 -> 1.260e-03, dDelta +6.73e-07, smallest pivot 2.0195e-05). The test of the 18:00 order
(do the weak directions without Delta content carry the overshoot) has no weak direction without Delta content to remove at this state and this threshold, so it
does not answer the question. No threshold was changed (a change is for t5 to order).

| quantity | forecast | actual | score |
|---|---|---|---|
| state 0 \|F\|, steps, margin | 1.34e-03, 2172, 5.915e-04 | the same | hit |
| directions removed of the 8 | 7 (5 to 8) | 0 | miss |
| smallest removed sigma | 3e-7 (1e-8 to 3e-6) | none removed; smallest kept 7.2e-7 | miss |
| dz_full | 2.49 (2.4 to 2.6) | 2.488 | hit |
| dz after the removal | 2.3 (1.2 to 2.49) | 2.488 (= dz_full) | in range, point off by 8% |
| lam | 1/16 or less 60% | 1/16 | hit |
| cut | 1.1 (1.0 to 1.5) | 1.07 | hit |
| P(run goes past call 1) | 15% | stopped at call 1 by `--min_cut 2` | hit |  
| P(converges) | 12% | did not | hit |  
| call time at 10 threads | 40 min (28 to 70) | 31.5 min (1891 s; jacobian 1727 s) | hit |
| peak memory | 2 GB (1.5 to 4) | 1.78 GB (RSS 1861 MB max, footprint 1.59 GB) | hit |

Stamp: the json says `rev 2a6d787f`, since the worktree moved to 2a6d787f at 18:29 and `git_rev()` is read when the json is written. This run's code is b9389911's, loaded at
18:02:27 (the log header says b9389911); the two revisions differ only by the new file hp/i1153/tangent_start.py in hp's code.
