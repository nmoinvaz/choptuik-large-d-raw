# D 4.25 and D 4.5, M 128 -> 160, f64, ks 600, node 0.9 added (nodes 0.01..0.7,0.9; the last node of the start is 0.7, so 0.8 is not added), kc 80, two lanes of 4 threads. Written 2026-12-10 14:11 UTC before the start.
Basis: the M 96 group (all four converged, every call cut 1e7 or more; 353-885 s of wall at 4 threads, the three-point group with two lanes 516-885 s).
Starts: D 4.25 = I1231-macm3d's converged M 128 (|F| 2.2e-30, ks 300, its M 128 minus M 96 step -2.6e-15: not converged in M); D 4.5 = I1231-macm3b's (|F| 7.2e-31, ks 200).
The failed D 4.5 lift of I1231-macm3b (same nodes without 0.9, kc 80, ks 200): the resampled start had |F| 3.9 (not about 1e-7 as at D 3.6 or 3.72), and the first call found no decrease: so the start itself is poor, which a node does not obviously cure.
Lanes: A = D 4.25, B = D 4.5.
- The resampled start's |F| below 1e-3: D 4.25 55%, D 4.5 40%. Call 1 cuts |F| 10x or more: D 4.25 50%, D 4.5 35%.
- Converges below 1e-25 with every call cutting 10x or more: D 4.25 45%, D 4.5 30%. A call under 10x ends the lane; I report.
- If it converges: calls 3-5 in pass 1, 2 in pass 2; 200-350 s a call at 4 threads beside another lane (M 160 at 4 threads alone was 126 s at D 3.6); wall 1500 s (700 to 3500); limit 2x = 3000 s; peak RSS 1.5 GB (1 to 2.5).
- Delta(160) - Delta(128): D 4.25 -1e-17 (1e-19 to 1e-15), D 4.5 +1e-19 (1e-21 to 1e-17); the table errs are 5.2e-9 and 4.7e-9 (dM at M 64), so the steps are estimators of the M-neighbour change and far below them.
- ratio_h at 0.9 about 0.4 (0.2 to 0.7); tail_h below 1e-100.
