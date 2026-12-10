# D 3.6 M 160 -> 192, f64, ks 600, node 0.9 added to the 13 nodes of the start (0.005..0.8), kc 100, 8 threads alone (the pilot of group 3). Written 2026-12-10 14:17 UTC before the start.
Basis: M 160 group of 14:17 UTC: D 4.25 and D 4.5 both converged, 2 passes of 2+1 calls, wall 337 and 336 s at 4 threads beside each other (predicted 1500 s: 4.5x too high again), peak RSS 0.65 GB,
the resampled start |F| 5.0e-11 and 3.9e-12 (the failed D 4.5 run without the node: 3.9). So this recipe's first calls cut |F| by 1e9 to 1e12 there.
The failed D 3.6 M 192 lift (I1231-dh170c, linux, without the node, ks 250): start |F| 2.6e-9, call 1 lam 0.0078 (200 s); the residual sat in block 1, near the centre, tail_h not the cause (t5's reading).
The node 0.9 acts on the horizon block, so it may not cure a centre-block residual; kc stays 100 (the start's), the one other lever is not changed in this pilot.
- Re-node 0.8 -> 0.9 completes: 90%. Resampled start |F| below 1e-6: 70% (D 3.72 3.9e-10, D 3.74-3.8 about 1e-9).
- Call 1 cuts |F| 10x or more: 55%. Converges below 1e-25 with every call cutting 10x or more: 40%. If call 1 fails the 10x rule I stop and report.
- If it converges: 2 calls in pass 1, 1 to 2 in pass 2, 100-200 s a call at 8 threads alone (D 3.72: 80 s, 95 s); wall 450 s (250 to 1000); limit 2x = 900 s (PRED 450); peak RSS 1.1 GB (0.8 to 2).
- Delta(192) - Delta(160): 1e-18 in size (1e-19 to 1e-16), sign unknown; table err at D 3.6 is 2.1e-11 (dM at M 128). ratio_h at 0.9 about 0.36 (0.3 to 0.5); tail_h below 1e-250.
