# D5 forecast (t5 m438), written 05:46 UTC 2026-12-17, before any D5 run or probe

Question: is Delta's 3.446e-8 chart dependence at W58 (P) the valley's integration plan or (M) the harmonic truncation at M 320?

## Which one I expect: M (P(plan is the cause, either Delta change >= 1e-9) = 0.03)

1. R4 already measured the plan's effect on the old chart: replanning W51 and W52 from 2431 to 2771 and 2839 steps (14% and 17% finer) moved Delta by 3.4e-24 and 8.0e-23 (replan_check, bar 1e-10). A plan change of that size does not reach Delta at 1e-22.
2. The new chart's plan was already fine enough: the design used 1895 steps against the converged state's own plan of 1708.
3. Block 7's residual on the design state sits in f1's top band (share 1.000). That is the signature of a truncation difference at the junction, which the plan does not touch.

## What D5 does, and the tolerance choice for D5b

D5a: `--replan --tol_step 1e-30 --hmax 0.05` on W58's converged state (npz sha256 681c2eae, tag nh30909375h22w, own plan 3176 in its record, 2839 used), the flags of R4 (valley only, no --replan_all, no --D/--Delta0), plus D4's solve flags.
D5b: the same on D4's converged state (npz sha256 41dfa2b2), at a tighter `--tol_step` that gives about 2560 steps (1.5 x 1708). The pilot has the setting, so no fallback to D4's own plan. Which tol_step gives it is unknown: R3 (1e-32) and R4 (1e-30) on the old chart give steps growing about 1.18x per two decades, so 1.5x needs about 1e-35 (range 1e-33 to 1e-37). I find it with short pilot runs on D4's state in D5/probe_*/ that I kill at the "replan at the state" line (about 40 s each), no new code. If the steps do not rise with tol_step (a floor of the double-double plan), I stop and say what the tool can do.

## Forecast

| item | D5a (old chart, W58) | D5b (new chart, D4's state) |
|---|---|---|
| replan line | 2839 -> 3176 (P 0.95 for 3176 +- 5) | 1895 -> 2560 (2400 to 2700) at the tol_step above |
| start \|F\| on the new plan | 3e-20 (1e-22 to 1e-18) | 6e-27 (3e-27 to 1e-24); P 0.5 it is below 1e-26 |
| Newton calls | 1 (1 to 2) | 0 (P 0.5) or 1 |
| converged, reason | yes, tol (P 0.9) | yes, tol (P 0.95) |
| final \|F\| | 5e-27 (1e-28 to 2e-26) | 5e-27 (1e-28 to 1e-26) |
| \|Delta change\| from the start state | 5e-23 (1e-24 to 1e-20) | 1e-26 (0 to 1e-22); exactly 0 if no solve |
| P(\|change\| >= 1e-10) | 0.02 | 0.01 |
| wall | 2400 s (1800 to 3300) | 3 min if no Newton call, else 2600 s (1900 to 3300) |

Both runs end by about 06:40 UTC if started at 05:55 and D5b needs a Newton call, by about 06:30 if D5b does not.
If D5b starts below tol, no Newton call is made and Delta is unchanged by construction. Then the measurement is its start |F| on the finer plan: Delta's gain on F is about 1e-5 (D4: dDelta 6e-8 for |F| 2e-3), so a start |F| of 6e-27 bounds a plan effect at about 1e-31.

## Addendum 05:46 UTC, after the probes and before D5a/D5b start

Probes (D5/run_probe.sh, sha256 16 89202a67daa6ee8c; pilot `--replan` on D4's state, 4 threads, killed at the replan line; each replan took 18 to 20 s):

| tol_step | valley steps (from 1895 used) | x D4's own plan 1708 |
|---|---|---|
| 1e-33 | 2081 | 1.22 |
| 1e-35 | 2373 | 1.39 |
| 1e-37 | 2706 | 1.58 |

My forecast was 1e-35 for 2560 (range 1e-33 to 1e-37): the range held, the point was one decade off. Log interpolation between 1e-35 and 1e-37 puts 1.5 x 1708 = 2562 at about 1e-36 (about 2535 steps, 1.48x). D5b runs at --tol_step 1e-36; its replan line gives the true count. The other forecast rows stand.

## D5 scoring (05:50 UTC)

| item | forecast | observed | |
|---|---|---|---|
| P or M | M, P(plan is the cause) 0.03 | plan not the cause (estimated change at most 2e-22, likely 1e-30) | hit |
| tol_step for 1.5x | 1e-35 (range 1e-33 to 1e-37) | 1e-36 gives 2534 steps (1.48x); 1e-35 gives 2373 | range held, point one decade off |
| D5a replan line | 2839 -> 3176 | 2839 -> 3176 | hit |
| D5a start \|F\| on the new plan | 3e-20 (1e-22 to 1e-18) | 1.123e-27 | MISS by 7 decades: I scaled from W51/W52, whose 2431-step plans were 14% to 17% too coarse and left 2e-21 to 5e-20; W58's 2839-step plan (R4's) is adequate |
| D5a Newton calls | 1 (1 to 2) | 0 | MISS (follows from the line above) |
| D5a final \|F\| | 5e-27 (1e-28 to 2e-26) | 1.123e-27 | in range |
| D5a \|Delta change\| | 5e-23 (1e-24 to 1e-20) | exactly 0, no step; estimated 2e-30 | not measured as forecast |
| D5a wall | 2400 s (1800 to 3300) | 92 s | MISS |
| D5b replan line | 1895 -> 2560 (2400 to 2700) | 1895 -> 2534 | hit |
| D5b start \|F\| | 6e-27 (3e-27 to 1e-24), P 0.5 below 1e-26 | 5.184e-27, no Newton call | hit (the 0.5 branch) |
| D5b \|Delta change\| | 1e-26 (0 to 1e-22), exactly 0 if no solve | exactly 0 | hit |
| D5b wall | 3 min if no Newton call | 76 s | hit within the note, faster than 3 min |
| P(change >= 1e-10) | 0.02 / 0.01 | no | hit |
| end | about 06:30 or 06:40 | D5b 05:48:12, D5a 05:48:28 | MISS (started 05:46:56; the solves never started) |

D5b's \|F\| is bit-equal to D4's final 5.184135024127964e-27: its maximum sits in block 6, which the valley plan does not touch.
