# Forecast, D 3.03, M 320 (p5y), job 2, `--match valley --plan stored`, `--newton 2 --save`, then sigma 7.0200, `--tol 1e-15 --max_it 16`, block, 8 threads (written 2026-12-13 04:05 UTC, before the run; lane B after job 5b)

Order: t5 (hc 04:04 UTC), after the check on the valley layout failed to reach the state's floor: p5y's |F| there is 2.911e-09 (`D3.03_M320_vs/check.log`; chart pilot rebuilt, plan stored, match 6), control (`--mutate=chart`) 5.012e-08, only 17x above. rii.py's own path for a state solved outward: two mixed Newton steps on that layout and plan make it a solution of the discretization the mode matrix linearizes (as job 5 did at D 3.011). Bar: |F| at most 1e-20 after the steps (or the floor rule); a pivot range above 1e6 at the factor stops the job. Replaces the out-layout version (`forecast_D3.03_M320.md`; its check 1.255e-16 and control 3.584e-08 stand in `D3.03_M320_out/`).
How it runs (so that the gate is automatic): stage 1 is rii.py `--newton 2 --save D3.03_M320_vsn/p5y_valley_newton.npz --check_only` (log `rii_newton.log`); if the last Newton |F| is above 1e-20, the job stops there with a line "Newton gate" in that log and nothing is factored; else stage 2 runs the chart check and control on the saved state (the pair that now reads against a floor) and then the main run on the saved state, `--newton 0 --match valley --plan stored`, sigma 7.0200 (`rii_block.log`). Stage 2's first |F| line is the state's reading on its own layout.
Sigma 7.0200 is the interpolation of 02:09 UTC (desk/next_sigma.py through D 3.04, 3.026, 3.02; 7.0199 with D 3.011 added); unchanged. Expected |lam - sigma| about 1e-3.

Basis: stored plan 3226 steps. Job 5's Newton steps at 8 threads on 4583 steps took 2032, 1750 and 1808 s (0.40 s per plan step), and the p5y probe of 7217 own-plan steps 2900 s (0.40): 1300 s per step here. Job 5's law (nh3110r, designed chart): |F|1 = 9.6|F|0², |F|2 = 22.5|F|1² down to the 1e-27 floor, dDelta1 = 1.9e-4|F|0, dDelta2/|F|1 = 8.6e-4; p5y is another state and chart, so the ranges are wide. The factor and the steps are the previous forecast's (3.14 s per step at 8 threads, 133 s per step, 5 steps at d about 1e-3).

| quantity | forecast | range |
|---|---|---|
| Newton 1: |F| after | 8e-17 | 1e-17 to 1e-15 |
| Newton 1: dDelta | +5.5e-13 | 1e-13 to 3e-12 |
| Newton 2: |F| after | 1e-27 | 1e-29 to 1e-22 (bar 1e-20) |
| Newton 2: dDelta | 7e-20 (either sign) | 1e-21 to 1e-17 |
| seconds per Newton step | 1300 s | 1000 to 1900 |
| pivots | 2.8e-05 .. 1e3 | max below 1e6 (the stop rule) |
| factor seconds | 10100 s | 8000 to 13500 |
| peak memory (max RSS) | 3.2 GB | 2.5 to 4.3 |
| steps | 5 | 4 to 6 |
| seconds per step | 133 s | 100 to 190 |
| whole job (stage 1 + checks + stage 2) | 13400 s | 10800 to 18500 |
| lam | 7.0200 | 7.015 to 7.025 |
| last \|dlam\| / lam | 1e-17 | 1e-21 to 1e-15 (the bar) |
| residual max\|M(lam)x\|/max\|x\| | 1e-19 | 1e-22 to 1e-15 (the bar) |

## Revision after Newton 1 (2026-12-13 05:03 UTC, before steps 2 to 5; t5's order of 05:03 UTC)

Newton 1 measured |F| 2.911e-09 -> 2.084e-12 (1441 s, dDelta -1.397e-14): the cut is 1.4e3, not the quadratic law's 3.6e7. The f64 Jacobian contracts linearly here (7.2e-4 per step), so the nh job's law (9.6|F|0^2) does not apply; forecast by the rate 7.2e-4 [3e-4, 3e-3]. If step 2 ends above 1e-20 (it will), the run continues from the saved state with single Newton steps (steps 3, 4, and 5 only if step 4 cut 10x or more and ended above 1e-20), each saved, each a rii.py run `--newton 1 --save` on the previous step's file (the first |F| of each run must equal the previous run's last: a check of the save and load). Then the chart check and control on the final state, then the factor at sigma 7.0200 (script job2b.sh).

| quantity | forecast | range |
|---|---|---|
| Newton 2: |F| after | 1.5e-15 | 6e-16 to 6e-15 |
| Newton 2: dDelta | -1e-17 | 3e-18 to 3e-17 |
| Newton 3: |F| after | 1.1e-18 | 2e-19 to 2e-17 |
| Newton 3: dDelta | -7e-21 | 1e-21 to 1e-19 |
| Newton 4: |F| after | 8e-22 | 6e-23 to 6e-20 (bar 1e-20) |
| Newton 4: dDelta | -5e-24 | 3e-25 to 3e-22 |
| steps needed | 4 | 4 to 5 |
| seconds per Newton step | 1450 s | 1300 to 1700 |
| Newton ends (UTC) | 06:16 | 06:00 to 06:40 |
| whole job (04:38 start) | 05:00 Newton 2 ends; factor ends about 09:05; job ends about 09:17 | factor start 06:00 to 06:45 |

## Newton 2 scored (2026-12-13 05:26 UTC)

Newton 2: |F| 2.084e-12 -> **6.422e-21**, dDelta -3.387e-16 (1411 s). The gate (1e-20) passes, so job2.sh goes on to the check, the control and the factor at once; job2b.sh's steps 3 to 5 are not used (it exits when job2.sh ends).

| quantity | revised forecast (05:03) | range | actual | score |
|---|---|---|---|---|
| Newton 2: \|F\| after | 1.5e-15 | 6e-16 to 6e-15 | 6.422e-21 | **miss**, 2.3e5 below the range (the first forecast's 1e-27, range 1e-29 to 1e-22, was also missed, 6e4 above its top) |
| Newton 2: dDelta | -1e-17 | 3e-18 to 3e-17 | -3.387e-16 | **miss**, 11x above the range |
| seconds per Newton step | 1450 s | 1300 to 1700 | 1411 s | hit |

Reading: the contraction of step 1 (1.4e3) was not a rate. Step 1 is 246 |F|0^2 -> |F|1 (c = |F|1/|F|0^2 = 246 against job 5's 9.6), step 2 is c = 1.5, so the f64 Jacobian is quadratic here from |F| about 1e-12 and was pre-asymptotic at 3e-9. My linear-rate reading from one step was wrong; t5's order to continue to steps 3 and 4 is moot, and the whole job ends about 50 min earlier than forecast.

## Main run scored (2026-12-13 08:39 UTC; `rii_block`, `rii_block.log`)

Result: lam 7.0198260312473628176, gamma 0.14245367271905292294, 4 steps (changes -1.739e-04, -1.008e-07, -1.044e-12, -4.104e-17; ratios 1.7e3, 9.7e4, 2.5e4), residual 5.528e-19, last |dlam|/lam 5.85e-18. Both bars (1e-15) pass. Factor 10517 s at 8 threads (ended 08:21:47, before job 6 started); the four steps ran beside job 6 (from 08:23:12) and nh3120f.

| quantity | forecast | range | actual | score |
|---|---|---|---|---|
| Newton 1: \|F\| after | 8e-17 | 1e-17 to 1e-15 | 2.084e-12 | **miss**, 2e3 above the top |
| Newton 1: dDelta | +5.5e-13 | 1e-13 to 3e-12 | -1.397e-14 | **miss**, other sign, 7x below the bottom |
| Newton 2: \|F\| after | 1e-27 | 1e-29 to 1e-22 | 6.422e-21 | **miss**, 6e4 above the top (scored at 05:26 too) |
| Newton 2: dDelta | 7e-20 | 1e-21 to 1e-17 | -3.387e-16 | **miss**, 34x above the top |
| seconds per Newton step | 1300 | 1000 to 1900 | 1441, 1411 | hit |
| pivots | 2.8e-05 .. 1e3 | max below 1e6 | 4.88e-05 .. 1.37e+08 | **miss**, the max is 1.4e5 above the point and 137x above the stop line |
| factor seconds | 10100 | 8000 to 13500 | 10517 | hit |
| peak memory (max RSS) | 3.2 GB | 2.5 to 4.3 | not recorded | not scored (the `time -l` wrapper left at the stop and measured itself) |
| steps | 5 | 4 to 6 | 4 | hit |
| seconds per step | 133 | 100 to 190 | 278, 259, 216, 221 | **miss**, 1.2 to 2x above; job 6 (8 threads) and nh3120f (10 threads) shared the 18 cores from 08:23:12, 26 threads in all |
| whole job (04:37:44 to 08:39:18) | 13400 | 10800 to 18500 | 14494 | hit |
| lam | 7.0200 | 7.015 to 7.025 | 7.0198260 | hit (sigma 1.74e-04 above lam, forecast 1e-3) |
| last \|dlam\|/lam | 1e-17 | 1e-21 to 1e-15 | 5.85e-18 | hit |
| residual | 1e-19 | 1e-22 to 1e-15 | 5.528e-19 | hit |
| steps' 10x rule (t5, 08:23) | contraction from step 2 | at least 10x per step | 1.7e3, 9.7e4, 2.5e4 | pass |

Pivot max by run and what each state carries: see the #1274 post of 2026-12-13 (`I1274-mm5/README.md` row of D 3.03).
