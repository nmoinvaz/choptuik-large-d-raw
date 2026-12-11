# Result: D 3.35 at M 320 with a node at 0.95 (tag lift1231r), stopped by the 10x rule, 2026-12-11
Start 17:28 UTC, stop 17:48:38 UTC (wall 1240 s, peak RSS 2.56 GB, exit 3, logs/D3.35_M320_n95.log). No points row.
| Call | \|F\| at its start | \|dz\| | lam | t |
|---|---|---|---|---|
| 1 | 3.00e-08 | 7.38e-07 | 1 | 568.6 s |
| 2 | 8.75e-09 | 1.08e-06 | 1 | 657.7 s |
The rule fired at call 3's start: 3.00e-08 -> 8.75e-09 is 3.4x (under 10x, above 1e-25). The checkpoint after call 2 (inputs/lift1231r_p1_D3.3500_M320_ckpt_stopped.npz) has \|F\| 4.16e-09, a further 2.1x.
block_content.py of it (desk/block_content_D3.35_M320_n95_ckpt.txt/.jsonl; 17 blocks, ks 600): per-block max \|F\| 4.2e-09 in block 0 (centre series -> node 0, x 0..0.0025), every other block 3.3e-18 or less, block 16 (node 15 -> horizon series) 4.5e-21; tail_c 9.5e-09, tail_h 3.7e-175. In block 0: field a 4.16e-09 (harmonic 0), p and m 2.4e-09 (harmonic 145, 99% of their squared amplitude above k = M/4), c 2.8e-12.
Against the stalled run without the node (desk/result_D3.35_M320.md): the residual was in block 15 (node 0.9 -> horizon series, 3.5e-8) with lam 0.125 and no progress; here lam is 1, the horizon block is clean and the node 0.95 removed that floor. The \|F\| now sits in the centre series block (tail_c 9.5e-9, kc 100 from the recipe).
Forecasts (predict_D3.35_M320_node095.md): start \|F\| 3e-8 ok; L 21761 and 1043 steps ok (21700, 1000); call 1 lam 1 ok; \|F\| after call 1 below 1e-14 (70%): missed, 8.75e-9; call times 569 s and 658 s ok (700); stall risk 20%: the 10x rule fired, but not as the block-15 floor; peak RSS 2.56 GB ok (2.9). Row forecasts (|F| 1e-28, Delta(320) - Delta(256)) not testable.
