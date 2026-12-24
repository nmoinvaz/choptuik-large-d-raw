# Forecasts (written before each run longer than 10 min)
- 03:50 UTC area 7 base grid (165 points), --num_rate=200, 5 procs: expect ~60 s per point at w<=3.0, up to 150 s at w 3.5,
  ~35-60 min for the base grid; no point past the 360 s CPU limit. Midpoint rounds: another ~100-300 points. Result: no ZERO cell.
- 04:00 restart of area 7 at --num_rate=1e9 (rate bound off; --num_rate=200 still hit the 360 s limit at (0.35, 2.85):
  the rate bound is A0 h <= RATE with A0 ~ 24 D^2, D up to 1e3 on an untuned first evaluation). Forecast: 20 to 60 s a point,
  base grid done by ~04:40, midpoint rounds to ~05:30. Score: see REPORT.md.
- 04:20 restart at --num_rate=1e30: at 1e9 five points of area 7 and one of chain B still hit the limit (e.g. (0.85, 3.05) from
  (0.65, 3.05): D reaches 2e5, A0 6e13, h 1.5e-5). Forecast with the bound off: first evaluation 100-300 steps, 20-60 s a point.
- 04:30 area 7 with hf_points.py (Hermite predictor of B3, C3 from the valued neighbors, third_zero tune --p): forecast 3 evals,
  30-80 s a point at w/w_inf <= 3.55, 5 procs, remaining ~70 points done by 04:50 and no point past the 360 s CPU limit.
- 04:53 area 8 (A 1.65-3.95 x w 2.55-3.55, 264 points) with gap_loop.sh (hf_points, rate 1e6), 4 procs: start from the A <= 1.65
  rows of area 7; forecast 50-120 s a point at A up to 3.95 (harder: larger A, D larger), base grid ~60-80 min, no ZERO
  expected away from the known ladder (solutions 2-4 sit at w <= 1.41, so none in w >= 2.55). Score in REPORT.md.
- 05:48 area 9 (A 3.95-7.05 x w 2.55-3.55, 352 points, an extension: the scaling of notes section 4 puts the band of ladder-like
  zeros at A 4.5-7.2 (w 2.55) and 6.4-10 (w 3.55)): forecast 40-100 s a point (A to 7: B3 up to 0.3), 2 procs now then 5,
  base grid ~1 h, no ZERO expected. Score in REPORT.md.

# Scores (written 07:00 UTC)
- 03:50 area 7, rate 200, 5 procs, 35-60 min, no point past 360 s: WRONG. Four points hit 360 s (0.35 2.85 first), a time of 40 s a
  point held only to w/w_inf 2.65. The base grid was not done by 04:40 on that setting.
- 04:00 restart at rate 1e9, 20-60 s a point, base grid by 04:40: WRONG. Five points of area 7 and one of chain B hit 360 s
  (D 2e5 on a start 2e-5 off).
- 04:20 rate 1e30: WRONG. First evaluations were cheap but Newton diverged at w/w_inf 3.05 (|g| 1e5-1e6): the rate rule is also
  what keeps the first evaluation accurate, and the start was the problem.
- 04:30 hf_points: RIGHT. 2-4 evaluations, 30-80 s a point; the remaining points finished 04:52 (forecast 04:50). Area 7: all CLEAR.
- 04:53 area 8, 50-120 s a point, 60-80 min, no ZERO: RIGHT on time (04:53 to 05:57, 64 min) and on the result; four points hit
  the CPU limit from one-sided starts and were redone (not forecast).
- 05:48 area 9 (352 points), 40-100 s a point, ~1 h, no ZERO: RIGHT on time (05:45 to 06:47 plus 6 min of plant midpoints; median
  33 s, max 102 s) and result; three points hit the limit from one-sided starts.
