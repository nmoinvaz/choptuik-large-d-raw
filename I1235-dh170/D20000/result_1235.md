# I1235 D 20000: result (written 2026-12-09 16:4x UTC)

Run: hp 63076f18, joint release h15-h23 at kfreeze 23 from `release_ls_h15_D20000.0000_step.npz` (blob 0936f744), new pc 23, GCR stopped on
the true residual (central 2^-140 judge). Started 04:23:34 UTC, solve ended 10:35:32 UTC, `trueres` ended 11:48:49 UTC. Wall 22318 s
(6.2 h of the 8 h cap), peak memory 20.87 GB (cgroup = RSS). The step is logged, not taken. The i1235a unit ended while the
network was down (08:10-16:38 UTC); nothing failed for lack of it.

| quantity | value |
|---|---|
| pc 23 formation (t_jac) | 15913 s (4.42 h; predicted 3.4 h) |
| GCR products / judges | 9 / 3 (judge at products 6, 8, 9) |
| judged true residual rho (central 2^-140) | 1.112e-19 (j 6), 4.629e-29 (j 8), 3.724e-38 (j 9) |
| trueres of step_final: rho central 2^-140 / 2^-130 / forward 2^-210 | 3.724e-38 / 5.983e-37 / 1.242e-19 |
| control, step x 1.001 | rho 1.000e-3 at all three (the judge sees a 1e-3 error) |
| converged pending dDelta (joint h15-h23) | +1.4022889772001928e-25 (9 products; dDelta at products 6-9 agree to 3e-13 relative) |
| first product (j 1, res 0.050) | +1.3389e-25 |
| recorded h23 pending (stalled recurred rr) | -1.8606329e-26 |
| ratio | -7.54 (sign flips) |

Pass rule P (rho <= 1e-20, judged central 2^-140): PASS, 3.7e-38. The forward 2^-210 reading of the same iterate is 1.24e-19, above 1e-20
(D 10000's R-At read 1.10e-22 there); the criteria fixed the central judge as the reading, and this is stated as the limit of the pass.
The prediction bins: reaches (p 0.85) came true; the value fell in the "more than a factor 3 away" bin (p 0.35).

## err the row would carry (arithmetic on the record's terms; no CSV change)

Record: err 5.5e-26, err_tail 2.298e-26 = h15 4.373e-27 + h17-run 1.8608e-26 + rem 6.98e-33.

| reading | err_tail | err | tail share |
|---|---|---|---|
| record | 2.298e-26 | 5.5e-26 | 0.418 |
| (a) h17-run term replaced by the joint's | 1.4460e-25 | 1.766e-25 | 0.819 |
| (b) h15 term dropped, joint's alone | 1.4023e-25 | 1.722e-25 | 0.814 |

err = 5.5e-26 - 2.298e-26 + err_tail(new). The h15 term (4.373e-27, a kfreeze-15 solve on the stale pc 13) is not recomputed here.

## What this shows and does not show

- Shows: at this state and system, a solve that reaches rho 3.7e-38 on the central 2^-140 judge gives +1.402e-25. The recorded solves that stopped on the recurred rr gave -1.86e-26.
  The first GCR product alone (+1.339e-25) is already far from the recorded value.
- Does not show: which value the D 20000 row should carry (t5 decides); that the taken h15 step (dDelta -2.88e-25, stale-pc solve, recurred-rr stop) was
  accurate: this run's size is 0.49 of it, and its true residual was not measured (outside the task); the h15 pending term; the step if taken.
- Shared with the solve: Jvp, F and the state. Differs: the judge's step size (2^-140 central against the solve's 2^-210 forward) and a fresh product.
