> SUPERSEDED 2026-12-13 03:16 UTC: t5's order of 03:10 UTC replaced this job (rii.py `--check_only --newton 3`) by pilot.py `--replan --replan_all` runs, forecast in I1153-mm5/seeds/. Kept as written; not run, so not scored.
# Forecast, D 3.01125, M 320 (nh31125r), job 7, `--check_only --newton 3 --save` (written 2026-12-13 01:57 UTC, before the main run; lane A, 10 threads)

Order: t5 (hc 18:3x): Newton only, default plan own, match valley, sigma unused (`--check_only` returns before the factorization; sigma passed for the record from the interpolation between D 3.011 and D 3.015), bars: the last step ends below 1e-25, a step cutting |F| by less than 10x stops it (then report). Check |F| 8.432e-07 on the own plan (D3.01125_M320r/check.log), control 1.873e-04.
Basis: plan steps (plan_count.py): own 4616, stored 2569 (ratio 1.80), the same kind of state as nh3110r (own 4583, check 6.399e-07). Job 5's Newton steps took 2032, 1750, 1808 s on 4583 steps at 8 threads (0.38 to 0.44 s per step); at 10 threads about 0.33 to 0.38. |F| path by job 5's law (step 1: |F|1 = 9.7 |F|0^2; step 2: 22 |F|1^2; floor about 1e-27): 8.432e-07 -> 6.9e-12 -> 1.0e-21 -> 1e-27. dDelta of step 1 by job 5's ratio (1.9e-4 per unit |F|): 1.6e-10.

| quantity | forecast | range |
|---|---|---|
| Newton step seconds (each) | 1700 s | 1300 to 2500 |
| \|F\| after steps 1, 2, 3 | 7e-12, 1e-21, 1e-27 | step 1 1e-13 to 1e-10; step 3 below 1e-25 (the bar) |
| dDelta of step 1 | +1.6e-10 | 1e-11 to 1e-9 |
| whole run | 5300 s | 4000 to 7600 |
| peak memory (max RSS) | 4.0 GB | 3.0 to 6.0 |
