# Prediction: one more call from states/lift1231h_D3.068750_M512_ckpt.npz (order of 2026-12-10 18:21 UTC), written 2026-12-10 18:21 UTC, before the run
Same command as h_pass2.sh (same --start, so the checkpoint's fingerprint matches and solve_point resumes) with --it_max=1.
Why 1 and not 3: after a resume solve_point's step history is empty, so floor_stop (needs two step records) cannot fire in one call; with --it_max=3 it fires only after a second call, 3000 s more. With --it_max=1 the loop ends after the call and, |F| being below accept 1e-25, solve_point writes its row as converged. The row is the tool's, not written by hand. The row needs one more Jacobian and LU at the final state (the last record has a line-search step, so the LU is refreshed: solve_point's own code), about the cost of a call.
The lift's own timing step after the row (a third Jacobian, and the out/lift_D3.06875.jsonl row) is not needed for the points row: I stop the run once the points row is written, unless t5 wants that row too.

Predictions for the points row (out/lift_D3.06875_points.jsonl, tag lift1231h, M 512):
- |F| 2.1e-26 (2.0e-26 to 2.2e-26, 85%): call 1's step was lam 0.002, a second one the same.
- Delta 2.610334178842134, Delta_lo 7.9e-17 (unchanged to 1e-18; Delta(512) - Delta(384) = -1.70e-15, 90%).
- seconds: 6100 (5000-7500): the call 3000 s + the LU refresh 3000 s. Wall limit 2x = 12000 s.
- peak_rss_mb: 7 GB (5-10); 16 GB limit. The memory watcher (tools/run_point.py, every 5 s over the process tree) stays alive through the factorization; its peak is in the log's last line.
- steps 1133, converged true, call 1's accepted step max|dz| 7.6e-14 (the row's t_its has one entry, about 3000 s).
