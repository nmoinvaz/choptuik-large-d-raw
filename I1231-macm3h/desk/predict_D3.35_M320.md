# Prediction: D 3.35 at M 320 from dh170's M 256 state (written 2026-12-10 21:51 UTC, before the run)
Start: inputs/lift1231_D3.3500_M256.npz (cmp-identical to git; 15 nodes 0.0025..0.9, kc 100, ks 250, 488 steps, |F| 5.9e-29; dh170's pivots: M 256 3.6e-4, M 192 pass 2 1.9e-7). Full two-pass lift, tag lift1231o, default it_max, f64, 8 threads, kernel 213ce8e13.
dh170's M 256 pass 1: 789 steps, 4 threads 13629 s total; pass 2 488 steps.
- Pass 1: 2-4 calls of about 600 s (400-900) at about 900 steps (800-1100); pass 2: 3 calls of about 330 s (250-500) at about 520 steps (450-650).
- Pass-1 |F| 1e-20 to 1e-14; row |F| 1e-28 (3e-29 to 2.2e-28, 70%), at most 1e-25 (90%).
- Stall risk (the D 3.175 case: pass 1 stalled at M 320 with the last node 0.9 and lam 0.125): 25%. If it stalls, the cure is a node at 0.95 and/or ks up (cap 400), by block_content first.
- Delta(320) - Delta(256) about -1e-16 (between -4e-16 and -3e-17; 256 - 192 was -9e-16).
- Smallest pivot above 1e-6 (85%); 1e-9 would stop it.
- Wall to the lift's row about 3500 s (2500-5500); limit 2x. Peak RSS 2.5 GB (2-3.5).
