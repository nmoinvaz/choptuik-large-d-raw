# Forecast, D 3.01125 M 320 (nh31125r), pilot.py 59e8fc156 `--replan --replan_all --tol_step 1e-32 --hmax 0.05 --it_max 8 --tol 1e-26 --floor_cut 10 --threads 10`, tag nh31125f (written 2026-12-13 03:16 UTC, before the run; lane A after rii job 4)

Plan-only run (`chk_nh31125r/chk.log`, 2 threads): every segment replanned, steps per segment [3, 4, 9, 17, 37, 91, 1804, 65, 40, ...] -> [5, 10, 20, 43, 102, 362, 2058, 86, 78, 66, 63, 61, 91, 101, 117, 147, 201, 338, 335, 335] (2569 -> 4619; the rii layout's own plan is 4616); tilted segment 1804 -> 2058; state 0 |F| 8.43e-07, Delta 2.0841496731755451. The cross-check on nh3110r_D3.0110_M320.npz passed first: (2531 -> 4584) and state 0 |F| 6.40e-07.
Newton path by the D 3.011 run of rii job 5 (same state kind, newton_mixed, 8 threads, 4583 steps): |F| 6.399e-07 -> 3.955e-12 -> 3.456e-22 -> 1.125e-27 (the floor), dDelta +1.227e-10, -3.394e-15, +4.8e-25, calls of 2032, 1750, 1808 s, max RSS 4.08 GB. Rule: |F|1 = 9.6 |F|0^2, |F|2 = 22.5 |F|1^2, floor about 1e-27; dDelta1 = 1.9e-4 |F|0. The pilot's call is newton_solve (f64 Jacobian, block storage, double-double residual, Armijo search), the same linear algebra; 10 threads against 8 take about 0.85 of the time (factor 2.79 against 3.14 s per plan step).

| quantity | forecast | range |
|---|---|---|
| calls | 3, then reason tol (|F| < 1e-26 before call 4) | 3 to 4 |
| |F| after calls 1, 2, 3 | 6.8e-12, 1.0e-21, 1e-27 | call 1 1e-13 to 1e-10; call 2 1e-24 to 1e-19; call 3 5e-28 to 1e-26 |
| dDelta of calls 1, 2, 3 | +1.6e-10, -6e-15, +5e-25 | call 1 2e-11 to 1e-9 |
| final Delta | 2.0841496731755451 + 1.6e-10 = 2.08414967334 | 2.0841496732 to 2.0841496735 |
| seconds per call | 1650 s | 1300 to 2400 |
| whole run | 5050 s (start 03:52, end about 05:16) | 3900 to 7500 |
| peak memory (max RSS) | 4.2 GB | 3.2 to 6.0 |
| converged (|F| below 1e-26, reason tol) | yes | a floor above 1e-26 would stop it with reason floor_cut after call 3 |
