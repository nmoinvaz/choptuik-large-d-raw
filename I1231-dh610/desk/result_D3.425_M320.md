# Result: D 3.425 at M 320 (tag lift1231t), converged, written 2026-12-11 20:55 UTC
Unit i1231t, 20:08:02 to ~20:55 UTC, rc 0, wall 2811 s, 10 threads beside kf_step. Start inputs/lift1231_D3.4250_M256.npz, renoded to 16 nodes
[0.000313, 0.005 .. 0.9, 0.95] and resampled (L 21761); start |F| 6.6e-12 on 1092 steps. kc 100, ks 600. Rows: out/lift_D3.425_M320_points.jsonl,
out/lift_D3.425_M320.jsonl; states/lift1231t_{p1_,}D3.4250_M320.npz.
Pass 1 (1092 steps): call 1 lam 1, |F| 6.59e-12 -> 2.65e-23, 1022 s; call 2 last step, 1.55e-28, 1092 s (2162 s).
Pass 2 (453 steps, re-planned): call 1 lam 0.0625 (|dz| 4.6e-15), 215 s; call 2 converged 1.58e-29, 192 s (424 s). Final timing step 194 s.
Row: Delta 3.3835865503670592 + (-1.3578626325504753e-16) (lo), |F| 1.575e-29, tails c 5.0e-114 h 7e-323, LU 512.5 MB, peak RSS 2.46 GB.
Delta(320) - Delta(256) = +2.018e-23 (M 256 stored: 3.3835865503670592 + (-1.357862834350732e-16), |F| 1.3e-29). Row err 5.9e-17 -> 2.0e-23.
Delta(256) - Delta(192) was -5.8e-17.
## Forecasts scored
- Start |F| 1e-11 (1e-13..1e-8): 6.6e-12, hit. After call 1 1e-22 (1e-25..1e-17): 2.65e-23, inside; pilot passed (P 0.90).
- Row |F| 1e-28 (1e-29..1e-25): 1.6e-29, inside at the edge. Wall 40 min (30..70): 47 min, inside (call 1 alone took 17 min).
- RSS 2.8 GB (2.3..3.5): 2.46 GB, inside. Delta shift 1e-21 (1e-24..1e-18): 2.0e-23, inside; P(negative) 0.70: positive, missed.
