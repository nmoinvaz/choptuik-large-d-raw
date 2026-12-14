# Forecast, written before the run (2026-12-14, 00:16 UTC)

Basis: t5's forecast of 00:12 (lambda 8.7740, gamma 0.11397, about 7 h on 10 threads), macm3's forecast for
D 3.0109375 (`I1274-macm3/d3109375_m320/forecast.md`), and mm5's jobs at D 3.011, 3.015 and 3.02 (M 320, block storage).
No lambda is measured at a D below 3.011 yet, so lambda rests on the parabola in D (3 nodes, extrapolated by 1e-4).

| quantity | forecast | range | basis |
|---|---|---|---|
| chart max abs F, plain | 6.3e-29 | 3e-29 to 3e-28 | the state's stored floor; macm3's check gave its stored 1.272e-28 |
| chart max abs F, `--mutate=chart` | 2e-4 | 1e-6 to 1e-3 | macm3's control 2.2e-4 at 3.0109375 |
| chart max abs F, `--plan stored` | 6.3e-29 | 3e-29 to 3e-28 | equals plain when the plan came from the same code |
| lam | 8.7740 | 8.770 to 8.778 | parabola of the table's lambda (sigma 8.773959) |
| gamma = 1/lam | 0.11397 | 0.11390 to 0.11403 | 1/lam |
| smallest / largest pivot of M(sigma) | 2.8e-5 / 1.8e3 | 1e-5 to 5e-5 / 1.5e3 to 2.5e3 | 2.83 to 2.89e-5 at D 3.011 to 3.02; largest 4.3e2, 9.5e2, 1.65e3 at 3.02, 3.015, 3.011 |
| Newton \|F\| after 2 steps | 1e-28 | 3e-29 to 1e-27 | the input is at the floor; D 3.011's third step ended at 1.1e-27 from 3.5e-22 |
| Newton dDelta per step | 1e-28 | 1e-31 to 1e-26, sign open | cg's call 6 moved Delta by that much at the floor |
| Newton seconds per step | 1800 | 1500 to 2600 | 2032, 1750, 1808 s at D 3.011; concurrency with q (8 threads) until its gate |
| factor seconds | 16,000 | 13,000 to 22,000 | 14,397 s at 3.011; 11,252 s at 3.015; macm3 21,620 to 23,268 s at 2145 to 2772 steps on 8 threads |
| max resident set | 4.1 GB | 2.6 to 5.5 GB | 4.08 GB at 3.011 with Newton; 2.6 GB at 3.015 and 3.02 without |
| iterations to tol 1e-15 | 5 | 4 to 8 | macm3: change falls about 1/distance of sigma from lam; here 1e-4 to 4e-3 |
| seconds per iteration | 210 | 150 to 280 | 150 to 240 s at D 3.011 |
| max abs M(lam)x / max abs x | 1e-20 | 1e-27 to 1e-15 | macm3's forecast, 2.7e-30 from 5e-7 away; the 3.011 job stopped at its cap with 1.6e-12 |
| lam(after) - lam(before Newton) | 1e-17 | magnitude 1e-20 to 1e-14, sign open | the state is at the floor, the 2 steps move it by 1e-28 |
| total wall, chart checks to end | 23,000 s (6.4 h) | 19,000 to 32,000 s | 3 Newton-less checks about 1 min each; 2 Newton steps 3,600 s; factor 16,000 s; two passes about 2,500 s |
| exit code of the main run | 0 | | P 0.9; risk: memory, the weak direction, a pass that hits the 16 step cap |

Calls on the stop rule: P(plain chart at most 1e-14) 0.99, P(control above 1e-10) 0.98.

Confound to read the times against: the pilot of q (8 threads, D3.010890625q) runs until its gate at about 01:10 UTC.
The chain starts when h's pilot stops, about 00:24, so the first 45 minutes share the 18 cores with q.
Lambda at D 3.0109375 is not yet known (macm3's job is running), so the lam row cannot be scored against it.

## Chart checks scored (read by me at 00:28 UTC, from `checks.log`)

The chain started the checks at 00:26:51, when D3.010875h's pilot stopped at its gate. Main run started 00:28:33.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| chart max abs F, plain | 6.3e-29 (3e-29 to 3e-28) | 6.269e-29 (40 s) | hit |
| chart max abs F, `--mutate=chart` | 2e-4 (1e-6 to 1e-3) | 2.290e-04 (40 s) | hit; the control fires |
| chart max abs F, `--plan stored` | 6.3e-29 (3e-29 to 3e-28) | 6.269e-29 (22 s) | hit, equal to plain |
| stop rule (plain at most 1e-14, control above 1e-10) | go, P 0.97 | go | hit |

Next scoring: the first Newton step, forecast 1800 s (1500 to 2600), so the line `newton 1:` at about 00:59 (00:54 to 01:12).

## Newton step 1 scored (read by me at 01:00 UTC, from `rii_m320_block.log`)

`[ 1901 s] newton 1: |F| 6.269e-29 -> 1.016e-27, dDelta -3.661e-31 (1861 s)`. Started 00:28:33, so the line came at 01:00:14.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton seconds per step | 1800 (1500 to 2600) | 1861 | hit |
| Newton \|F\| after step 1 | (the row is for 2 steps: 1e-28, 3e-29 to 1e-27) | 1.016e-27 | at the top edge of the range for 2 steps; the step at the floor raises \|F\| 16 times |
| Newton dDelta, step 1 | magnitude 1e-28 (1e-31 to 1e-26) | -3.661e-31 | inside the range, at its lower edge |

The 2-step row is scored after step 2 (line `newton 2:`, forecast about 01:31).

## Newton step 2 scored (read by me at 01:31 UTC, from `rii_m320_block.log`)

`[ 3727 s] newton 2: |F| 1.016e-27 -> 4.129e-29, dDelta -6.518e-32 (1826 s)`. Started 00:28:33, so the line came at 01:30:40. The Newton phase is done; the factor starts now.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton seconds per step (steps 1, 2) | 1800 (1500 to 2600) | 1861, 1826 | hit, both |
| Newton \|F\| after 2 steps | 1e-28 (3e-29 to 1e-27) | 4.129e-29 | hit, at the low edge; step 1 raised it to 1.016e-27, step 2 cut it 25 times |
| Newton dDelta per step | magnitude 1e-28 (1e-31 to 1e-26), sign open | -3.661e-31, -6.518e-32 | step 1 in range at its edge; step 2 below the range (1.5 times); both negative |
| Delta after the two steps, minus the stored Delta | (the lam row, scored at the end) | -4.31e-31 | |

Next scoring: the factor line, forecast 16,000 s (13,000 to 22,000) from the end of the Newton phase (01:30:40), so about 05:57 (05:07 to 06:57), then the iteration lines (about 210 s each).

Factor line (05:37 UTC; the line is stamped 18494 s after the start at 00:28:33, so 05:36:47):
`[ 18494 s] M(sigma) at 8.773959193417163 (block): sign +0 ln|det| nan pivots 2.89e-05..1.16e+03 (14767 s)`
The `sign +0 ln|det| nan` form is the block-storage output of every earlier job's factor line (D 3.011, 3.015, 3.02 and the others), not a new result.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| factor seconds | 16,000 (13,000 to 22,000) | 14,767 | hit, 8% below the point |
| smallest pivot of M(sigma) | 2.8e-5 (1e-5 to 5e-5) | 2.89e-5 | hit |
| largest pivot of M(sigma) | 1.8e3 (1.5e3 to 2.5e3) | 1.16e3 | miss, 23% below the range; the earlier jobs' largest pivots (4.3e2 to 1.67e3) were not monotone in D |
| factor line time | about 05:57 (05:07 to 06:57) | 05:36:47 | hit |

Next: the iteration lines, forecast about 210 s each (150 to 280), 5 iterations (4 to 8): the iterations end about 05:54 (05:50 to 06:05). The two passes after them (about 2,500 s) end the run about 06:35 (06:20 to 07:00); the total-wall row, less the 1,233 s the factor saved, gives 06:31. (Corrected at 05:38 UTC from a looser first sentence, before any iteration line was read.)

Iteration lines (05:53 UTC; the five steps at 18751, 18965, 19135, 19306 and 19475 s after the start, so 05:41:04 to 05:53:08):

| step | lam | change | correction | evaluations | seconds |
|---|---|---|---|---|---|
| 1 | 8.7745430819999143232 | +5.839e-04 | 2.194e-04 | 6 | 256.2 |
| 2 | 8.7745424595040374475 | -6.225e-07 | 9.414e-10 | 5 | 214.9 |
| 3 | 8.7745424595647828671 | +6.075e-11 | 1.300e-13 | 4 | 169.5 |
| 4 | 8.7745424595647638227 | -1.904e-14 | 4.814e-17 | 4 | 170.7 |
| 5 | 8.7745424595647638298 | +7.075e-18 | 1.848e-20 | 4 | 169.7 |

| quantity | forecast | actual | verdict |
|---|---|---|---|
| lam | 8.7740 (8.770 to 8.778) | 8.7745424595647638298 | in range, point off by 5.42e-4 (6e-5 of lam); the parabola through the table's lambda sat that far from the 21-node row's own |
| iterations to tol 1e-15 | 5 (4 to 8) | 5 (the change of step 5, 7.1e-18, is the first below 1e-15) | hit |
| seconds per iteration | 210 (150 to 280) | 256, 215, 170, 171, 170; mean 196 | hit |

Still to score when the run ends: gamma = 1/lam, max abs M(lam)x / max abs x, lam(after) - lam(before Newton), the two passes, the total wall, the exit code, the max resident set.

Final line (05:54 UTC; stamped 19517 s, so 05:53:50): `lam 8.7745424595647638298, gamma 0.11396605630529960988; max|M(lam) x| / max|x| 1.160e-23`

| quantity | forecast | actual | verdict |
|---|---|---|---|
| gamma = 1/lam | 0.11397 (0.11390 to 0.11403) | 0.11396605630529960988 | hit, 4e-6 from the point |
| max abs M(lam)x / max abs x | 1e-20 (1e-27 to 1e-15) | 1.160e-23 | in range, 3.1 orders below the point |

The passes (`--compare`) are still running at 05:54. Still to score: lam(after) - lam(before Newton), the passes, the total wall, the exit code, the max resident set.

## Run ended (05:57 UTC; read by me from `rii_m320_block.log` and `chain.out`)

Compare step: `[ 19687 s] step 1: lam 8.7745424595647638298 (change -2.707e-21), correction 7.098e-24, 4 evaluations (170.8 s)`, then `before the Newton steps: lam 8.7745424595647638298; lam(after) - lam(before) +2.707e-21 (gamma -3.516e-23)`. Wall `19687.67 s`, maximum resident set size 3,735,994,368 B, `job rc 0`, `chain gamma rc 0`, end 05:56:41.
The `peak memory footprint 1294576` and `instructions retired` 1.08e7 lines are the same constants in every job's log through jobm3.sh (the three chart checks and D 3.011, 3.015 jobs show 1,294,576 too), so they belong to the wrapper, not the job; the job's peak is the maximum resident set size.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| lam(after) - lam(before Newton) | magnitude 1e-17 (1e-20 to 1e-14), sign open | +2.707e-21 (gamma -3.516e-23) | miss, 3.7 times below the range; the two Newton steps moved Delta by -4.31e-31, as the row said, but lam moved 4 orders less than 1e-17 |
| max resident set | 4.1 GB (2.6 to 5.5) | 3.736 GB | hit |
| total wall, chart checks to end | 23,000 s (19,000 to 32,000) | 19,687 s (the run alone, from 00:28:33) | in range, at its lower edge; the row's make-up was wrong, see below |
| exit code of the main run | 0 | 0 | hit |

The "two passes about 2,500 s" in the total-wall row did not exist: after the iterations the run had one 42 s residual check (19475 to 19517 s) and the `--compare` step of 171 s, 213 s in all. The factor ran 1,233 s under its point and the passes about 2,290 s under theirs, so the total landed in the range by a cancelling pair of errors, not by a good forecast. The `--compare` row of the table and the two-pass time are my misreading of what `--compare` does.

Corrections to my own notes above, written 05:57 UTC:
- The largest-pivot row's note said the earlier jobs' largest pivots "were not monotone in D". They were monotone (4.3e2, 9.5e2, 1.65e3 at D 3.02, 3.015, 3.011, rising as D falls) and this row's 1.16e3 breaks that trend; the cause was not examined.
- The lam row's note says the parabola through the table's lambda "sat that far from the 21-node row's own". That is a guess; I did not test it.

### Whole-forecast tally (17 rows of the table, and the stop-rule call)

| result | rows |
|---|---|
| hit | chart plain, chart control, chart stored plan, stop-rule call (P 0.97), gamma, smallest pivot, Newton seconds, Newton |F| after 2 steps (at the low edge), factor seconds, factor time, max resident set, iterations, seconds per iteration, exit code |
| in range, off the point | lam (5.4e-4 off), max abs M(lam)x / max abs x (3.1 orders below), total wall (a cancelling pair of errors) |
| miss | largest pivot (23% below the range), Newton dDelta step 2 (1.5 times below the range), lam(after) - lam(before Newton) (3.7 times below the range) |

Results: lam 8.7745424595647638298 and gamma 0.11396605630529960988 at D 3.01090625, M 320, on the 21-node solution (the 22-node Delta of h22 is 1.2517360776e-6 below its Delta).

Correction (06:04 UTC): the tally heading above says 17 rows; its three lines list 13 rows and the stop-rule call as hits, 3 in range and 3 misses, 19 rows in all. The heading was a counting slip; the lines are right.
