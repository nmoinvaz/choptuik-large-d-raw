# #1326 D = 2,000 on the Surface laptop: forecasts

Each forecast is written before its run and scored after it.

## 1. hp release build (12-23 01:31 UTC)
Forecast: 20 to 60 min at 4 cargo jobs, rustc peak under 10 GB (win2: 51 min fat, 5.9 GB, notes/SOLVER_HP.md).
Score at 03:12 UTC: missed. rustc's last crate (hpkernel, fat LTO) still running after 98 min, one core, 7.4 GB private.
Final score: missed, 107 min (01:31:33 to 03:18:35 UTC), rc 0, hpkernel avx512.

## 2. Held solve at D = 1,291, the known point (12-23 03:18 UTC)
Forecast: 4 to 12 min at 6 threads (win2: 2 min 41 s at 8); Delta = win2's 1.509092243916271245230537102121595338800 within 1e-20.
Score: held. 4 min 31 s; Delta equals win2's to all 40 digits (known_point.log, exit 0; --mutate=start exit 1).
Span it 0 start to it 4 start: 162 s here, 161 s on win2 (its "2 min 41 s"), so this laptop is as fast as win2 at this size.

## 3. The second solution at D = 2,000 (12-23 03:24 UTC)
Forecast (mine): 2 to 6 h at 6 threads (the D = 1,291 speed matches win2; ks 3,017 against 1,954). t5's: 8 to 12 h.
Delta (t5's, written before the run): 1.504464 within 2e-6, refuted outside 1.50446 to 1.50447.
Score at 12-23 06:13 UTC: VERDICT PASS in 168.1 min (summary.txt). Mine held; t5's 8 to 12 h missed (faster). Delta held: forecast - 5.4e-9, inside 2e-6 and inside 1.50446..1.50447.
