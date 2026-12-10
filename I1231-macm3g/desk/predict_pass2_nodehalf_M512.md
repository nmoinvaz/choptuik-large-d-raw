# Prediction: pass 2 from the new-node state (order of 2026-12-10 17:28 UTC), written 2026-12-10 17:29 UTC, before the run
Start: inputs/lift1231_nodehalf_D3.068750_M512_start.npz (dh370b's pass-1 M 512 state + node x0/2 = 0.0001565, 21 nodes, max |F| 2.0955e-26, the block x0/2 -> x0 holds the 2.1e-26).
Run: highm_check.py lift --no_replan=1 (= pass 2 alone: plan (1e-30, 0.05) from the start, tol 1e-28, accept 1e-25, floor_ratio 0.1), --it_max=3, f64 Jacobian, 8 threads, kernel 213ce8e13. Tag lift1231h; its record is the "pass 2" row of out/lift_D3.06875_points.jsonl.
Stops: floor rule (below 1e-25, a cut under 10x ends it), at most 3 calls, wall over 2x the per-call prediction, 16 GB.

1. Does call 1 cut the 2.1e-26 by 10x or more? 40%. The extra node gives the Newton step a free start value for the block, but the same step with the same f64 Jacobian failed at that level in dh370b's pass 2 (line search at 2.10e-26, f64 and dd4), so I expect more likely a cut under 10x (60%), i.e. an accepted floor at 2e-26 after call 2.
2. Wall per call: about 1.97e3 s (1140 steps x 512^2 x 6.6e-6 s; range 1.7e3-2.8e3 s). Stop at 2x = 4000 s a call. Total 2 calls (60%) about 4e3 s, 3 calls (40%) about 6e3 s.
3. Peak RSS: 7 GB (5-10); limit 16 GB.
4. Delta(512) - Delta(384): -1.7e-15 (dh370b's pass-1 value, which the 2.1e-26 residual moves by under 1e-18); pass 2's own change under 1e-18 (80%). Range -1.9e-15 to -1.5e-15.
5. Final max |F|: 2e-26 unchanged (60%); 1e-28 or below (25%); between (15%).
