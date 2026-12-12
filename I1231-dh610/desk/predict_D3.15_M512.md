# Forecast: D 3.15 M 384 -> 512 (tag lift1231v), written 2026-12-11 21:55 UTC, before the run (point 3)
Order: t5, 2026-12-11 ~21:55 UTC. Recipe of macm3h's D 3.125 M 512 (its tag lift1231t; here lift1231v, since lift1231t is my D 3.425 tag): 19 nodes
[0.000313, 0.000625, 0.00125, 0.0025, 0.005, 0.01, 0.02, 0.05, 0.1, 0.16, 0.23, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95], kc 100, ks 600, renode_h 0.001,
f64 Jacobian, accept 1e-25, floor_ratio 0.1, 10 threads, nice 10. Cap 12 h (timeout 43200 s), set at launch.
Input: inputs/lift1231_D3.1500_M384.npz = I1231-dh170/states/ (the source of delta_dd_lowD.csv's D 3.15 M 384 row, row |F| 4.0e-29, table err 6.2e-18),
cmp equal, sha256 c7b14b372ce681a7..., last entries 2.9613196424559987 and -1.0485409454109645e-16 as the row's.
Precedent: macm3h D 3.125 M 512 call 1: 5941 s at 550% CPU on 8 threads, 3.5 GB RSS, start |F| 2.74e-10 -> 1.79e-15 (the Delta row), dDelta +7.59e-17.
Pilot (t5): after call 1, |F| must fall at least 1e4x; else stop, keep the checkpoint, report. Resume with macm3's recipe if the driver stops on a plan mismatch.
Forecasts:
- Start |F| 3e-10 (1e-11 .. 1e-8).
- Call 1 time 5000 s (3500 .. 8000) on 10 threads beside cont384's 8; |F| after call 1 1e-17 (1e-23 .. 1e-13); P(fall >= 1e4x) 0.85.
- Pass 1 two calls 70%; pass 2 one call 50%, two 40%.
- Row |F| 1e-27 (1e-29 .. 1e-25); at most 1e-25: 85%.
- Total wall 3.5 h (2.2 .. 8); P(inside the 12 h cap) 0.93. Peak RSS 4.5 GB (3.3 .. 9).
- Delta(512) - Delta(384): size 5e-18 (1e-19 .. 1e-16) of the table's M 320 -> 384 change -6.2e-18; P(negative) 0.5 (D 3.1 gave -3.8e-18, D 3.125's call 1 +7.6e-17).
