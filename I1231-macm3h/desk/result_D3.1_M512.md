# Result: D 3.1 M 512 pass 2 row (2026-12-10 21:31 UTC)
Run 20:08-21:30 UTC, tools/m_point.sh, log logs/D3.1_M512.log; the points row (out/lift_D3.1_M512_points.jsonl, tag lift1231m, written by solve_point) appeared at 21:30; I stopped the run (SIGTERM) before the lift's timing step. State: states/lift1231m_D3.1000_M512.npz.

| Quantity | Predicted | Row / log |
|---|---|---|
| \|F\| | 1e-28 to 2.2e-28 | 1.767e-28 (the call's start 2.13e-28; lam 0.125, max\|dz\| 5.6e-20); converged true |
| Delta | 2.7733107040822076 + -1.173049e-16 | 2.7733107040822076 + -1.17304911e-16; Delta(512) - Delta(384) = -3.78e-18 (M 384: -1.13522544e-16) |
| Row seconds | 6000 (4500-8500) | 4910.6; the call 2394.6 s, the rest the LU refresh |
| Steps | 1260-1280 | 900 (missed: the plan from the ckpt state at tol 1e-30, hmax 0.05 gives 900, not the ckpt's own 1269) |
| Peak RSS | 6 GB (5-8) | 5673 MB (row maxrss); watcher peak over the tree 5.41 GB; cpu about 670% |
| tail_c, tail_h, dDelta_est | - | 1.9e-51, 8.8e-47; +1.6e-29 (an estimator, not a bound) |
Pivots 6.8e-5 .. 10.6.
