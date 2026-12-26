# forecast (written before the runs)
- circle_run, J=80 N=101 K=400, flat cache of ~/outballrev2/flat/flat.npz, float64: r1 reproduces the author's flat row (left side 2.463e-3, outside 5). r2 gives outside 4 and a smaller left side (|R| is 22 times smaller); I expect 1e-4 to 2.5e-3. About 3 to 6 minutes per radius.

# score (23:12 UTC)
- circle_run at J=80, N=101, K=400 on the flat cache: r1 reproduced the author's flat row (2.4630e-3, 5 outside): forecast met. r2: 4 outside, left side 8.399e-4 (inside the forecast range 1e-4 to 2.5e-3); time 127 s per run for both radii (forecast 3 to 6 minutes per radius: faster). The same numbers on the cache made again by `review_ball_close.py flatrun` (57 s).
