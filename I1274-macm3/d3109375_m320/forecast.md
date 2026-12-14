# Forecast for D 3.0109375 M 320 (written 2026-12-13 18:21 UTC, before the chart check and the run)

Basis: job 2 (`d3022_m320/`, D 3.022 M 320, 2772 steps, n 26881: factor 23,268 s, Newton step 3,323 s, iteration 145 s,
3.55 GB resident) and D 3.035 M 320 (2145 steps, n 28161: factor 21,620 s). This state has 5239 steps and n 28161.

Cost model for the factor. Two readings of the two M 320 factors: time grows with the node count (20 to 21) and with the step
count to the power 0.5, giving 33,000 s; or it grows as n^4.0 (the M 320 to M 384 exponent) and linearly with the steps,
giving 53,000 s. Forecast the middle of the two.

| quantity | forecast (range) | basis |
|---|---|---|
| chart `\|F\|` on the own plan, before Newton | 1.3e-28 (1e-29 to 1e-26) | mm5's 1.27e-28; the own plan is a fresh tol 1e-32 plan like its replan |
| control `\|F\|` (`--mutate=chart`) | 1e-6 (1e-8 to 1e-4) | D 3.022: 1.3e-6 (M 320), 2.2e-7 (M 384); D 3.035: 6.8e-9 |
| lam | 8.775 (8.74 to 8.81) | sigma 8.7694; exponent d ln gamma / d ln(D-3) falling to 0.213 |
| gamma | 0.1140 (0.1135 to 0.1144) | 1 / lam |
| Newton `\|F\|` after step 1, after step 2 | 1e-28 (1e-30 to 1e-27), same | the state is solved to the chart; floor of the dd residual about 1e-27 to 1e-28 (job 2 step 2 ended 9e-28) |
| Newton dDelta, step 1 | 1e-31 (1e-33 to 1e-29) | job 2: dDelta about 1e-5 of the \|F\| before, 2.5e-21 from 1.8e-16 |
| Newton seconds per step | 5,000 (3,300 to 6,500) | 3,323 s at 2772 steps, grows with the steps |
| factor seconds | 42,000 (28,000 to 58,000) | cost model above |
| max resident set | 5 GB (3.5 to 8) | 3.55 GB at 2772 steps |
| steps (tol 1e-15) | 5 (4 to 8) | sigma 0.006 from lam; change falls about 23 x at 0.07 away, 1e6 x at 5e-7 away, so about 1/distance |
| seconds per step | 250 (150 to 330) | 145 s at 2772 steps |
| max abs M(lam)x / max abs x | 1e-20 (1e-27 to 1e-15) | job 1 1.3e-20 from 0.07 away, job 2 2.7e-30 from 5e-7 away |
| lam(after) - lam(before Newton) | below 1e-24 in magnitude | job 2: 2.65e-20 from \|F\| 1.8e-16, so about 1e-4 of the \|F\| before |
| total wall | 15 h (10.5 to 19.5) | 2 Newton steps + factor + 5 steps + 2 compare steps |

Plan note. rii.py's `--plan=own` builds a fresh plan (tol 1e-32, `--hmax`); `--plan=stored` uses the 5239 stored steps.
If the two read differently on the check, report both (the stop rule applies to the run as ordered, the own plan).


## Scoring (scored 2026-12-14 08:11 UTC, from `checks.log`, `rii_m320_block` and `rii_m320_block.log`)

| quantity | forecast (range) | measured | verdict |
|---|---|---|---|
| chart `\|F\|` on the own plan | 1.3e-28 (1e-29 to 1e-26) | 1.272e-28 (stored plan 1.272e-28) | in range |
| control `\|F\|` | 1e-6 (1e-8 to 1e-4) | 2.215e-04 | missed high, just above the range's top; fires |
| lam | 8.775 (8.74 to 8.81) | 8.7697928970142806 (sigma 8.7694, 3.929e-04 below) | in range, 0.0052 below the forecast |
| gamma | 0.1140 (0.1135 to 0.1144) | 0.11402777827746137 | in range |
| Newton `\|F\|`, step 1 | 1e-28 (1e-30 to 1e-27) | 1.272e-28 -> 3.653e-29 | in range |
| Newton `\|F\|`, step 2 | the same | 3.653e-29 -> 2.072e-27 | missed high: up 57 x, the dd residual floor |
| Newton dDelta, step 1 | 1e-31 (1e-33 to 1e-29) | -7.304e-31 (step 2: +6.144e-31) | in range |
| Newton seconds per step | 5,000 (3,300 to 6,500) | 5118, 5296 | in range |
| factor seconds | 42,000 (28,000 to 58,000) | 38,000 | in range |
| max resident set | 5 GB (3.5 to 8) | 3.67 GB; peak footprint 2.66 GB | in range, at the bottom |
| steps (tol 1e-15) | 5 (4 to 8) | 4 (changes 3.9e-04, -2.8e-07, 1.9e-11, -3.9e-15) | in range |
| seconds per step | 250 (150 to 330) | 290, 242, 193, 191 | in range |
| max abs M(lam)x / max abs x | 1e-20 (1e-27 to 1e-15) | 2.441e-21 | in range |
| lam(after) - lam(before Newton) | below 1e-24 | -9.778e-19 | missed high |
| total wall | 15 h (10.5 to 19.5) | 49608 s = 13.8 h | in range |

The compare row's one step (+9.778e-19, correction 2.55e-21) is the remainder of the main iteration, not an effect of the Newton
steps: the main run's last change was -3.909e-15, and the compare change is 2.5e-04 of it, the size of the ratios of its last
changes (7.2e-04, 6.5e-05, 2.1e-04). The compare starts converged to its `--tol`, so it takes one step and cannot resolve a
smaller difference. The row bounds the effect of the two Newton steps on lam by 1e-18. The Newton steps moved Delta by 7e-31; D 3.022
M 320 gave a lam change of about 10 x its dDelta (2.65e-20 from 2.5e-21), which would put the effect near 1e-29 (an inference, not
measured).

The exponent d ln gamma / d ln(D - 3) from D 3.022 (M 320) to D 3.0109375 (M 320) is 0.2109, against 0.213 in the forecast and
0.2471 for 3.035 to 3.022.
