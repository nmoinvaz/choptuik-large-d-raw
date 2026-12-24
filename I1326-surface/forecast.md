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

## 7. Part C control, h13 only (2026-12-23 19:28 UTC)

The coordinator cut the control after h13, with the bar at 1e-15 from the unmoved h13 value at D 360.
The first try (--settle 1, 10 inner steps at most) ended its settle solve at |F| 7.6e-23 after 1051 s.
Restarted with --it_in 30 (34 settle steps at most).

Forecast: settle converges or reaches its floor in 13-25 steps (25-45 min); h13 then releases in 35-50 min;
Delta agrees with the unmoved h13 value within 1e-20. Total 60-95 min.

### Scores of 6 and 7 (2026-12-23 20:30 UTC)

| D | h15 change | forecast | h17 change | forecast | minutes | forecast |
|---|---|---|---|---|---|---|
| 360 | 1.12e-13 | 2e-12 to 2e-11: missed low (t5's 1e-12 to 8e-11 too) | 8.4e-15 | 2e-13 to 5e-12: missed low | 90 | 66: missed |
| 519 | 2.2e-14 | 3e-13 to 5e-12: missed low | 4.1e-15 | below 1e-12: held | 130, about 25 suspended | 96: missed |

48 samples alone below 1e-14: held (1.0e-16, -5.4e-18). 19 needed at D 360: missed, not needed at D 360 or 519.
h17 below h15: held at both. D 300, 747, 896 did not run to the end.

Section 7: the --settle 1 --it_in 30 run did not converge (stopped by hand, it crept). The undamped settle took 13 steps
and h13 released 8 min later: Delta within 9.8e-28 of the unmoved value (forecast within 1e-20: held).

## 8. Part C after the disk stop: D 300 from its saved step, then D 747 (2026-12-23 21:23 UTC)

D 360 and 519 came in below section 6, so the changes are lowered.

| D | h15 change | h17 change | minutes |
|---|---|---|---|
| 300 | 3e-14 to 1e-12 | 5e-15 to 1e-13, below h15's | 80 to 120 |
| 747 | 1e-16 to 5e-15 | below 2e-15 | 110 to 160 |

Both end with final |F| below 1e-30. No 19 at D 747.

### Score of 8 (2026-12-24 02:42 UTC)

D 300: h15 2.07e-13 and h17 1.01e-14 held (h17 above 1e-14, so h19 ran); 111 min held; final |F| below 1e-30 held.
D 747: missed. h13 was not released, so nothing was to score; over 3 h 25 min against 110 to 160 min.
