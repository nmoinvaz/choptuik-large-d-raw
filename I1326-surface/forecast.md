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

## 4. Part A: rates at D = 2,000 (12-23 06:19 UTC)
Forecast: 1 to 3 h. Real rate 1.99973 +- 0.0001 (t5's; refuted outside 1.9996 to 1.9999). Signs at 3.4, 6.7, 11.1 all the
same as at 2.3 (mine: no further real zero, as at D = 1,291).
t5's score after the run (hc): a miss by 1.2 times its sharper bar, 8.7e-12 from its forecast +- 7e-12 (a spread over fits).

## 5. Part B: harmonics above 13 at D = 2,000 (12-23 06:23 UTC)
t5: harmonic 15 moves Delta by less than 3e-13, 17 by less than 5e-14.
Mine: 15 by 1e-14 to 5e-14 (2.3e-14 at D = 1,291), 17 by less than 5e-15, 19 by less than 1e-17, the 48 samples alone by
less than 1e-17. So the 8.7e-12 is the extrapolation, not the harmonics. Time: 6 to 10 h; memory under 4 GB.
Score at 12-23 07:53 UTC: A held. 93 min; real rate 1.99973437 (double-double), inside 1.99973 +- 0.0001; the three signs above are all +1, as at 2.3.
Pilot at 08:07 UTC (B_tail/pilot.log): residual 20 s, qq Jacobian 788 s, peak private 13.05 GB (my 4 GB missed). Release forecast: 6 h to h17, up to 9 h with h19.
Score at 12-23 13:19 UTC (B_tail/tail_summary.txt): all held for what ran. 48 samples alone +6.7e-19; 15 +2.45e-14 (both
limits); 17 -1.10e-15 (both limits); 19 stopped on t5's order, so its limit is not tested. 5.2 h to h17 (mine 6 h).

## 6. Part C: harmonics above 13 at D 300 to 896 (12-23 13:22 UTC)
t5: at D 360 harmonic 15 moves Delta by 1e-12 to 8e-11, and 17 by less than 15.
Mine:

| D | h15 change | h17 change | time, h |
|---|---|---|---|
| 360 | 2e-12 to 2e-11 | 2e-13 to 5e-12 | 1.1 |
| 519 | 3e-13 to 5e-12 | below 1e-12 | 1.6 |
| 300 | 5e-13 to 5e-12 | below 2e-12 | 1.6 |
| 747 | below 1e-13 | below 1e-14 | 2.2 |
| 896 | below 1e-13 | below 1e-14 | 2.5 |

48 samples alone: below 1e-14 at every D. 19 will be needed (17 above 1e-14) at D 360, 300 and 519, about 0.6 h each.
The moved start returns to the same Delta within 1e-20 (1.1 h). Total 12 h with the 19s, under the 14 h cap; memory
under 13 GB. Times from D 2,000's (qq Jacobian 721 s at M 48) scaled by win2's M 32 Jacobian times (38 to 57 s).
