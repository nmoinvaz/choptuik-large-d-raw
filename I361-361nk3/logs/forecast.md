# forecast.md (#361: a certificate for the third echoing solution at D = infinity)

Start of the task: 2026-12-25 19:29 UTC. Cap 10 h.

## F1 (2026-12-25 19:51 UTC): pilot of the sharp center, nk_point Newton at 192 bits, block (70, 45), 3 iterates

Forecast: about 90 s an iterate, |F| falls from about 2e-12 by at least 10 times a step, peak under 1.5 GB.

## F2 (2026-12-25 19:58 UTC): nk_second.py verify --dd, rho 1/56, block (60, 31, 30), n = 3844, unpolished center

Forecast: 12 min, peak 2.5 GB. block class under 1 (leave about 0.5); win_Y and win_c above 1e3 (v at j = 60 is near 1e14 in the float probe);
farj and farm under 1; the radii polynomial fails.
Score F1: first iterate 239 s against 90 s forecast (slower).

Score F1: three iterates in 853 s (forecast 270 s); |F| 1.9e-12 -> 6.2e-15 -> 6.4e-17, peak 1.5 GB. Contraction held; time missed by 3 times.

## F3 (2026-12-25 20:06 UTC): the sharp center, the same run from pilot.json to |F| below 1e-42, at most 15 iterates

Forecast: |F| falls about 100 times an iterate, 14 iterates, 55 minutes, peak 1.6 GB.
Score F2 (partial): peak 2.3 GB; the refinement stalls, largest column of I - A DF 7.9e3, then 2.6e4: missed (forecast: block class under 1).

Score F2 (complete, 20:29 UTC): 1851 s (forecast 12 min: missed; the window path sums took 25 min), peak 2.3 GB (forecast 2.5: met).
block 26156 (forecast under 1: missed, the refinement stalls), win_Y 5.6e13 and win_c 3.2e13 (forecast above 1e3: met), farj 0.53 and 0.46,
farm 0.49 and 0.74 (forecast under 1: met), radii polynomial fails (met).

## F4 (2026-12-25 20:29 UTC): third_361_run.py inverse at rho 1/56, block (60, 31, 30), n = 3844

Forecast: largest column of I - A DF below 1e-6 within 3 steps, 8 min, peak 1.5 GB.

Score F3: stopped by me after 5 iterates (1368 s): |F| 5.0e-18, 3.6e-19, 6.8e-20, 2.0e-20, 5.9e-21, a factor 3.4 a step at the end
(forecast 100: missed). The block (70, 45) is too small for the outer iteration.

## F5 (2026-12-25 20:30 UTC): the sharp center at block (100, 61), from pilot.json

Forecast: |F| falls more than 30 times a step after the second; below 1e-36 within 14 iterates and 75 minutes; peak 3 GB.
Stop rule: if the factor is under 10 at iterate 4, stop and enlarge the block or change the method.

Score F4: ok. 425 s (forecast 8 min: met), 3 steps (met), largest column 6.7e-7 (met), peak 2.8 GB (forecast 1.5: missed). |A| 5.17e17.

## F6 (2026-12-25 20:36 UTC): float v profiles of the block inverse, blocks (110, 25, 24) and (50, 61, 60), rho 1/56 and 1/64

Forecast: 25 minutes, peak 4 GB; v falls below 10 by j = 100 and by |mu| = 55 at rho 1/56.

Score F6: 872 s (forecast 25 min: met), peak 4.0 GB (met). v < 10 from j = 95 at rho 1/56 (forecast 100: met). |mu| = 55: not decided, the
block (50, 61, 60) is inflated at high |mu| (720 at j 0, |mu| 31, against 1.9 elsewhere).

## F7 (2026-12-25 20:52 UTC): float profiles at (50, 41, 40) and (80, 51, 50), rho 1/56

Forecast: 15 minutes, peak 6.5 GB; (80, 51, 50) has v under 100 at |mu| = 51.

Score F7: 605 s (forecast 15 min: met), peak 5.2 GB (met); (80, 51, 50) has v 1.2 to 3.5 at |mu| = 51 (forecast under 100: met). The
J = 50 blocks are inflated at high |mu| by the cut in j.

## F8 (2026-12-25 21:02 UTC): second_forecast_361.py, rho 1/56, merged v of (110, 25, 24) and (80, 51, 50), fill 2, Mw 300

Forecast: under 3 minutes a block. win_Y and win_c under 1 at (100, 51, 50) and not at (90, 41, 40).

Score F8: 3.4 to 3.8 min a block (forecast 3: near). (100, 51, 50) fails at the |mu| edge (win_c 1.9e8; forecast under 1: missed),
(100, 81, 80) 212, (100, 101, 100) 7.9. Past the block in j the windows are under 1 at J = 100.

## F9 (2026-12-25 21:14 UTC): rho 1/64: profile (80, 51, 50), then the forecast at (100, 81, 80) and (100, 101, 100)

Forecast: 20 minutes; at (100, 101, 100) every class below 1; at (100, 81, 80) win_c between 1 and 10.

Score F9: 13 min (forecast 20: met). (100, 101, 100) at rho 1/64 fails at j = 101 (79), v(100) being 250 there: missed (forecast: every
class below 1). And F8 and F9 are wrong at high |mu|: second_forecast_361.py forms Z by FFT, whose noise times v 1e17 gave column
(0, 112) 7.89; direct sums give 0.70.

## F10 (2026-12-25 21:33 UTC): col.py, rho 1/56, every window column just past the block, direct products

Forecast: under 3 min a block; (100, 101, 100) has its largest column between 0.95 and 1.1 (the column (0, 102) is 1.007), (100, 91, 90) above 5.

Score F10: 1.5 to 1.7 min a block (forecast 3: met). (100, 101, 100): largest 1.007, forecast 0.95 to 1.1 (met). (100, 91, 90): 2.5,
forecast above 5 (missed, lower).

## F11 (2026-12-25 21:37 UTC): col.py at (101, 103, 102) with the far classes at Mw 1000

Forecast: under 6 min; every window column under 0.9, every far class under 0.9.

## Target for the sharp center (2026-12-25 21:38 UTC)

Y0 is about the center's distance to the solution (the Newton step under the certificate's A). The radii polynomial needs
Y0 < (1 - Z)^2 / (4 |A| K) = 0.029 / (4 x 5e17 x 1850) = 8e-24 at Z = 0.83. So the sharpen run's block step has to reach about
1e-23. verify --keep refines a kept A by A + R A only, which needs |I - A DF| < 1: after a center move d that is about
|A| x 10 x d, so an inverse made before a move larger than about 1e-19 cannot be reused.

Score F11: 414 s (forecast 6 min: a little over). Far classes 0.457 to 0.744 (met). Window: c (0, -104) 0.9986, Y (102, -1) 0.918
(forecast under 0.9: missed).

## F12 (2026-12-25 21:45 UTC): the same scan with kappa (5, 6, 16)

Forecast: 7 min; c (0, -104) near 0.8, Y (102, -1) unchanged near 0.92, farm_Y near 0.73.

Score F12: 413 s (met); c (0, -104) 0.815 (met), Y (102, -1) 0.918 (met), farm_Y 0.714 (met).

## F13 (2026-12-25 21:52 UTC): float profile (101, 25, 24) at rho 1/56, then column (102, -1) with its v

Forecast: 4 min, peak 2 GB; v on row 101 at most 1.5, and the column 0.75 to 0.85.

Score F13: 182 s (met), peak 3.4 GB (forecast 2: missed). v on row 101 is 1.8 to 2.1 (forecast at most 1.5: missed); column (102, -1)
is 0.896 (forecast 0.75 to 0.85: missed).

## F14 (2026-12-25 21:59 UTC): the driver end to end on the first solution, which closes, at rho 5/128, block (60, 51, 50)

conv.py from the stored zero, nk_point.py at (60, 51), then third_361_run.py sharpen is not needed: centre, inverse, verify,
wshift, ainv. Forecast: conv and nk_point under 10 min; inverse 10 min, verify 15 min, peak under 5 GB; CLOSES with Z near
0.72 and Delta 1.64389374512; wshift and ainv exit 1.

Score F14 (first try): conv and nk_point 4 min (met), inverse 3 min at (50, 41, 40), block chosen smaller for the 0.5 GB file limit,
verify 10 min. It did not close: Z 0.801, Y0 6.0e-12 from the center nk_point's .json holds (forecast CLOSES: missed). norefine
exits 0 on this solution, whose float64 inverse is already at 2.6e-8. Second try: the center from the driver's sharpen.

Score F14 (second try, sharpened): the same Y0 6.0e-12, so precision was not the cause. The center's box was (61 rows, |mu| 51).

## F15 (2026-12-25 22:42 UTC): the first solution with the box of the run that closed, Jc 70, Mc 91, block (50, 41, 40)

Forecast: 35 min; Y0 under 1e-13 and CLOSES, Delta 1.64389374512; shift exits 1 with Y0 above 1; inverse exits 1 with Z above 1.

Score F5: 8710 s. |F| 3.8e-28 and block step 9.9e-23 at iterate 13 (forecast below 1e-36: missed; the rate was 3 to 12 a step, not 30).

## F16 (2026-12-25 22:55 UTC): driver centre at rho 1/56 from sharp.exact.json, then the residual by region

Forecast: 15 min; |F_c| beyond the box dominates, below 1e-24.

Score F16: centre 281 s, split 124 s (forecast 15 min: met). Beyond the box in harmonics F_Y 1.05e-25, F_c 9.1e-27 (forecast F_c
dominates below 1e-24: below 1e-24 yes, F_Y is the larger: half met).

## F17 (2026-12-25 23:02 UTC): the forecast with the tracked scripts on the sharp center, grid 2^-128

v_profile_361.py at (101, 25, 24) and (80, 51, 50), merge_v_361.py, third_361_columns.py at (101, 103, 102) and the control
(100, 81, 80), kappa (5, 6, 16). Forecast: 40 min; Z 0.90 to 0.92 and exit 0; the control exit 1 with win_c near 200.

Score F14/F15 so far: the box was the cause. With Jc 70, Mc 91: CLOSES, Y0 7.3e-15 (forecast under 1e-13: met), Delta
1.6438937451254; shift exits 1 with Y0 1.8e-3 (forecast above 1: missed, it is the value of A_all_second.md section 9).
Score F17: 29 min (forecast 40: met). Z 0.8958, exit 0 (forecast 0.90 to 0.92: near); control exit 1, win_c 147 (forecast near 200: near).

## F18 (2026-12-25 23:32 UTC): driver inverse and verify at (60, 31, 30) on the sharp center, for Y0 and the rounding part

Forecast: 45 min, peak under 3 GB; exit 1 (window classes above 1e10); Y0 below 3e-24; rounding part of the block class below 0.02.

Score F18: inverse 572 s, verify 2149 s (forecast 45 min: met), peak 2.9 GB (met), rounding part 8.9e-3 (forecast below 0.02: met),
exit 1 (met). Y0 8.6e-23 (forecast below 3e-24: missed). y0est.py reproduces it (8.5743e-23) and puts it in the Y block rows near
j 25, mu 1: the distance to the solution, as the last sharpen step (9.9e-23) said.

## F19 (2026-12-26 00:20 UTC): sharpen 4 more iterates from sharp.json, block (100, 61)

Forecast: 40 min; Y0 of block (101, 103, 102) below 3e-24 (a factor 27, from a rate of 3 or more an iterate).

Score F19: 1873 s (forecast 40 min: met). Y0 4.0e-23 (forecast below 3e-24: missed). |F| fell to 3.8e-30 but the block step stayed
near 1e-23: nk_point.cut_exponential cuts the series for c at 1e-38, and the block rows hold F near 1e-40.

## F20 (2026-12-26 00:58 UTC): sharpen 4 more iterates from sharp2.json with --series=1e-55

Forecast: 35 min; the block step falls below 1e-26 and Y0 of block (101, 103, 102) below 3e-24.

Score F20: stopped after 1 iterate (486 s) by Claude Code's low-memory guard, with other sessions' jobs holding about 16 GB; not
saved. 

## F21 (2026-12-26 01:14 UTC): the same from sharp2.json at block (70, 45), for memory (1.5 GB against 4.8), 3 iterates

Forecast: 20 min, peak under 2 GB; Y0 of block (101, 103, 102) below 3e-24.

Score F21: 628 s plus centre and split (forecast 20 min: met), peak 1.5 GB (met). Block step 3.6e-23, 2.6e-27, 6.2e-28; Y0 of
block (101, 103, 102) 1.7e-25 (forecast below 3e-24: met).

## F22 (2026-12-26 01:28 UTC): the final center: split, check with both mutations, columns again

Forecast: 20 min, peak under 2 GB; check exits 0, 1, 1; Z 0.8958 again.

Score F22: split, check, centre and columns about 8 min (forecast 20: met). Check exits 0, 1, 1 (met); Z 0.8958 (met); |d omega| 9.6e-31.

## F23 (2026-12-26 01:34 UTC): the driver's verify --probe=8 on the first solution, block (50, 41, 40)

Forecast: 25 min, peak under 3 GB; CLOSES, probe passes, exit 0.

Score F23: inverse 143 s and verify 548 s, about 12 min (forecast 25: met), peak 2.34 GB (met); CLOSES, probe passes, exit 0 (met).

## F24 (2026-12-26 01:54 UTC): the in-place solve, old against new, and the peaks (t5's second task)

Forecast: (56,60,31) records and A, Al equal bit for bit old against new; (60,31,30) new equals logs/ver_third60.json; the first
solution equals first/probe.json and both controls exit 1. Peak of (101,103,102) under 30 GB for inverse and verify. Chains about
70 min each, peak under 4 GB each.

Score F24 (first half): (56,60,31) equal bit for bit (A, Al, record), (60,31,30) equals ver_third60.json (met). Chain of two new
blocks took 53 min (forecast 70: met).

## F25 (2026-12-26 02:48 UTC): memory at (70,51,50), n 7314, through the harness

Forecast: 40 min, peak commit under 6.5 GB; inverse converges.

Score F24: all three comparisons equal, both controls exit 1 (met); peaks at (101,103,102) under 34 GB, but the n^2 fit gives
30.4 GB for inverse against the forecast's "under 30" (missed by 0.4).
Score F25: 3205 s (forecast 40 min: missed, 53 min), peak commit 5.23 GB (under 6.5: met), inverse converges (met).
