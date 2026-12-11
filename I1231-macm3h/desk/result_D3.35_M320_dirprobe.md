# Result: directional diagnostics at the D 3.35 M 320 kc 400 start (t5's order after the 18:05 pilot report), 2026-12-11 18:06-18:13 UTC
Files: tools/dir_probe.py (desk/dir_probe_D3.35_M320_kc400.txt/.json), tools/dir_probe2.py (desk/dir_probe2_D3.35_M320_kc400.txt), tools/item0.sh (desk/block_content_D3.35_M256_stored.txt, desk/block_content_D3.1_M512_stored.txt). Forecasts: desk/predict_D3.35_M320_dirprobe.md. z0 = inputs/lift1231r3_start_kc400.npz, z1 = call-1 checkpoint, dz = 32 (z1 - z0) in double-double (a check: z0 + dz/32 gives block 0 7.246e-10, the lift's 7.25e-10).

## 0. Stored states (block_content; the residual in double-double)
| state | kc | node 0 x | block 0 max\|F\| | other blocks | total max\|F\| | tail_c |
| D 3.35 M 256 (inputs/lift1231_D3.3500_M256.npz) | 100 | 0.0025 | 6.2e-32 | 3.1e-30 or less | 5.87e-29 (above every block: the extra Delta row) | 1.6e-42 |
| D 3.1 M 512 (states/lift1231q_D3.1000_M512.npz, end of pass 2) | 100 | 0.000313 | 7.1e-30 | 1.4e-26 in the last block (horizon), others 9.8e-30 or less | 1.35e-26 | 6.9e-44 |
At M 256 the converged centre series is complete at kc 100 (tail 1.6e-42).

## 1. F(z0 + t dz), kc 400 (dd; other blocks 3.3e-18 or less at every t)
| t | block 0 = total | tail_c | excess over (1-t)\|F0\| |
| 0 | 7.472e-10 | 1.2e-29 | 0 |
| 1/128 | 7.414e-10 | 5.1e-19 | 1.8e-14 |
| 1/64 | 7.356e-10 | 6.0e-16 | 3.7e-14 |
| 1/32 | 7.246e-10 | 1.6e-12 | 6.9e-13 |
| 1/16 | 2.101e-09 | 3.8e-09 | 1.4e-09 |
| 1/8 | 4.143e-06 | 8.4e-06 | 4.1e-06 |
| 1/4 | 1.833e-02 | 3.6e-02 | 1.8e-02 |
| 1/2 | 78.3 | 153 | 78 |
| 1 | 3.31e+05 | 6.5e+05 | 3.3e+05 |
The excess is linear in t at small t (1.8e-14 at 1/128, 3.7e-14 at 1/64: slope 2.3e-12 = 0.3% of \|F0\|, the slope error below) and takes off above 1/32: tail_c grows by 1.2e3 to 4e3 per doubling of t (about t^11), the excess follows it (0.4 to 0.5 of tail_c). Not t^2. B (nonlinear along dz), through the centre series' truncation tail.
Raising kc at the same points (dir_probe2): block 0 at t = 1/16: kc 300 2.67e-07, kc 400 2.10e-09, kc 600 7.006e-10, kc 800 7.007e-10 (the linear model (1 - 1/16) 7.472e-10 = 7.005e-10); at t = 1/8: kc 300 7.0e-05, kc 400 4.1e-06, kc 600 4.0e-08, kc 800 7.7e-10 (linear 6.54e-10, tail_c 5.9e-10). So F is linear along dz where the centre series is long enough, and the needed kc grows with t.
Where dz lives: centre data 1.55e-06 (p field: harmonics 40-159 at 1e-7; m field 3e-12), node data 8e-10 to 1.7e-09, horizon 8.3e-10, Delta 1.9e-11. The centre data of z0 are 64 at most; the Newton step puts its correction into the centre data's high harmonics (the only route to block 0), 1000x the correction of any node.

## 2. Directional check of the Jacobian (a = exact J dz from Solver.jvp, dd; b = -F0, which is J_f64 dz by construction of the step up to the solve; fd = (F(z0 + h dz) - F0)/h)
| block | max\|b\| | jvp vs b | fd 1e-3 vs jvp | fd 1e-4 vs jvp | fd 1e-5 vs jvp |
| 0 | 7.47e-10 | 5.0e-03 | 2.6e-12 | 2.6e-13 | 2.6e-14 |
| 8 (control) | 9.9e-20 | 7.4e-05 | 2.3e-03 | 2.3e-04 | 2.3e-05 |
| 16 (horizon) | 4.0e-20 | 1.085 | 1.3e-03 | 1.3e-04 | 1.3e-05 |
- The exact Jacobian and F agree (fd vs jvp falls with h in every block: the exact jvp is right). Block 0: f64 side differs from the exact J dz by 0.5% (jvp_max 7.449e-10 vs 7.472e-10): a full f64 step would cut block 0 by 99.5%, so A is a 0.5% slope error, not the stall (it accounts for the excess's linear part, 2.3e-12 t).
- Block 16 (horizon, \|F\| 4e-20): J dz vs -F0 differs by 108%. Not a cause of the stall (it is 1e-10 of block 0), but the f64 Jacobian (or the solve) is not reproducing -F0 there. Not traced; the horizon block's f64 columns are known to be the weak part (jac f64h exists for it).

## Forecast scoring (desk/predict_D3.35_M320_dirprobe.md)
1. B 85%: hit. Exponent p in 4..8: missed (about 11 between t = 1/32 and 1/8, tail_c's). Block 0 above 7.3e-10 at 1/16: hit. Above 1e-6 at t = 1: hit (3.3e5). Total = block 0 at every t: hit. Other blocks 3.3e-18 or less: hit. tail_c(1/16) in 1e-9..1e-7: hit (3.8e-9).
2. jvp vs -F0 in block 0 below 1e-3 (80%): missed, 5.0e-3. fd vs jvp below 1e-3 in block 0: hit; better at 1e-4: hit; not limited by dd rounding down to 1e-5. Control block 8 below 1e-2: hit (jvp vs -F0 7.4e-5; fd 1e-3 2.3e-3). Block 0 difference above 0.05 (A, 15%): did not occur.
3. Item 0: both block 0 at or below 1e-25, kc 100, node 0 x 0.0025 and 0.000313, tail_c below 1e-26: hit (I had read the metas before the node-0 values).

## Note recorded at t5's request (18:1x UTC)
J_f64 dz does not reproduce -F0 in horizon block 16: relative difference 1.085 (|F| there 4e-20). Not traced; it does not matter at this level (the block is 1e-10 of block 0). The J_f64 dz here is -F0 by construction of the step (the solve in double-double with the f64 LU), compared with the exact Solver.jvp.
