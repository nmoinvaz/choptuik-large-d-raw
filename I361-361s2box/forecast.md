# Forecasts (written before each run), I361 second solution box

## 2026-12-26 04:00 first centre at D = 10002 (e = 1/10000), J 90 M 41, one thread
Forecast: under 20 min, peak under 3 GB, converges to |F| below 1e-27 (the D = inf centre has 3e-30).

## 2026-12-26 04:28 the three K = 3 node centres of [0, 1/10000], two lanes, goal 1e-27
Scored first: centre_10002 took 1636 s (forecast under 20 min: wrong, 27 min), peak 1.54 GB (under 3 GB: right), floor |F| 7e-29 (right).
Forecast: about 25 min each from a start linear in e, two at a time (about 50 min in all), peak 1.6 GB each.

## 2026-12-26 05:02 the forecast runs (second_box_forecast_361.py, M2 = 61, two lanes)
Scored first: the K = 3 centres took 1217, 1220 and 827 s (forecast 25 min: right), peak 1.55 GB (right).
Forecast: under 25 min a lane, peak under 4 GB a lane. Result: with K = 3 on [0, 1/10000] the block column at the endpoints agrees with the true inverse to 1e-3,
and X'F at the endpoints is below 1e-13; a box of this size needs N from 9 to 25 samples.

## pilot, 2026-12-26 06:27 UTC
Box [0, 1/10000], K = 3, sample 12 of 25 (e = e_c, itself one of the three nodes, so the center and X' there are the solved ones), block (90, 41), settings of section 12, --xsum=small.
Forecast: 90 to 160 min at one thread, peak under 9 GB, R 3e-17 to 1e-16, near columns about 0.65, high about 0.652, wide about 0.60, tau about 5e-3
(the default allowance would be about 1.2), bounds B at ellipse 30 near 2e14 and 1e14.
Restarted 06:42 with --M2inv=55: the inverses at M2 = 161 build the whole window (about 6 GB, over 14 min each, not the 3 to 5 min assumed).
Revised forecast: inverses under 10 min each, the sample 60 to 130 min, peak under 9 GB.
06:55: M2inv narrows only the columns; the rows keep every power and harmonic up to the cuts, and the first inverse is still building after 12 min.
Revised again: about 20 min an inverse, the sample ends about 09:00.

## point at D = 20002, 07:33
nk_point.py's certificate at the middle of [0, 1/10000], full settings, one thread; replaces the pilot (inverse 0 alone took 2289 s).
Forecast: 3 to 4 h, peak under 8 GB, Z 0.65 to 0.70, R 3e-17 to 1e-16, closes.
Score of the pilot forecasts: wrong on time (38 min an inverse, not 10).

## point at D = 20002 with --tol=1e-14, 09:47
Score of the first point forecast: wrong (did not close, columns 45: --tol 2e-9 too loose for |X'A| 1.3e9).
Forecast: 100 to 140 min, peak under 8 GB, block and next below 0.75, R about 4e-17, closes.
13:05 score of point41_errv: failed after 34 min, M2 = M leaves the bound beyond the window empty. point45_errv: forecast 35 to 45 min, block below 0.6, next 0.66 to 0.70.
13:07 point20002_full (M2 161, --errv=weighted): forecast 3 to 4.5 h, peak under 8 GB, Z 0.66 to 0.72, R 3.8e-17, closes.
13:18 point20002_full stopped by me after 13 min, to restart on 1b30b671c (faster).
13:22 point20002_full on 1b30b671c: forecast 1.2 to 2 h, peak under 8 GB, Z 0.66 to 0.72, R 3.8e-17, closes.
13:47 score of point45_errv: 41 min (forecast 35 to 45), but block and next are cut-dominated at M2 = 45, so no measure. col45: low-harmonic columns, forecast 10 to 25 min, next at mu 1 0.66 to 0.70.
15:05 score of point20002_full: closes (forecast right), 5934 s (forecast 1.2 to 2 h: right), peak 5.55 GB, Z 0.6614 (forecast 0.66 to 0.72: right), R 3.77e-17 (right).
point20002_shift: forecast 1.5 to 1.8 h, DOES NOT CLOSE, exit 1, R far above 1e-16.
16:46 score of point20002_shift: does not close, exit 1 (forecast right), 6103 s (forecast 1.5 to 1.8 h: right), peak 5.56 GB, Z 0.6615, R 2.94 (far above 1e-16: right).
20:57 node 26 with --mutate=center and inverse0, side by side. Estimates from forecast26.py (logs/forecast26.log; linear, from poly.json and X.npy): center: R goes wrong, about 2e4 against 3.6e-17, and near columns about 1.6e8 against 0.65; inverse0: near columns go wrong, about 1.7e8, R stays near 3.8e-17 (within 10%). 6000 to 7500 s, 7.6 GB each, exit 0 for the sample itself; s27_26.npz unchanged (sha256 90ad53566b6d9e96).
22:16 score: center R 2.01e4 (estimate 2e4: right), near 7.0e6 (estimate 1.6e8: wrong, 23 times too large; the estimate ignored what the center does to A apart from what X' does); inverse0 near 1.66e8 (estimate 1.7e8: right), R 3.82e-17 (estimate 3.8e-17: right). 4731 and 4725 s (estimate 6000 to 7500 s: wrong), peak 7.57 GB (right), s27_26.npz unchanged.
