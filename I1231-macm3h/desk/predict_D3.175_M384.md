# Prediction: D 3.175 at M 384 from macm3f's M 320 state (written 2026-12-10 21:31 UTC, before the run)
Start: inputs/lift1231g_D3.1750_M320_from_macm3f.npz (D 3.175 M 320, 18 nodes with 0.95, ks 600, kc 100, |F| 9.0e-29). The lift tool, two passes (pass 1 tol1 1e-14, pass 2 re-planned tol 1e-28, accept 1e-25, floor_ratio 0.1), f64 Jacobian, 8 threads, kernel 213ce8e13, tag lift1231n, default it_max.
Scale from M 320 (measured: pass 1 two calls 774 and 801 s at 1189 steps, pass 2 three calls 373-384 s at 541 steps; 6.5e-6 s per step x M^2): x1.44 for M^2, steps about 1.15x.
- Pass 1: 2-3 calls of about 1300 s (1000-1800), steps about 1350 (1200-1600); pass 2: 3 calls of about 600 s (450-800), steps about 620 (540-750).
- Rows: |F| after pass 2 1e-28 (3e-29 to 2.2e-28, 70%), at most 1e-25 (95%). Pass-1 |F| 1e-26 to 1e-24.
- Delta(384) - Delta(320): -2e-16 (between -1e-15 and -3e-17, 80%), against -1.95e-15 for 256 -> 320.
- Wall to the lift's own row: 6000 s (4500-8500), including the lift's timing step (about 700 s). Wall limit 2x = 12000 s.
- Peak RSS 4.5 GB (4-6), limit 12 GB.
