# I1231-macm3h: low-D lifts D 3.1 M 512, D 3.175 M 384, D 3.35 M 320 (order of 2026-12-10 20:05 UTC)

Machine: macm3 (MacBook Air M3, 8 cores, 24 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231
Code: ~/Source/choptuik-i1236m3 (commit 213ce8e13 = main's kernel, hp built 2026-12-10 16:12 UTC), venv ~/Source/venv-macm3-i1236; tools from I1231-macm3g (block_content.py, run_point.py, extra_row.py new).
Inputs: dh370's states copied unchanged (cmp against git show origin/main:I1231-dh370/states/..., all 5 identical).

## 1. D 3.1 at M 512: the cause first (2026-12-10 20:08 UTC)
dh370's points: pass 1 M 512 |F| 4.1e-22 (2063 steps, 40548 s); pass 2 stopped by the line search at 2.133e-28 (45068 s), "not converged" only because the old rule accepted below tol 1e-28. The ckpt of that pass 2 (iteration 2, 1269 steps) holds 2.133e-28.
- tools/block_content.py and tools/extra_row.py on the stored states (desk/block_content_*.txt, desk/extra_row.txt): the largest entry of the ckpt's residual is the extra row (the phase row, sum_j w_j p1_j), -2.13e-28; every block is under 1.1e-29 (block 6), the centre block 2.1e-32, the horizon block 4.0e-30, tail_c 3.7e-57, tail_h 8.8e-47. The M 384 state's 9.9e-29 is the same row (blocks under 9.4e-30).
- The pass-1 state's 4.1e-22 is the horizon block (block 19, m field, harmonic 23) with tail_h 8.8e-47: pass 1's own tolerance, not a series floor.
- So neither a horizon-series ks nor a node at x0/2 or 0.95 (already there: nodes 0.000313 .. 0.95, 19) applies; the series tails are far below. The "failure" is the acceptance rule. Smallest pivot at M 512 pass 1: 6.8e-5 (M 384: 8.5e-5), far from the 1e-9 of D 3.04315: no tilted chart.

Result (2026-12-10 20:08-21:30 UTC): points row |F| 1.767e-28, Delta 2.7733107040822076 + -1.17304911e-16, Delta(512) - Delta(384) = -3.78e-18, 900 steps, 4911 s, peak RSS 5.67 GB (row) / 5.41 GB (watcher). desk/predict_D3.1_M512.md, desk/result_D3.1_M512.md.
