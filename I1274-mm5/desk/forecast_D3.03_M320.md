# Forecast, D 3.03, M 320 (p5y), sigma 7.0111, --newton 2 --compare --save (written 2026-12-12 23:32 UTC, before the main run; lane B, 8 threads, after job 5b)

Order: t5 (hc 17:23 and 23:40): p5y as planned, `--newton 2`; chart-check bar waived (1.320e-08 on its own plan, p5y was solved on a 2103-step plan and its own plan needs 4922), the Newton bar stands (last step below 1e-20, a step cutting |F| by less than 10x above the floor stops it).
Sigma by interpolation (t5's rule of 23:40): ln lam linear in ln(D-3) through D 3.04 (6.51292) and D 3.026 (7.27297, job 1), both measured; D 3.03 lies between them, so sigma 7.0111 (slope -0.2562). The local slope changes by about 0.04 over that interval, so the interpolation error is at most about 0.007 in lam.

Basis: factor of job 5 (4583 steps, M 320) 14397 s, 3.14 s per step; plan steps stored 2103, own 4922 (ratio 2.34). Newton steps of job 5: 2032, 1750, 1808 s on 4583 steps, so 4922 steps: about 2200 s each. Newton step 1: job 5's |F| fell 6.399e-07 -> 3.955e-12 (about 9.7 |F|^2), so 1.32e-8 -> about 2e-15 (quadratic), and step 2 then reaches the floor (job 5 step 2 reached 3.5e-22 from 4e-12, step 3 1.1e-27). dDelta of step 1: job 5 had 1.23e-10 for 6.4e-07, job 1 1.0e-16 for 3.7e-13 (ratio 2e-4 to 3e-4 per unit |F|), so about 3e-12 here. Compare row: job 1's Newton step moved lam by about -4.7e-15 for dDelta 1.0e-16 (an estimate from its tail), so about -46 dDelta, giving -1e-10 here (job 5's compare row, once read, replaces this ratio). Rate law (desk/steps_law.py): ratio 0.55 |lam - sigma|, d about 0.007 gives 6 steps at tol 1e-15, in a factor-3 range 6 to 6, plus the transient.

| quantity | forecast | range |
|---|---|---|
| Newton step seconds (each) | 2200 s | 1700 to 3200 |
| \|F\| after Newton step 1 | 2e-15 | 1e-17 to 1e-12 |
| \|F\| after Newton step 2 | 1e-22 | 1e-28 to 1e-20 (the bar) |
| dDelta of Newton step 1 | +3e-12 | 3e-13 to 3e-11 |
| factor seconds | 15500 s | 12500 to 19500 |
| peak memory (max RSS) | 4.9 GB | 4.0 to 6.5 |
| steps | 7 | 6 to 9 |
| seconds per step | 205 s | 160 to 280 |
| compare steps | 4 | 3 to 6 |
| whole run | 23500 s | 18500 to 31000 |
| lam | 7.01 | 6.99 to 7.03 |
| lam(after) - lam(before) | -1e-10 | magnitude 1e-12 to 1e-8, sign uncertain |

## Revised 2026-12-13 01:57 UTC, before the run (the table above stays as the first forecast, to be scored too)

Plan count: a probe of rii.py's own plan on the states (`plan_count.py`: it runs the chart check and prints the sum of segment steps) gives 7217 steps for p5y, against 4583 for nh3110r (which reproduces job 5's 4583). t5's 4922 for p5y is a different count (his stored 3226 here against his 2103). Per step costs of job 5 (3.14 s of factor, 0.40 s of Newton, 189 s per iteration at 4583 steps) scale to 7217: factor 22700 s, Newton step 2900 s, iteration 300 s, 6.4 to 7.4 GB (job 3: 1.03 MB per plan step at M 320; job 5: 0.89).

| quantity | revised forecast | range |
|---|---|---|
| Newton step seconds (each) | 2900 s | 2300 to 4200 |
| factor seconds | 22700 s | 18000 to 29000 |
| peak memory (max RSS) | 6.8 GB | 5.5 to 8.5 |
| seconds per step | 300 s | 230 to 420 |
| compare steps | 4 | 3 to 6 |
| whole run | 32000 s | 26000 to 42000 |
