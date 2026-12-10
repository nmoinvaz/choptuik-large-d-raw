# D 3.74, 3.75, 3.76, 3.78, 3.8: M 160 -> 192 with the node at 0.9, ks 600, f64, two lanes of 4 threads. Written 2026-12-10 13:06 UTC before the start.
D 3.72 pilot result (the basis): converged, 2 calls in pass 1 (|F| 3.9e-10 -> 1e-19 -> 4e-28) and 2 in pass 2 (floor 1.5e-28), wall 363 s at 8 threads (predicted 2200 s: 6x too high), peak RSS 1.05 GB,
ratio_h at 0.9 = 0.362 (predicted 0.35-0.5), Delta(192) - Delta(160) = +2.95e-19 (predicted 1e-16, range 1e-17..1e-15: below range).
Lanes: A = D 3.74, 3.76, 3.8; B = D 3.75, 3.78. Each point: pass 1 and 2 as at D 3.72; at 4 threads beside another lane a call takes about 2x its 8-thread time.
- Wall per point: 700 s (400 to 1400); limit 2x = 1400 s. Lane A about 2100 s, lane B about 1400 s.
- Converges to 1e-25 or below: 75% each (the five M 160 starts have the same 13 nodes, ks 250 and kc 100; the first stop would be a re-node that blows up, 10%, or call 1 under a 10x cut, 15%).
- Delta(192) - Delta(160): 1e-18 in size (1e-19 to 1e-17), far below the table err 1.3e-9; the sign unknown.
- ratio_h at 0.9: 0.36 (0.3 to 0.5). tail_h at ks 600 below 1e-100. Peak RSS 1.1 GB per point (below 2 GB).
- Stop rules as ordered: a call cutting |F| by less than 10x while |F| > 1e-25; 2x the wall prediction; memory over 12 GB. A stopped point ends its lane and I report.
