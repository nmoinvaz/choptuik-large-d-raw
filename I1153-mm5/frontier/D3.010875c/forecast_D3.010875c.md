# Forecast, copy-start pilot at D 3.010875 (h 1.25e-4) (written 2026-12-13 14:35 UTC, before the start check and the run)

Basis: the h 6.25e-5 copy start (`../D3.0109375c/`): calls 1 and 2 took the full step (lam 1) and cut |F| by 2.215 and 6.77, so
r = |F_new| / |F_old| = 0.4515 at |F_old| 3.886e-2 and 0.1477 at 1.755e-2, c = r / |F_old| = 11.62 and 8.42. Over those two calls
r grows as |F_old|^1.40 (c as |F_old|^0.40). Twice the step doubles the start |F| (t5's start check: 7.81e-2, twice 3.89e-2), and the
same law gives r = 0.4515 x 2.01^1.40 = 1.2 at the start: the full step does not cut |F|, the line search shortens it, and the cut is
about 1.2, below --min_cut 2. If c is the lower 8.4 instead, r = 0.66 and the cut is 1.5, still below 2.
Newton's c |F_old| < 1 is the condition for a full step to cut at all.

| quantity | forecast | range |
|---|---|---|
| start check: state 0 \|F\|, tilted steps, margin | 7.81e-02, 2013, 5.808e-04 | match to 3 digits: 85% |
| call 1: full max\|dz\| | 18 (about 2 x 8.915 of the h 6.25e-5 call 1) | 10 to 35 |
| call 1: line-search factor | 0.4 | 0.1 to 1.0 (factor 1: 25%) |
| call 1: cut in \|F\| | 1.25 | 1.0 to 3 |
| P(cut >= 2 at call 1), the run goes on | 25% | |
| P(run stops by --min_cut after call 1) | 70% | (5%: a hard stop or a non-finite residual) |
| call 1: c = \|F1\| / \|F0\|^2 | 14 | 8 to 25 |
| call 1: dDelta | -6e-5 (twice call 1 of the h 6.25e-5 run) | -2e-4 to -1e-5 |
| call 1 time at 8 threads (beside the 10-thread lane A job) | 1900 s | 1500 to 2600 |
| peak memory | 3 GB | 2 to 6 |
| if it goes on: calls to converge | 7 | 5 to 8; not within it_max 8: 35% |
| if converged: Delta within 1e-6 of Delta0 | 85% | |

What the two outcomes mean: a call 1 cut under 2 at lam 1 or a shortened step says a full step holds only below
about |F_old| 0.05 at this start, and the walk's step is limited near h 6e-5. A cut of 2 or more at lam 1 says it holds at twice the
step, as t5 asked. What would change my mind about the c law: a call 1 cut above 2.

## Start check and launch (read 14:53 UTC)

Start check (`chk/chk.log`, `--it_max 0`, 2 threads, hp 59e8fc15, ran 14:52:40 to 14:53:22, 42 s, 508 MB): state 0 |F| 7.81e-02 Delta 2.0783652205595287 (-5.32e-17); 2013 tilted steps, margin 5.808e-04.
This matches t5's numbers (7.81e-02, 2013, 5.808e-04): hit. The first launch at 14:53:30 ended at once (rc 1) on a relative state path (`states/...`, which `pj.sh` resolves from the
worktree), before any state was read; the run began at 14:53:41 with the absolute path and `run.log` holds that run only. Call 1 ends about
15:20 (14:53:41 plus 34 s of start and 1500 to 1900 s; range 15:18 to 15:32). Lane A's 10-thread pilot runs beside it (18 threads in all on 18 cores).

## Score after call 1 (read 15:28 UTC; call 1 ended 15:27:35, `run.log`, `nh310875c_D3.010875_M320.{log,jsonl}`)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| call 1: full max\|dz\| | 18 (10 to 35) | 18.68 | hit |
| call 1: line-search factor | 0.4 (0.1 to 1.0; factor 1: 25%) | 1.0, the full step | the 25% case |
| call 1: cut in \|F\| | 1.25 (1.0 to 3) | 2.545 (7.809e-02 to 3.069e-02) | in range, above the point |
| P(cut >= 2), the run goes on | 25% | yes (2.54) | the 25% case |
| P(run stops by --min_cut after call 1) | 70% | no | miss |
| call 1: c = \|F1\| / \|F0\|^2 | 14 (8 to 25) | 5.03 | below range |
| call 1: dDelta | -6e-5 (-2e-4 to -1e-5) | -1.435e-04 | in range, 2.4x the point |
| call 1 time at 8 threads | 1900 s (1500 to 2600) | 2007 s (start 14:54:08, end 15:27:35) | hit |
| peak memory | 3 GB (2 to 6) | sampled rss 1.81 GB after call 1; `time -l` at the end | pending |

The answer to t5's question so far: a full step holds at twice the step (lam 1.0, a cut of 2.54, not a collapse). The cut is larger than at
h 6.25e-5 (2.21, start \|F\| 3.89e-02), and c = 5.03 is lower than that run's 11.62: c is not rising with the start's \|F\| the way my
forecast's c |F|^0.40 law had it (that law came from two calls of one run, and calls 3 and 4 of the sibling gave c 18.3 and 4.7, so c
is not a smooth function of \|F\|). Delta - Delta0 = -1.435e-04 after call 1, to be brought inside 1e-6 by the next calls
(the sibling went -3.0e-05 to -4.1e-07 in call 2).

## Forecast for call 2 (written 15:28 UTC, call 2 started 15:27:35, before it ends)

By the sibling's calls 1 to 2 (\|dz2\| / \|dz1\| 0.23 at c \|F1\| 0.20; dDelta2 = -0.99 dDelta1): here c \|F1\| = 5.03 x 3.07e-2 = 0.154.

| quantity | forecast | range |
|---|---|---|
| \|F\| after call 2 | 4.7e-3 (c = 5.0) | 2.4e-3 to 1.1e-2 (c 2.5 to 12) |
| line-search factor | 1.0 | 1.0 (a factor under 1: 10%) |
| max\|dz\| | 2.9 (0.154 x 18.68) | 1.5 to 6 |
| dDelta | +1.4e-4 (reverts call 1's) | +0.8e-4 to +1.6e-4 |
| Delta - Delta0 after call 2 | within 1e-5 | 1e-6 to 3e-5 |
| call time | 1950 s (ends about 16:00) | 1600 to 2300 (15:54 to 16:06) |
| converged by call 8 | 75% (c = 5 held: call 6 at the floor) | |

## Score of call 2 (read 16:01 UTC; call 2 ended 16:01:04, read 16:01:14 through watch9.sh)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| \|F\| after call 2 | 4.7e-3 (2.4e-3 to 1.1e-2) | 8.909e-03 (cut 3.445) | in range, 1.9x the point |
| c = \|F2\| / \|F1\|^2 | 5.0 (2.5 to 12) | 9.460 | in range |
| line-search factor | 1.0 | 1.0 | hit |
| max\|dz\| | 2.9 (1.5 to 6) | 8.364 (0.448 of call 1's 18.68) | above range |
| dDelta | +1.4e-4 (+0.8e-4 to +1.6e-4) | +1.4283e-04 (reverts call 1's -1.4346e-04 to 0.4%) | hit |
| Delta - Delta0 after call 2 | within 1e-5 | -6.29e-07 | hit (inside 1e-6 already) |
| call time | 1950 s, end about 16:00 (15:54 to 16:06) | 2009 s, end 16:01:04 | hit |
| sampled rss after call 2 | | 2.60 GB (1.81 GB after call 1) | |

c over calls 1, 2: 5.03, 9.46 (the sibling nh3109375c: 11.62, 8.42, 18.33, 4.72, 4.75). c is not constant and not a function of |F|.
The dz ratio of call 2 to call 1 is 0.448 against 0.23 in the sibling, with c |F1| at 0.29 (c of call 2) against 0.20: dz2 / dz1 = 1.5 c2 |F1|.
Delta went out by -1.4346e-04 and back by +1.4283e-04: the call 1 move in Delta was not a move toward the converged Delta.

## Forecast for call 3 (written 16:01 UTC, call 3 started 16:01:04, before it ends)

Rule used: dz3 = 1.5 c3 |F2| dz2 with c3 between 5 and 18 (the range of c so far in both runs), point c3 = 9.

| quantity | forecast | range |
|---|---|---|
| \|F\| after call 3 | 7e-4 (c = 9) | 3.5e-4 to 1.4e-3 (c 4.5 to 18) |
| line-search factor | 1.0 | 1.0 (a factor under 1: 7%) |
| max\|dz\| | 1.1 | 0.4 to 2.5 |
| \|dDelta\| | 1e-5 (ratio dDelta / dz about 1e-5, 7.7e-6 and 1.7e-5 so far) | 1e-6 to 4e-5; the sign is a coin toss |
| \|Delta - Delta0\| after call 3 | below 3e-5 | P(below 1e-6) 15% |
| call time | 2010 s, end 16:34:35 | 1800 to 2300 (16:31 to 16:39) |
| run end | 8 calls, call 8 ends about 19:22 (6 calls at 2010 s) | 18:40 to 20:00 |
| P(reason floor, or tol, by call 8) | 65% (c of 5 to 12: call 7 at the floor 1e-27 and call 8 the floor rule; c above 15 average leaves it_max) | |
| P(final \|Delta - Delta0\| below 1e-6) | 50% | |

## Score of call 3 (read 16:35 UTC; call 3 ended 16:34:23, read 16:34:34 through watch9.sh)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| \|F\| after call 3 | 7e-4 (3.5e-4 to 1.4e-3) | 1.6506e-04 (cut 54.0) | below range, 0.24x the point |
| c = \|F3\| / \|F2\|^2 | 9 (4.5 to 18) | 2.080 | below range |
| line-search factor | 1.0 | 1.0 | hit |
| max\|dz\| | 1.1 (0.4 to 2.5) | 1.313 | hit |
| \|dDelta\| | 1e-5 (1e-6 to 4e-5) | +1.689e-07 | below range |
| \|Delta - Delta0\| after call 3 | below 3e-5, P(below 1e-6) 15% | 4.60e-07 | hit, inside 1e-6 |
| call time | 2010 s, end 16:34:35 (16:31 to 16:39) | 1999 s, end 16:34:23 | hit |
| rss | | 2.62 GB | |

c over calls 1 to 3: 5.03, 9.46, 2.08. The rule dz3 = 1.5 c3 |F2| dz2 gave 0.23 against 1.313: the rule was wrong (it came from one pair of calls).
The step per unit residual, max|dz| / |F| of the call's start, is 239, 272, 147 here; 117, 36.7, 46.5, 36.7, 32 in nh3109375c (calls 2 to 6).
dDelta over max|dz| fell from 1.7e-5 to 1.3e-7: the Delta part of the step is close to nothing as |F| falls.
Delta - Delta0 is -4.60e-07 here (call 3) and +2.101e-07 in nh3109375c, at 2h and h.

## Forecast for call 4 (written 16:35 UTC, call 4 started 16:34:23, before it ends)

Rule used: max|dz| of call 4 = 60 x |F3| (between nh3109375c's 32 to 47 at the same stage and this run's 147 at the last call). |F4| = c |F3|^2 with c 4.7 (nh3109375c's value at |F| 1.2e-4).

| quantity | forecast | range |
|---|---|---|
| \|F\| after call 4 | 1.5e-7 | 5e-8 to 5e-7 (c 1.8 to 18) |
| line-search factor | 1.0 | 1.0 (below 1: 4%) |
| max\|dz\| | 1.0e-2 | 6e-3 to 2.5e-2 |
| \|dDelta\| | 1e-9 | 1e-10 to 1e-7 |
| Delta - Delta0 after call 4 | -4.6e-07 | -4.8e-07 to -4.4e-07 |
| call time | 2000 s, end 17:07:45 | 1900 to 2100 (17:06 to 17:10) |
| run end | call 7 by the floor rule at 18:47 (call 5 17:41, call 6 18:14), |F| near 1e-26 at call 6 | call 8 at 19:20: 17% |
| P(reason floor by call 8) | 88% | tol 2%, it_max 10% |
| P(final \|Delta - Delta0\| below 1e-6) | 92% | |

## Score of call 4 and the end of the run (read 17:10 UTC; call 4 ended 17:08:54, the log was first read 17:08:58 through the task notice, not the waiter: I read it before running mark.sh)

The run ended at call 4: reason cut (pilot.py's `--min_cut 2`: a call that cuts |F| by less than 2 ends it), converged False.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| \|F\| after call 4 | 1.5e-7 (5e-8 to 5e-7) | 1.5590e-04 (cut 1.0587, c 5722) | miss by 1000x |
| line-search factor | 1.0 (below 1: 4%) | 0.0625 (1/16) | the 4% case |
| max\|dz\| applied | 1.0e-2 (6e-3 to 2.5e-2) | 0.1907, so the full step is 0.1907 / 0.0625 = 3.05 | miss |
| \|dDelta\| applied | 1e-9 (1e-10 to 1e-7) | 1.113e-07 | in range at the top |
| Delta - Delta0 | -4.6e-07 (-4.8e-07 to -4.4e-07) | -3.489e-07 | outside range |
| call time | 2000 s, end 17:07:45 (17:06 to 17:10) | 2071 s, end 17:08:54 | hit |
| run end | call 7 by the floor rule, 88% | call 4, reason cut | miss (the stop by --min_cut was in my 4% line-search case only) |
| sampled rss | | 2.65 GB | |

The full Newton step at |F| 1.65e-04 is 3.05, a gain max|dz| / |F| of 1.85e4. In the previous calls the gain was 239, 272, 147 (calls 1 to 3), and in nh3109375c at the same
stage (|F| 1.2e-4 to 7e-8) 36.7 and 46.5. That is 125x the gain of call 3. The smallest pivot of the LU is the same in every call (2.0e-05), so the
residual that is left at call 4 lies mostly along the weakest direction (1.65e-4 / 2e-5 = 8, against the step of 3.05). The linear model holds at lam 1/16: it predicts
a cut by (1 - 1/16) = 0.9375, i.e. |F| 1.547e-4, against 1.559e-4 found (0.8% off). Lam 1/8 and above did not lower |F|. So the linear range along this step is between a step
of 0.19 and 0.38, and the full step 3.05 is far outside it.

Raw state at the end: `nh310875c_D3.010875_M320_ckpt.npz` (|F| 1.56e-4 at the accepted lam 1/16) and `_fail.npz` (what the pilot saved at the failed call; not read). Not a converged state, not a replan start.
