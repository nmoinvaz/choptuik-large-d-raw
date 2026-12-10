# Result: pass 2 from the new-node state, D 3.06875 M 512 (2026-12-10 18:20 UTC)
Run 17:29:48-18:20:40 UTC (killed by me at 18:20, 50.8 min), tools/h_pass2.sh, log logs/D3.06875_pass2.log, kernel 213ce8e13, 8 threads, f64 Jacobian, 1133 steps.

| Quantity | Predicted | Measured |
|---|---|---|
| Call 1 cuts 2.1e-26 by 10x or more | 40% | No: |F| 2.10e-26 -> 2.10e-26, line search lam 0.00195, max\|dz\| 7.60e-14 (pivots 3.7e-11..1.7e2) |
| Wall of call 1 | 1.97e3 s (1.7-2.8e3) | 3006.5 s (1.5x the prediction; 4000 s limit not reached) |
| Peak RSS | 7 GB (5-10) | not measured: the memory watcher was killed with the run; 1.7 GB seen at minute 28 (before the factorization) |
| Delta(512) - Delta(384) | -1.7e-15 | -1.70e-15 (state's Delta 2.610334178842134 + 7.9107e-17 against 2.6103341788421357 + 1.2997e-18; the one tiny step moved it by under 1e-30, dDelta -1.2e-31) |
| Final max \|F\| | 2e-26 unchanged (60%) | 2.10e-26 |

Stop: t5's floor rule (a cut under 10x with max|dz| <= 1e-12, below 1e-25 is an accepted floor) held after call 1, so call 2 (another 3000 s) was not run. Consequence: lowD_dd.solve_point's own floor_stop needs two step records, so it never wrote its row: out/lift_D3.06875_points.jsonl does not exist, and there is no "pass 2" record. The state after the accepted step is states/lift1231h_D3.068750_M512_ckpt.npz (max change from the start 1.5e-16 in one unknown; Delta unchanged). Case: the extra node does not free the step: the Newton direction at 2.1e-26 is still of norm 7.6e-14 and does not reduce the residual (a lam of 0.002 line search), the same behavior as dh370b's pass 2.
