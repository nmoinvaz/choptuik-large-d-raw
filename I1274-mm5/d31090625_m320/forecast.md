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
