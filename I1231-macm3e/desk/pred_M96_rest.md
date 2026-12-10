# D 7.559265, 7.75, 7.87793 M 64 -> 96, dd, ks 600, node 0.9 added (nodes 0.01..0.7,0.9), kc 80, two lanes of 4 threads. Written 2026-12-10 13:47 UTC before the start.
Basis, the pilot D 7.5 (converged 13:47 UTC): pass 1 one call (|F| 5.1e-12 -> 5.7e-24, 129 s), pass 2 two calls (5.7e-24 -> 3.8e-31, 109 s + the second), run 353 s of Newton time at 4 threads alone; peak RSS 1.03 GB; no call cut less than 1e7.
My earlier prediction for the pilot (150 s a run, 12-25 s a call) missed by 2.3x in wall and 5x in a call (corrected in desk/pred_M96_D7.5.md before the resume); the cure (every call cutting 10x or more) held, 60% predicted.
Lanes: A = D 7.559265 then D 7.87793; B = D 7.75. D 8.0 and above are not in this order.
Their failed runs (dh170b): D 7.559265 cut 2.04 per call at 1.1e-24, D 7.75 1.41 per call at 9.7e-22, D 7.87793 1.11 per call at 1.5e-19; the slowing with D is what a smaller horizon-series radius would do.
- Each converges to |F| below 1e-25 with every call cutting 10x or more: D 7.559265 85%, D 7.75 70%, D 7.87793 55% (the slower the failed cut, the less the node 0.9 may cure; the pilot's 2.06 is the one case seen).
- Wall per point, with a second lane running: 600 s (350 to 1200); limit 2x = 1200 s. Peak RSS 1.1 GB. A point that stops ends its lane and I report.
- |F| at the end 1e-31 to 1e-30; ratio_h at 0.9 about 0.4 (0.2 to 0.7), tail_h below 1e-80.
- Delta(96) - Delta(64): D 7.559265 below 2.1e-19, D 7.75 below 8e-20, D 7.87793 below 1.9e-20 in size (dh170b's bounds from the M 48 to 64 change): 70% each.
