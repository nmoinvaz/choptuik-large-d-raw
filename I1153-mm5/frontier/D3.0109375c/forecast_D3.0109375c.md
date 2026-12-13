# Forecast, copy-start pilot at D 3.0109375 (written 2026-12-13 13:16 UTC, before the check and the run)

Basis: t5's numbers for the copy start (state 0 |F| 3.89e-2; the parabola miss at h 2.5e-4 is 1.31 in centre f0, the copy
33.7, so the copy at h 6.25e-5 is off by about 8 in centre f0), dh610's call 1 at the parabola start (|F| 1.88e-3, full step
max|dz| 0.615, line search 0.125, cut 1.11), my nullvec on the same start (the six weakest directions hold 0.09 of |dz|^2;
the step is mostly outside them), the D 3.015 fresh-plan pilot (1 call, 1539 s with the replan, 8 threads).

Where I disagree with t5's estimate: a Newton step is about the size of the error it removes, so the copy start's full step
is about 8 in max|dz|, 13 times the parabola start's 0.615, and dh610's line search accepted 0.125 of that one. The linear
model holding to about 0.08 in max|dz| then gives a factor near 0.01 here. The O(h^2) argument gives the error after a FULL
step, which the line search does not take.

| quantity | forecast | range |
|---|---|---|
| start check: state 0 \|F\|, tilted steps, margin | 3.89e-02, 2013, 5.840e-04 | match to 3 digits: 80% (a different rev and platform may move the last digit; a different step count would be a stop) |
| call 1: full max\|dz\| | 8 | 3 to 20 |
| call 1: line-search factor | 0.0156 | 0.002 to 0.125 (a factor of 1: 5%) |
| call 1: cut in \|F\| | 1.03 | 1.0 to 1.5 |
| P(cut >= 10 at factor 1), t5's "predictor order limits" | 5% | |
| P(cut < 2), t5's "refuted", run stops by --min_cut after call 1 | 88% | |
| call 1: full dDelta | +/-3e-6 | 1e-7 to 3e-5 |
| call 1 time (10 threads, beside the D 3.015 factor) | 1500 s | 1100 to 2400 |
| run time if it stops at call 1 | 1650 s | 1250 to 2600 |
| peak memory | 3 GB | 2 to 6 |
| if it goes on: calls to converge | 3 | 2 to 5 |
| if converged: Delta within 1e-6 of Delta0 | 90% | |
| converged within it_max 8 | 8% | |

Verdict I expect: the copy start does not move the frontier. Call 1 cuts |F| by 1.0x at a factor under 0.125, as dh610's
parabola start did, and the run stops by --min_cut. What would change my mind: a call-1 factor of 0.5 or more.

## Score after call 1 (read 14:21 UTC, call 1 ended 14:08:42; `nh3109375c_D3.010937_M320.{log,jsonl}`, `run.log`)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| start check: state 0 \|F\|, tilted steps, margin | 3.89e-02, 2013, 5.840e-04 | 3.89e-02, 2013, 5.840e-04 (13:17:43, 2 threads, 55 s, 511 MB) | hit |
| call 1: full max\|dz\| | 8 (3 to 20) | 8.915 | hit |
| call 1: line-search factor | 0.0156 (0.002 to 0.125; factor 1: 5%) | 1.0, the full step accepted | miss, the 5% case |
| call 1: cut in \|F\| | 1.03 (1.0 to 1.5) | 2.215 (3.886e-02 to 1.755e-02) | above range |
| P(cut >= 10 at factor 1): predictor order limits the frontier | 5% | no: 2.2 | |
| P(cut < 2), run stops by --min_cut after call 1 | 88% | no: 2.21 above 2, the run goes on | miss |
| call 1: dDelta | +/-3e-6 (1e-7 to 3e-5) | -3.005e-05 | at the edge of the range, 10x the point |
| call 1 time | 1500 s (1100 to 2400) | 1531 s wall (solve 1468 s) | hit |
| peak memory | 3 GB (2 to 6) | pending (the run's `/usr/bin/time` at its end); sampled rss 1.77 GB after call 1 | |
| calls to converge | 3 (2 to 5) | pending; Newton's c = \|F1\| / \|F0\|^2 = 11.6 gives 3.6e-3, 1.5e-4, 2.6e-7, 8e-13: convergence at call 6 or 7 | |
| Delta at convergence within 1e-6 of Delta0 | 90% | pending; call 1 moved Delta by -3.0e-5 | |

Call 1 is between t5's two thresholds (a cut of 2.2 at factor 1): not "predictor order limits" (needs 10 or more), not refuted
(needs under 2). What the forecast got wrong: it took the 0.08 linear range in max\|dz\| from dh610's parabola start and applied
it to every direction. The copy start's error is probably mostly a displacement along the branch (t5's reading, not tested here), and the
linearization holds over a full step of 8.9 in max\|dz\| there. dh610's parabola start took 0.125 of a 0.615 step.

## Forecast for call 2 (written 14:21 UTC, call 2 started 14:08:42, before it ends)

From c = 11.6 (Newton's quadratic regime: \|F1\| = c \|F0\|^2), the next \|F\| is 3.6e-3.

| quantity | forecast | range |
|---|---|---|
| \|F\| after call 2 | 3.6e-3 | 1e-3 to 1.2e-2 (cut 1.5 to 17) |
| line-search factor | 1.0 | 0.5 to 1.0 (a factor under 0.5: 15%) |
| max\|dz\| | 4.4 | 2 to 8 |
| dDelta | -1.5e-5 | -3e-5 to +3e-6 |
| cut under 2 (the run stops by --min_cut) | 12% | |
| call time | 1530 s | 1300 to 1900 (ends 14:34, range 14:30 to 14:41) |
| converged by call 8 | 70% | |

## Score of the call 2 forecast (read 14:34 UTC; call 2 ended 14:33:34)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| \|F\| after call 2 | 3.6e-3 (1e-3 to 1.2e-2) | 2.592e-03 (cut 6.77) | in range |
| line-search factor | 1.0 (0.5 to 1.0) | 1.0 | hit |
| max\|dz\| | 4.4 (2 to 8) | 2.054 | at the low edge |
| dDelta | -1.5e-5 (-3e-5 to +3e-6) | +2.964e-05 | wrong sign, outside range |
| cut under 2 (stop by --min_cut) | 12% | no (6.77) | hit |
| call time | 1530 s (1300 to 1900) | 1492 s wall, solve 1462 s, rss 2.56 GB | hit |

c = \|F2\| / \|F1\|^2 = 8.42 (call 1: 11.62). Delta - Delta0 = -4.1e-07 after call 2.

## Forecast for call 3 (written 14:34 UTC, call 3 started 14:33:34, before it ends)

| quantity | forecast | range |
|---|---|---|
| \|F\| after call 3 | 5.7e-5 (c = 8.4 held) | 2e-5 to 2e-4 (c 5 to 50) |
| c = \|F3\| / \|F2\|^2 | 8.4 | 4 to 30 |
| line-search factor | 1.0 | 0.5 to 1.0 (a factor under 0.5: 8%) |
| max\|dz\| | 0.06 (from the last two calls' \|dz\| against \|F\|, exponent 1.85) | 0.02 to 0.2 |
| dDelta | +4e-7 (Delta back to Delta0) | -5e-7 to +1.5e-6 |
| Delta - Delta0 after call 3 | within 3e-7 | 1e-6 (80%) |
| call time | 1490 s | 1300 to 1900 (ends 14:58, range 14:55 to 15:06) |
| calls to converge from here | 3 more (call 6) | 2 to 4 more |

## Score of call 3 and what happened to call 4 (read 15:22 UTC; call 3 ended 14:54:03, call 4 ended 15:21:08)

Call 3 was read 27 minutes after it ended. I wrote no forecast for call 4 before it ended: the call 3 line was not read until 15:21, and the read-first rule failed (waiter baseline taken after the event; `watch9.sh` takes it from a marker written when I read).

| quantity | forecast (call 3) | actual call 3 | verdict |
|---|---|---|---|
| \|F\| after call 3 | 5.7e-5 (2e-5 to 2e-4) | 1.2315e-04 (cut 21.0) | in range, 2x the point |
| c = \|F3\| / \|F2\|^2 | 8.4 (4 to 30) | 18.33 | in range |
| line-search factor | 1.0 | 1.0 | hit |
| max\|dz\| | 0.06 (0.02 to 0.2) | 0.0952 | in range |
| dDelta | +4e-7 (-5e-7 to +1.5e-6) | +6.44e-07 | in range |
| Delta - Delta0 | within 3e-7 (1e-6 at 80%) | +2.35e-07 | hit |
| call time | 1490 s (1300 to 1900), end 14:58 | 1229 s, end 14:54:03 | below range (lane B's rii ended 14:50:00, mid call) |

Call 4 (no forecast): |F| 1.2315e-04 -> 7.156e-08 (cut 1721), c = 4.72, max|dz| 5.73e-03, lam 1.0, dDelta -2.446e-08, 1625 s
(lane B's D3.010875c pilot started at 14:53:41, 18 threads on 18 cores), rss 2.66 GB, Delta - Delta0 = +2.10e-07.
c over calls 1 to 4: 11.62, 8.42, 18.33, 4.72.

## Forecast for call 5 (written 15:22 UTC, call 5 started 15:21:08, before it ends)

| quantity | forecast | range |
|---|---|---|
| \|F\| after call 5 | 2.4e-14 (c = 4.7) | 1e-15 to 1e-12 (c 0.2 to 20) |
| line-search factor | 1.0 | 1.0 |
| max\|dz\| | 1e-6 (from \|dz\| 5.7e-3 at \|F\| 7e-8 and the exponent of the last two calls, about 1) | 1e-7 to 1e-5 |
| dDelta | 1e-9 in size | 1e-11 to 1e-8 |
| Delta - Delta0 after call 5 | +2.1e-7 | 1.9e-7 to 2.4e-7 |
| call time | 1600 s (ends about 15:48) | 1300 to 1900 (15:43 to 15:53) |
| converged after call 6 (reason tol) | 85% | by call 7: 95% |

## Score of call 5 (read 15:48 UTC; call 5 ended 15:48:03, read 15:48:18 through watch9.sh)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| \|F\| after call 5 | 2.4e-14 (1e-15 to 1e-12) | 2.4336e-14 (cut 2.94e6) | hit |
| c = \|F5\| / \|F4\|^2 | 4.7 | 4.752 | hit |
| line-search factor | 1.0 | 1.0 | hit |
| max\|dz\| | 1e-6 (1e-7 to 1e-5) | 2.629e-06 | in range |
| dDelta | 1e-9 in size (1e-11 to 1e-8) | -1.540e-11 | at the low edge |
| Delta - Delta0 | +2.1e-7 (1.9e-7 to 2.4e-7) | +2.1013e-07 | hit |
| call time | 1600 s (1300 to 1900), end about 15:48 | 1615 s, end 15:48:03 | hit |

The forecast's "converged after call 6 (reason tol) 85%" was wrong in a way I could have seen: the run has the default `--tol 1e-28` (pilot.py line 717), and
call 6 lands near the arithmetic floor (nh3150f ended at 5.1e-28), so its \|F\| will not be below 1e-28. Call 6 is then followed by a call 7
that hits the floor rule (a cut under 10 at max\|dz\| under 1e-12, reason floor).
|dz| over |F| of the previous call: 117, 36.7, 46.5, 36.7 for calls 2 to 5.

## Forecast for call 6 and call 7 (written 15:48 UTC, call 6 started 15:48:03, before it ends)

| quantity | forecast | range |
|---|---|---|
| call 6 \|F\| after | 1.5e-27 (c = 4.75 gives 2.8e-27, the floor is near 5e-28) | 5e-28 to 4e-27 |
| call 6 max\|dz\| | 1e-12 (40 x \|F\| of call 5) | 4e-13 to 3e-12 |
| call 6 dDelta | 6e-18 in size (5.9e-6 x max\|dz\|) | 1e-19 to 1e-16 |
| Delta - Delta0 after call 6 | +2.101e-07 | 2.09e-07 to 2.11e-07 |
| call 6 time | 1600 s, end 16:14:40 | 1300 to 1900 (16:10 to 16:20) |
| call 7 | starts at 16:14:40, ends the run by the floor rule (reason floor, a cut under 10 at max\|dz\| under 1e-12) | P(reason floor) 85%, P(reason tol) 10% |
| call 7 time | 1600 s, end about 16:41 | 1300 to 1900 |
| final Delta - Delta0 | +2.101e-07, inside 1e-6 | yes: 97% |

## Forecast for the replan nh3109375cf (written 15:50 UTC, before it starts; it starts when nh3109375c ends, about 16:41)

Basis: D 3.015 (nh3150f): the plan change left |F| at 2.1e-16 there and 6.4e-7 at D 3.011 (job 6); this state is converged near 1e-28 on
its inherited plan at D 3.0109375, close to 3.011. The replan builds a new plan for every segment (3218 steps at D 3.015).

| quantity | forecast | range |
|---|---|---|
| state 0 after the replan, \|F\| | 3e-7 | 1e-9 to 1e-5 |
| calls to reach \|F\| < 1e-26 (reason tol) | 3 | 2 to 5 |
| line-search factor of call 1 | 1.0 | 0.5 to 1.0 |
| c of call 1, \|F1\| / \|F0\|^2 | 5 | 2 to 20 |
| tilted steps of the new plan | about 2400 | 2013 to 3500 |
| Delta change over the replan, \|Delta_f - Delta_c\| | 3e-7 | 1e-9 to 1e-5 |
| Delta_f - Delta0 | +2.1e-7 plus that change: within 1e-6 | P(within 1e-6) 70% |
| time to the end | 5200 s (about 17:30 to 18:15) | 3500 to 9000 s |

The size of the Delta change is the number to watch: the inherited plan's Delta and the fresh plan's Delta differ by the plan's truncation at this D,
and a change near 1e-7 would say that the second order start (parabola through 3.0109375, 3.011 and 3.01125) is limited by this plan error and
not by the predictor.

## Score of call 6 (read 16:15 UTC; call 6 ended 16:15:04, read 16:15:10 through watch9.sh)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| \|F\| after call 6 | 1.5e-27 (5e-28 to 4e-27) | 1.0337e-26 (cut 2.35e12) | above range, 6.9x the point |
| max\|dz\| | 1e-12 (4e-13 to 3e-12) | 7.857e-13 | hit |
| \|dDelta\| | 6e-18 (1e-19 to 1e-16) | 5.215e-18 | hit |
| Delta - Delta0 | +2.101e-07 (2.09e-07 to 2.11e-07) | +2.101325e-07 | hit |
| line-search factor | 1.0 | 1.0 | hit |
| call time | 1600 s, end 16:14:40 (16:10 to 16:20) | 1621 s, end 16:15:04 | hit |
| rss | | 2.70 GB | |

c = |F6| / |F5|^2 = 17.45, from the quadratic law's own value of 4.75: call 6 is not in the quadratic regime any more. |F| 1.03e-26 sits above the
5.1e-28 of nh3150f and above the 1e-26 tol that t5 gave the seeds, so the floor of this state is about 1e-26, not 1e-27. The default tol
1e-28 has nothing to do with it: no run at 1e-26 or 1e-28 stops by tol on this state's floor. The replan's `--tol 1e-26` is at this floor too; the replan stops by floor,
not by tol, unless the new plan's floor is lower.

## Forecast for call 7 (written 16:15 UTC, call 7 started 16:15:04, before it ends)

Call 6's step (max|dz| 7.9e-13) is in the noise of the f64 residual, so call 7 should cut |F| by less than 10, which ends the run by the floor rule.

| quantity | forecast | range |
|---|---|---|
| \|F\| after call 7 | 1e-26 | 3e-27 to 5e-26 |
| cut of call 7 (\|F6\| / \|F7\|) | 1 | 0.2 to 8 (a cut of 10 or more: 12%, and call 8 runs) |
| max\|dz\| | 5e-13 | 1e-13 to 2e-12 |
| \|dDelta\| | 3e-18 | 1e-19 to 3e-17 |
| Delta - Delta0 | +2.1013e-07 | 2.1010e-07 to 2.1016e-07 |
| call time | 1620 s, end 16:42:05 | 1500 to 1800 (16:40 to 16:45) |
| reason | floor 85% | tol 2%, it_max 0%, other (stall, stop) 13% |
| converged True | 88% | the chain then starts the replan nh3109375cf |

## Score of call 7 (read 16:42 UTC; call 7 ended 16:41:58, read 16:42:03 through watch9.sh)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| \|F\| after call 7 | 1e-26 (3e-27 to 5e-26) | 6.1627e-28 | below range |
| cut of call 7 | 1 (0.2 to 8; 10 or more: 12%) | 16.77 | the 12% case: no floor stop |
| max\|dz\| | 5e-13 (1e-13 to 2e-12) | 5.339e-24 | wrong by 11 orders |
| \|dDelta\| | 3e-18 (1e-19 to 3e-17) | 1.003e-30 | wrong by 12 orders |
| Delta - Delta0 | +2.1013e-07 | +2.101325e-07 | hit |
| call time | 1620 s, end 16:42:05 (16:40 to 16:45) | 1614 s, end 16:41:58 | hit |
| reason | floor 85% | none: call 8 runs | miss |

The step forecast was an error of mine: I carried call 6's max|dz| of 7.9e-13 over to call 7, but the step goes with the residual it starts from
(call 6 started from |F| 2.43e-14, call 7 from 1.03e-26). max|dz| / |F of the call's start| is 32.3 at call 6 and 516 at call 7, so at 1e-26 the
step is 5.3e-24 and |F| is still falling: 1.03e-26 -> 6.16e-28. The state's floor is not 1e-26 but below 6e-28 (nh3150f: 5.1e-28). My line "the state's floor is about 1e-26"
in the call 6 score is wrong and is replaced by this.

Consequence for the chain: call 8 is the last (--it_max 8). If it cuts by 10 or more, the loop ends with reason it_max and converged False although
|F| is under the seeds' tol of 1e-26. chainA_rp.sh (checks converged True) was killed at 16:42:40 (its bash parent only) and replaced by
chainA_rp2.sh, which also accepts reason it_max with |F| < 1e-26; its check (chk_rp.py) was tested on nh3150f's json with controls
(it_max at F 5e-29: yes; it_max at 5e-24: no; stall: no; Delta 1e-3 off: no; missing npz: no).

## Forecast for call 8 (written 16:42 UTC, call 8 started 16:41:58, before it ends)

| quantity | forecast | range |
|---|---|---|
| \|F\| after call 8 | 5e-28 | 2e-28 to 7e-28 |
| cut of call 8 | 1.2 | 0.9 to 4 (10 or more: 8%) |
| max\|dz\| | 5e-24 | 1e-24 to 3e-23 |
| \|dDelta\| | 1e-30 | 1e-32 to 1e-29 |
| Delta - Delta0 | +2.101325e-07 | unchanged to 1e-12 |
| call time | 1615 s, end 17:08:55 | 1500 to 1750 (17:07 to 17:11) |
| reason | floor 90% (converged True) | it_max with \|F\| under 1e-26 8%, other 2% |
| the replan starts after the run | 98% | |

## Score of call 8 and the end of nh3109375c (read 17:10 UTC; call 8 ended 17:09:28, read 17:10:20 after the waiter and the task notice at 17:09)

The run ended at call 8 by the floor rule: reason floor, converged True (not it_max, not tol), Delta 2.0793340200047192570406071399217768982717058229291, |F| 1.27e-28, 8 steps, 12389 s.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| \|F\| after call 8 | 5e-28 (2e-28 to 7e-28) | 1.272e-28 (cut 4.84) | below range |
| cut of call 8 | 1.2 (0.9 to 4; 10 or more: 8%) | 4.84 | above range, under 10 |
| max\|dz\| applied | 5e-24 (1e-24 to 3e-23) | 6.83e-26 at lam 0.125 (full step 5.5e-25) | below range |
| line-search factor | not forecast | 0.125 | |
| \|dDelta\| applied | 1e-30 (1e-32 to 1e-29) | 3.52e-32 | in range |
| Delta - Delta0 | +2.101325e-07 | +2.101324667e-07 (final) | hit |
| call time | 1615 s, end 17:08:55 (17:07 to 17:11) | 1650 s, end 17:09:28 | hit |
| reason | floor 90% | floor | hit |
| the replan starts after the run | 98% | started 17:09:42 (chainA_rp2.sh check: yes True floor F 1.27e-28 d 2.1013e-07) | hit |

Which way call 8 ended: floor, converged True. The chain's it_max rule was not needed.
|F| by call: 3.886e-2, 1.755e-2, 2.592e-3, 1.2315e-4, 7.156e-8, 2.434e-14, 1.034e-26, 6.163e-28, 1.272e-28. c = |F_new| / |F_old|^2: 11.62, 8.42, 18.33, 4.72, 4.75, 17.45, then past the quadratic regime.

The replan nh3109375cf started 17:09:42 (10 threads): the state's own plan of 2013 tilted steps became 2366 in the replan of the segment holding the valley, and the whole plan 4584 -> 5219 steps over 20 segments.

## Score of the replan nh3109375cf (scored 20:43 UTC 2026-12-13, late: the replan ended 17:10:37 and the forecast above was written 15:50; read from `nh3109375cf_D3.010937_M320.log` and `.json`)

The replan ended by reason tol at state 0 with no Newton call: |F| 1.272e-28, 2366 tilted steps in the valley segment (5219 in all against 4584), 55 s.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| state 0 after the replan, \|F\| | 3e-7 (1e-9 to 1e-5) | 1.272e-28 | miss, 21 orders below the range |
| calls to reach \|F\| < 1e-26 | 3 (2 to 5) | 0 | miss |
| line-search factor and c of call 1 | 1.0 and 5 | no call | not scored |
| tilted steps of the new plan | about 2400 (2013 to 3500) | 2366 | hit |
| Delta change over the replan | 3e-7 (1e-9 to 1e-5) | 0 (the npz's zh and zl are bit-equal to nh3109375c's) | miss |
| Delta_f - Delta0 | within 1e-6, P 70% | +2.101325e-07 | hit |
| time to the end | 5200 s (3500 to 9000) | 55 s | miss |

Reading: my basis was wrong. The 2.1e-16 (D 3.015) and 6.4e-7 (D 3.011, job 6) were what a plan change did to states converged on a COARSE inherited plan; this state was converged
on the plan of 2013 steps that already resolves the valley, and the fresh plan leaves max |F| bit for bit at 1.272284728701763e-28. A bit-equal max |F| with 19 of 20 segments changed (counted from the log line) means the maximum sits in
the unchanged segment (segment 9 keeps 79 steps) and every changed segment is below it; the per-segment |F| are not printed, so I did not check that.
The inherited plan at D 3.0109375 is converged to the floor, which is what the tangent_h runs start from.
