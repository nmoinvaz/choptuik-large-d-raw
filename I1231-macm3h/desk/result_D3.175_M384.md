# Result: D 3.175 at M 384 from the M 320 state (2026-12-10 23:05 UTC)
Run 21:31-about 23:30 UTC, tools/n_point.sh, log logs/D3.175_M384.log, rows in out/lift_D3.175_M384_points.jsonl (tag lift1231n; both rows are the tool's: "pass 1" and "pass 2 (re-planned)").

| Quantity | Predicted | Rows / log |
|---|---|---|
| Pass 1 | 2-3 calls of about 1300 s (1000-1800), steps 1350 (1200-1600) | 2 calls, 1633.0 and 1646.7 s, 1365 steps, start |F| 3.8e-10 (call 1 lam 1), end 6.51e-27; row 3316.8 s |
| Pass 2 | 3 calls of about 600 s (450-800), steps 620 (540-750) | 2 calls, 759.4 s (lam 0.25) and 751.2 s (lam 1), 606 steps; floor rule at 6.5e-27 -> 6.4e-27 (below 1e-25); row 2283.3 s |
| Row \|F\| (pass 2) | 1e-28 (3e-29 to 2.2e-28), at most 1e-25 | 1.785e-27 (missed by 8x; above 1e-25: no); converged true |
| Pass-1 \|F\| | 1e-26 to 1e-24 | 6.51e-27 |
| Delta(384) - Delta(320) | -2e-16 (-1e-15 to -3e-17) | -1.10e-19 (Delta hi 3.0333229496269682 both; lo -1.5347839385577e-16 against -1.5336791300934e-16): missed by three orders |
| Peak RSS | 4.5 GB (4-6) | 4401 MB (row maxrss; pass 1 4356 MB) |
Pivots: pass 1 1.4e-4 .. 10.8, pass 2 2.0e-7 .. 9.2 (the smallest pivot is lower than at M 320). tail_c 1.2e-57 (pass 1), 2.9e-39 (pass 2: larger, but 1e12 below |F|); tail_h 3e-218; dDelta_est +2.0e-28 (an estimator, not a bound); sens_max 70.
Reading: M 320 -> 384 moved Delta by 1.1e-19, so the M 320 state's Delta (err 1.9e-15 against M 256) was good to about 1e-19. The residual floor at M 384 is 6.4e-27 (at M 320 9e-29): above tol, below the acceptance.
