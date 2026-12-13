# Forecasts for the D 3.022 jobs (written 2026-12-12 17:04 UTC, before any result of this commit f73f0013)

Both jobs: `--tilt --storage block --max_it 16 --newton 1 --compare`, sigma for job 1 by the order's rule (ln lam linear in
ln(D - 3) through the D 3.035 lam 6.7475864333724909 and 6.33172916370150 at D 3.044375) = 7.6418; job 2 takes job 1's lam.
Basis: the D 3.035 block run (`main/rii_m320_block`: factor 21,620 s, 9 steps, 2.59 GB max resident set) and the three
gamma values in post 7654797085; the 3.5e-14 inward |F| is the order's number for D 3.0202, M 384.

## Chart checks (before the main runs)

| quantity | job 1 (M 384) forecast | job 2 (M 320) forecast |
|---|---|---|
| `|F|` on the chart before the Newton step | 3e-14 (1e-14 to 1e-13) | 3e-14 (1e-14 to 1e-13) |
| `|F|` after one Newton step | 1e-22 (1e-26 to 1e-20) | 1e-22 (1e-26 to 1e-20) |
| `--mutate=chart` control (h, h' x 1.01), no Newton | 1e-8 (1e-9 to 1e-6), above 1e-10 | same |

## Main runs

| quantity | job 1 (M 384) | job 2 (M 320) |
|---|---|---|
| factor seconds | 41,500 (30,000 to 65,000): 21,620 s x (384/320)^3.57, the exponent from 825 s at M' 128 to 21,620 s at M 320 | 22,000 (15,000 to 35,000), the plan is another |
| peak memory (max resident set) | 3.7 GB (3.0 to 5.0): 2.59 GB x (384/320)^2 | 2.6 GB (2.2 to 3.5) |
| lam | 7.57 (7.45 to 7.70): the exponent 0.272, 0.265 on the last two intervals falls by 0.0067 per 0.118 in ln(D - 3) | within 1e-5 of job 1 (1e-9 to 1e-3) |
| \|lam - sigma\| | 0.07 (0.0 to 0.2) | |
| steps (tol 1e-13) | 11 (9 to 16): the asymptotic shrink per step grows with the distance, 0.03 at 0.048 | 11 (9 to 16) |
| max abs M(lam)x / max abs x | 5e-15 (1e-15 to 3e-14): fails the bar 1e-15 at tol 1e-13 as at D 3.035 | same |
| lam(after) - lam(before Newton), the compare row | 1e-11 (1e-14 to 1e-9) | 1e-11 (1e-14 to 1e-9) |
| total wall | 12.8 h (9.5 to 19) | 6.7 h (4.5 to 10) |

## Amendments, 2026-12-12 17:33 UTC, before any Newton result or main-run row of this commit (8259d1c4)

- Chart check, job 1, scored on the first read: `|F|` 4.111e-12 against the forecast 3e-14 (1e-14 to 1e-13), missed high by 140 x;
  the stored plan gives the same 4.111e-12. The coordinator's table row for the state records 1.8e-13 on its own outward layout,
  so the bars for this state are: the control fires (above 1e-10) and the Newton step ends below 1e-20.
- Main flags now add `--tol 1e-15` (the coordinator's order). With it the last step's change must be at most 7.6e-15 and the
  correction at most 1e-15, so the steps become 13 (10 to 16) and the residual 3e-16 (5e-17 to 2e-15); the forecast
  residual 5e-15 above was for tol 1e-13 and is void. Factor, memory and lam forecasts stand.
- The main run starts with the Newton step (the check's own computation), so the check is not run separately: its numbers are the
  main run's first rows, and the run is killed if the step does not end below 1e-20 or cuts the |F| by less than 10 x.
- Newton step seconds, not forecast before: 30 min at M 384 had not finished, so 45 min (30 to 90) for job 1.

## Amendments for job 2 (M 320), 2026-12-13 09:43 UTC, written after job 1's result and before any row of job 2

Job 1 finished (lam 7.5678930290548723581, factor 48,453 s, 11 steps; scored in its post). Job 2 runs with sigma = that lam,
`--newton 2 --compare --save --tol 1e-15 --max_it 16`, commit 8259d1c4.

| quantity | job 2 forecast |
|---|---|
| `|F|` on the chart, before the Newton steps | 3e-12 (1e-13 to 1e-11): job 1's 4.1e-12 at M 384 |
| Newton seconds per step | 2,700 (1,800 to 4,500): 5,231 s x (320/384)^3.57 |
| `|F|` after step 1, after step 2 | 1e-19 (1e-21 to 1e-17), below 1e-24 |
| factor seconds | 25,000 (18,000 to 40,000): 48,453 s x (320/384)^3.57 is 25,300 s |
| max resident set | 2.9 GB (2.3 to 3.6) |
| lam | 7.567893 within 1e-5 of job 1 (1e-9 to 1e-3) |
| steps (tol 1e-15) | 8 (6 to 12): sigma lies near lam, job 1 took 11 from 0.064 away |
| max abs M(lam)x / max abs x | 1e-20 (1e-22 to 1e-17), below the bar 1e-15 |
| lam(after) - lam(before Newton), compare row | 1e-13 (1e-15 to 1e-11): job 1's was 1.04e-13 |
| total wall | 9.0 h (6.5 to 13) |


## Scoring of job 1 (D 3.022 M 384, scored 2026-12-13 09:43 UTC, from `d3022_m384/rii_m384_block` and its `.log`)

| quantity | forecast (range) | measured | verdict |
|---|---|---|---|
| chart `|F|` before the Newton step | 3e-14 (1e-14 to 1e-13) | 4.111e-12 | missed high |
| `|F|` after the Newton step | 1e-22 (1e-26 to 1e-20) | 1.730e-19 | missed high |
| control `|F|` | 1e-8 (1e-9 to 1e-6) | 2.169e-07 | in range |
| Newton seconds | 2,700 (1,800 to 5,400; the amendment) | 5,231 | in range at its top, 1.9 x the central value |
| factor seconds | 41,500 (30,000 to 65,000) | 48453 | in range, 17% over |
| max resident set | 3.7 GB (3.0 to 5.0) | 5.25 GB; peak footprint 3.81 GB | max RSS missed high by 0.25 GB, footprint in range |
| lam | 7.57 (7.45 to 7.70) | 7.567893029054872 | in range |
| abs(lam - sigma) | 0.07 (0.0 to 0.2) | 0.0739 | in range |
| steps (tol 1e-15) | 13 (10 to 16) | 11 | in range, low |
| max abs M(lam)x / max abs x | 3e-16 (5e-17 to 2e-15) | 1.268e-20 | missed low (better), passes the bar 1e-15 |
| lam(after) - lam(before Newton) | 1e-11 (1e-14 to 1e-9) | -1.039e-13 | in range |
| total wall | 12.8 h (9.5 to 19) | 58126 s = 16.1 h | in range, high side |

The late steps shrink the change by about 0.043 each (ratios 0.0436, 0.0435, 0.0434), so the correction passed 1e-15
at step 9 and the change (at most 7.6e-15) only at step 11, and the residual ended at 1.3e-20. The exponent d ln gamma / d ln(D - 3) from D 3.035 to D 3.022 is 0.2471
against the 0.248 used in the lam forecast.


## Scoring of job 2 (D 3.022 M 320 `mq_D3.0220_M320`, scored 2026-12-13 18:16 UTC, from `d3022_m320/rii_m320_block` and its `.log`)

| quantity | forecast (range) | measured | verdict |
|---|---|---|---|
| chart `|F|` before the Newton steps | 3e-12 (1e-13 to 1e-11) | 1.758e-16 | missed low (better): this state is solved to the chart |
| control `|F|` | as job 1 (1e-9 to 1e-6) | 1.283e-06 | just above the range's top, fires |
| `|F|` after step 1, after step 2 | 1e-19 (1e-21 to 1e-17), below 1e-24 | 2.110e-26, 8.955e-28 | step 1 missed low (better), step 2 in the bound |
| Newton seconds per step | 2,700 (1,800 to 4,500) | 3323, 3312 | in range |
| factor seconds | 25,000 (18,000 to 40,000) | 23268 | in range |
| max resident set | 2.9 GB (2.3 to 3.6) | 3.55 GB; peak footprint 2.63 GB | in range, at the top |
| lam | 7.567893, within 1e-5 of job 1 (1e-9 to 1e-3) | 7.5678925146707816, -5.144e-07 from job 1 | in range |
| steps (tol 1e-15) | 8 (6 to 12) | 3 | missed low: sigma was 5.1e-07 from lam, and the change fell 1.0e+06 x, then 2.3e+07 x |
| max abs M(lam)x / max abs x | 1e-20 (1e-22 to 1e-17) | 2.685e-30 | missed low (better) |
| lam(after) - lam(before Newton) | 1e-13 (1e-15 to 1e-11) | -2.652e-20 | missed low: the first step moved Delta by 2.5e-21 |
| total wall | 9.0 h (6.5 to 13) | 30720 s = 8.5 h | in range |
