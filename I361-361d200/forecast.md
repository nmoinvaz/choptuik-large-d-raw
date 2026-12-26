# Forecasts and scores (times UTC, 2026-12-25 unless said)

## F1: centre on [21/5000, 1/198], degree 11, JC 100 (started 19:41)
Written 20:20, late: the run was already going. Forecast: done by 21:45 (about 10 min a node, 12 nodes), Newton
converges at every node.
Score:

## F2: pilot_Z2.py, the near column (J+1, 1) at e = 1/198, J = 78 and 84 (started about 20:14)
Forecast: done by 20:35. Z with the absolute-value tail about 0.955 at J = 78 and 0.92 at J = 84 (from 1.053 at
J = 66 and the law K (1/(2J+1) + e)).
Score: done 20:26. Z_abs 0.909 at J = 78 and 0.856 at J = 84 (logs/pilot_Z2.log): the law was too high by 0.05 and 0.06,
on the safe side.

## F3: three old intervals with nk_box_second_wide.py (written 20:42, lane B, started 20:29)
rerun_r2b ([13/10000, 151/106250], J 60, PD 9): done by 21:20; closes; Z and Y0 equal the old record's to 1e-6 relative
except the parts that hold d (M and tau fall).  rerun_r6 (top, J 66, PD 11): done by 22:30; closes, Z 0.9663 - 0.0009
(old interpolation part) + about 0.0004.  rerun_r4 (J 66, PD 9): done by 23:20; closes.
Score: r2b closes: Z 0.743881 (old 0.744217), Y0 and every part without d equal to 1e-8 relative
(3288 s). r6 closes: Z 0.965684 (old 0.966266), as forecast; 5183 s, done 22:51, 21 min late. r4 not yet run.

## F4: the interval with e = 0.0046 (written 22:36): k = 2 of 5 on [21/5000, 1/198], J 74, J_w 186, rdisc 1/250, PD 7,
rho'/rho 11/10, KDEG 8. Forecast: closes; Z about 0.93 at the near column (75, 1) from tail 0.29 and block 0.63;
Y0 about 4e-14; Z2 about 3.7e10; (1 - Z)^2 / (2 Z2 Y0) about 1.7; 80 min on a loaded machine, peak 3.3 GB.
Score:

## F5: the top interval, k = 4 of 5, which holds e = 1/198 (written 23:12): J 80, J_w 186, rdisc 1/250, PD 7, KDEG 10,
lane A, beside F4. Forecast: closes; Z about 0.90; Y0 about 5.5e-14; Z2 about 4.2e10;
(1 - Z)^2 / (2 Z2 Y0) about 2; done by 01:00, peak 3.6 GB.
Score:
Score of F4: done 00:19, 5286 s, peak 4.29 GB; does NOT close: block columns 1.126 at (22, 1), from A_B of degree 3
on an interval of half-width 8.5e-5.  Beside the block 0.9148 (forecast 0.93), Y0 3.3e-14, Z2 3.4e10.
Score of F5: stopped at 00:20 by me in its near columns; the same degree 3 would have failed.

## F6: [21/5000, 1/198] in three intervals with --pa=7 (written 00:40). k = 0, 1, 2 of 3, J 72, 76, 80, J_w 176, 182,
186, rdisc 1/250, PD 8, KDEG 10, rho'/rho 11/10. Forecast: all close; Z about 0.92, 0.90, 0.89, all from a column
beside the block; Y0 about 4e-14; k = 2 done by 02:10, k = 1 by 02:50, k = 0 by 04:00; peak under 5 GB.
Score:
Score of F6, k = 1 (holds e = 0.0046): done 01:55, closes, Z 0.9036 at (77, 1), Y0 3.85e-14, Z2 3.52e10, peak 4.69 GB.
Forecast 0.90 and 02:50.

Memory: my jobs were over the 6 GB limit twice, from about 23:56 to 00:00 (7.5 GB) and from about 01:15 to 01:55 (up to
about 9 GB: a job waiting for the lock kept 4 GB, and my first trim went to the working job instead).
Score of F6, k = 2 (holds 1/198): done 02:42 (7337 s with 35 min waiting), closes, Z 0.8973 at (81, 1), Y0 5.77e-14,
Z2 4.12e10, peak 5.15 GB.  Forecast 0.89, 4e-14 and 02:10.
Score of F6, k = 0: done 03:59, closes, Z 0.9152 at (73, 1), Y0 2.31e-14, Z2 3.01e10, peak 4.33 GB.  Forecast 0.92,
4e-14 and 04:00.
