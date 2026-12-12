# Result: D 3.125 at M 512 (tag lift1231t), converged at its floor, written 2026-12-12 06:40 UTC
Launched 19:46 UTC 11 Dec, final state saved 05:23 UTC, row written 06:38 UTC 12 Dec (rc 0, wall 39146 s = 10.9 h, peak RSS 7.20 GB watcher, 7.48 GB row, cpu about 600%). run_point was SIGSTOPped 02:56-06:39 UTC by t5's order B (its 8 h cap would have fired 03:46); tools/watch_lift_t.sh logged every 30 min (logs/D3.125_M512_t.watch.log; RSS 5.3-5.5 GB in call 4, 3.7-3.8 GB in the timing step; no alert). I found the lift a zombie at 06:38 by hand (the watcher's next look was 07:00) and sent SIGCONT then. Start inputs/lift1231_D3.1250_M384.npz renoded to 19 nodes (node 0 at 0.000313, 0.95 kept), kc 100 (tail_c 4.6e-41 of the resampled start), ks 600, kt 36.
## |F| per call
| pass | call | |F| at start | |dz| | lam | seconds |
|---|---|---|---|---|---|
| 1 (1908 steps) | 1 | 2.74e-10 | 7.35e-07 | 1 | 5941 |
| 1 | 2 | 1.79e-15 (under tol1 1e-14, last step taken) -> 4.05e-20 | 4.4e-13 | | 6363 |
| 2 (1374 steps) | 1 | 4.05e-20 | 7.27e-18 | 1 | 4464 |
| 2 | 2 | 1.17e-24 | 2.45e-22 | 1 | 4371 |
| 2 | 3 | 4.29e-28 | 1.32e-25 | 0.5 | 4405 |
| 2 | 4 | 1.29e-28 | 7.38e-26 | 0.5 | 4409 |
Floor reading: call 3 cut 4.29e-28 -> 1.29e-28 (3.3x, under 10x) with |dz| 1.3e-25; the lift printed "|F| 4.3e-28 -> 1.3e-28: below 1e-25 and no longer falling (the residual floor); stopping" after call 4, then took its last step (pass 2 its 4, 22148 s) to the row's |F| 8.79e-29. The row is at its floor.
## Row (out/lift_D3.125_M512_t_points.jsonl pass 2; out/lift_D3.125_M512_t.jsonl)
|F| 8.788e-29, Delta 2.8759922379133473 + (-4.4225509347414576e-17) (lo), dDelta_est -5.9e-31 (sens_max 0.26 here), pivots 7.2e-05 .. 10, tails c 8.2e-65 h 6.2e-148, LU 1549.9 MB, Newton step 4439 s (Jacobian 4415 s, factor 6.2 s), steps 1908 -> 1374. Final block_content (desk/block_content_D3.125_M512_final.txt): largest block 19 (the last block, 1.4e-29); block 0 1.6e-32.
Delta(512) - Delta(384) = -1.42e-19 (M 384 stored: 2.8759922379133473 - 4.408356050456435e-17).
## Forecasts (desk/predict_D3.125_M512.md)
- Pilot: pass 80% hit; |F| after call 1 1e-19 (1e-23..1e-13): inside, 1.79e-15 (all in the Delta row); call 1 3000 s: missed (5941).
- Pass 1 two calls: hit. Pass 2 calls: two 55%, one 20%, three or retry 25%: missed, four calls (and a last step); no dd4 retry.
- Row |F| 1e-27 (1e-29..1e-25), at most 1e-25: hit (8.8e-29). Total 4.5 h (3..8): missed, 10.9 h. Peak RSS 6 GB (4..9): hit (7.2-7.5). Pivot min 5e-5 (1e-5..5e-4): hit (7.2e-5).
- Delta(512) - Delta(384): first forecast 3e-19 (1e-21..1e-16): hit in size (-1.4e-19). The revised forecast +1.2e-16 (from the call-1 checkpoint's Delta lo part) missed by 3 decades: the Delta row's residual after call 1 (1.8e-15) still moved Delta by 1.2e-16 in the later calls, so call 1's Delta is not converged where the |F| outlier sits in the Delta row. On D 3.35 and D 3.4 the call-1 value was close to the converged one only because the Delta row was already small.
- Row time 05:15 UTC: missed (row 06:38; the last step and the timing step, 4400 s each, were not in the call count).
