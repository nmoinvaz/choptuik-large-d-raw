# Forecast, D 3.0115 M 320 (nh3115r), pilot.py 59e8fc156, the flags of nh31125f, tag nh3115f (written 2026-12-13 03:16 UTC, before the run; lane A after nh31125f)

Plan-only run (`chk_nh3115r/chk.log`): steps per segment [3, 4, 9, 17, 37, 91, 1602, 65, ...] -> [5, 9, 18, 38, 90, 315, 1827, 85, 78, 65, 60, 55, 83, 92, 107, 134, 182, 307, 304, 304] (2367 -> 4158; the rii layout's own plan is 4155); tilted segment 1602 -> 1827; state 0 |F| 2.24e-09, Delta 2.0879698649911229.
Newton path by the rule of nh31125f's file: |F| 2.237e-09 -> 4.8e-17 -> floor (the rule gives 5e-32, below the 1e-27 floor of job 5), so call 2 should end at the floor and the solve stop by tol; a third call is only needed if call 2 ends above 1e-26. dDelta1 = 1.9e-4 |F|0 = 4.3e-13.

| quantity | forecast | range |
|---|---|---|
| calls | 2, then reason tol | 2 to 3 |
| |F| after calls 1, 2 | 4.8e-17, 1e-27 | call 1 1e-18 to 1e-15; call 2 5e-28 to 1e-26 |
| dDelta of calls 1, 2 | +4.3e-13, -1e-26 | call 1 4e-14 to 4e-12 |
| final Delta | 2.0879698649911229 + 4.3e-13 = 2.08796986499155 | 2.0879698649907 to 2.0879698649920 |
| seconds per call | 1500 s | 1200 to 2200 |
| whole run | 3100 s (start about 05:16, end about 06:08) | 2400 to 4700 |
| peak memory (max RSS) | 3.8 GB | 2.9 to 5.5 |
| converged (|F| below 1e-26, reason tol) | yes | if call 2 ends above 1e-26 a third call runs, or reason floor_cut |
