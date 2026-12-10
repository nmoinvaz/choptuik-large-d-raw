# D 3.175, M 256 -> 320, f64 (block storage), ks 600, kc 100, kt 36, 8 threads alone. Written 2026-12-10 14:31 UTC before the start.
Start: inputs/lift1231_D3.1750_M256.npz (dh170, converged |F| 5.8e-29). Its nodes are 0.000625..0.9 (16 blocks), the last node is 0.9, above 0.8:
the nodes are kept (no node can be added by the recipe; the D 3.125 lift that worked used the same nodes plus 0.95, noted, not tried).
fail_tails (fail_tails_*.jsonl): dh170's stalled p1 checkpoint (|F| 2.4e-8, ks 250): block 4 of 17, reading "other", tail_c 8e-32, tail_h 1e-10, ratio_h 0.891.
The converged M 256 state: tail_h 1.3e-30, ratio_h 0.755 (the D 3.6 M 192 converged state at node 0.9: 0.397), so the horizon series is nearer its radius here.
Measured on dh170 (4 threads, load 8): D 3.175 M 320 call 1 3707 s (lam 0.0156), call 2 no decrease. D 3.6 M 192: dh170 200 s a call, this machine at 8 threads 98 s.
So a call here: about half of dh170's, 1900 s (1200-3500); pass-1 steps 1099, pass-2 about 500 steps, half the time a call.
- Resampled start |F| about 2.4e-8 (the same resample as dh170's; ks does not change the start).
- Call 1 cuts |F| 10x or more: 40% (the residual is in block 4, not the horizon, which ks 600 does not touch). If not, the lane stops and I report.
- Converges below 1e-25: 30%. If it does: 3 calls in pass 1, 2-4 in pass 2, wall 9000 s (4500-20000); limit 2x = 18000 s (PRED 9000).
- Peak RSS 2 GB (1.5-3); the 12 GB rule will not fire. Delta(320) - Delta(256) about 1e-17 (1e-19 to 1e-15); the M 256 step from M 192 was +1.7e-17 at this D (dh170's pass 1 dDelta).
