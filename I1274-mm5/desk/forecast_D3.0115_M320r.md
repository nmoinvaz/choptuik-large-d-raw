> SUPERSEDED 2026-12-13 03:16 UTC: t5's order of 03:10 UTC replaced this job (rii.py `--check_only --newton 3`) by pilot.py `--replan --replan_all` runs, forecast in I1153-mm5/seeds/. Kept as written; not run, so not scored.
# Forecast, D 3.0115, M 320 (nh3115r), job 8, `--check_only --newton 3 --save` (written 2026-12-13 01:57 UTC, before the main run; lane A, 10 threads)

Order and bars as job 7 (D 3.01125). Check |F| 2.237e-09 on the own plan (D3.0115_M320r/check.log), control 1.696e-04.
Basis: plan steps (plan_count.py): own 4155, stored 2367 (ratio 1.76). Newton step: 0.33 to 0.38 s per plan step at 10 threads (job 5). |F| path by job 5's law: 2.237e-09 -> 4.9e-17 -> 5e-32, which is below the floor (job 5's step 3 ended at 1.1e-27), so step 2 should end at the floor, about 1e-27, and step 3 should cut by less than 10x: the order says that stops the job and I report it, as an expected outcome, not a failure of the bar (the last |F| is below 1e-25). dDelta of step 1 by job 5's ratio (1.9e-4 per unit |F|): 4e-13.

| quantity | forecast | range |
|---|---|---|
| Newton step seconds (each) | 1500 s | 1150 to 2300 |
| \|F\| after steps 1, 2, 3 | 5e-17, 1e-27, 1e-27 | step 1 1e-18 to 1e-15; step 2 1e-28 to 1e-25; step 3 within 10x of step 2 (floor) |
| dDelta of step 1 | +4e-13 | 4e-14 to 4e-12 |
| whole run | 4700 s | 3600 to 7000 |
| peak memory (max RSS) | 3.8 GB | 2.8 to 5.5 |
