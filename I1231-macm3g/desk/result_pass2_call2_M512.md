# Result: call 2 from the checkpoint, D 3.06875 M 512 (2026-12-10 20:03 UTC)
The converged state is states/lift1231h_D3.068750_M512.npz (the ckpt was consumed). Run 18:21-20:03 UTC, tools/h_pass2.sh (--it_max=1), log logs/D3.06875_pass2call2.log; the points row (written by solve_point, out/lift_D3.06875_points.jsonl, tag lift1231h, M 512) appeared at 20:03 and I stopped the run (SIGTERM, rc -15) before the lift's own timing step.

| Quantity | Predicted | Row / log |
|---|---|---|
| \|F\| | 2.1e-26 (2.0-2.2e-26) | 2.089e-26 (the call's start 2.09e-26; lam 0.000977, max\|dz\| 3.19e-13) |
| Delta | 2.610334178842134 + 7.9e-17 | 2.610334178842134 + 7.9107e-17 (Delta(512) - Delta(384) = -1.70e-15) |
| seconds (row) | 6100 (5000-7500) | 6076.2; the call 3075.6 s, the rest the LU refresh |
| peak RSS | 7 GB (5-10) | 6071.6 MB (row, the process's maxrss); watcher peak over the process tree 5.80 GB, alive through the factorization |
| steps, converged | 1133, true | 1133, true |
| dDelta_est | - | -1.48e-28 (an estimator, not a bound), tails tail_c 1.2e-59, tail_h 6.7e-92 |

The row's t_call_its is 131.9 s, t_res_its 125.6 s, t_jac_its 0.2 s, t_lu_its 5.9 s, against the call's 3075.6 s: the call's own accounting does not cover the line search (about ten residual evaluations at lam 2^-10) nor the Jacobian, which I did not look into; I report them as logged. Pivots 1.4e-11..1.7e2.
The row is the tool's own (converged, F < accept 1e-25 after one call of a resumed run), not floor_stop's: floor_stop needs two step records and a resumed solve_point starts with none.
