# Result: D 3.4 at M 320 (tag lift1231s), converged, written 2026-12-11 19:44 UTC
Launched 19:06 UTC, ended about 19:44 UTC (rc 0, wall 2272 s, peak RSS 2.72 GB watcher, 2.78 GB row). Start inputs/lift1231_D3.4000_M256.npz (|F| of the resampled start 1.28e-11), 16 nodes [0.000313, 0.005 .. 0.9, 0.95], kc 100 (tail_c 8.1e-102), ks 600. Rows: out/lift_D3.4_M320_s_points.jsonl (pass 1 and 2), states/lift1231s_{p1_,}D3.4000_M320.npz.
Pass 1 (1045 steps): call 1 lam 1, |F| 1.28e-11 -> 5.71e-23, 593 s; call 2 converged, last step, 1.92e-28; 1305 s.
Pass 2 (444 steps): call 1 lam 0.5 (|dz| 2.7e-16) 313 s, call 2 309 s; row |F| 8.79e-29, its 2, 637 s.
Row: Delta 3.3662517880537797 + (-6.204702132387251e-17) (lo), dDelta_est -2.5e-30, sens_max 15.7 (Delta error from the residual <= 1.4e-27, a residual bound), pivots 6.1e-07 .. 28.3, tails c 5.6e-110 h 1e-320, LU 512.5 MB, final Newton step 309 s.
Final block_content: largest block 4 (8.8e-29), block 0 1.2e-32.
Delta(320) - Delta(256) = -1.35e-21 (M 256 stored: 3.3662517880537797 + (-6.204567550523265e-17)).
## Forecasts
- Pilot 92% pass: hit. |F| after call 1 1e-21 (1e-23..1e-17): inside, better (5.7e-23). Call 1 650 s: hit (593).
- Pass 2 one call: missed (lam 0.5 then a second call). Row |F| 5e-29 (1e-29..1e-25): inside (8.8e-29); at most 1e-25: hit.
- Row at about 35 min: 38 min, hit. RSS 2.7 GB: hit. Pivot min 5e-7 (1e-7..1e-5): hit (6.1e-7).
- Delta(320) - Delta(256) size 1e-21 (1e-24..1e-18): hit, -1.35e-21.
