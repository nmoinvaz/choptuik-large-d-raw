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
