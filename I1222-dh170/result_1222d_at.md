# R-At (Amendment 4, A's pc with the true-residual stop), D 10000, kfreeze 23

Unit i1222d1, 23:15:16 to 00:25:09 UTC 8-9 Dec, code wip/i1222 63076f18, pc d5b4b553, central 2^-140 judge, target 1e-30.
Checker `check_1222d.py --raw=. --at`: R1 R3 C1 C3 PASS (`at_1222d.out`).

| item | value |
|---|---|
| GCR products | 6 (A: 5) |
| judges | 2, both at the central 2^-140 operator |
| judge 0 (product 5) | rr 2.871e-32, rho 1.752103373447e-22 (A's recorded 1.75210337344705e-22), r replaced, rr_after 1.256e-24, update 2.358e-15 |
| judge 1 (product 6) | rr 1.393e-35, rho 2.046258e-35, passes, no replacement |
| trueres of the saved step, central 2^-140 | rho 2.046258e-35 (max-norm 1.648e-35) |
| same at 2^-130 | 2.0462571e-35 |
| same with the solve's forward 2^-210 product | 1.105e-22 |
| pending dDelta | -4.9586998693597804e-27 |
| A's | -4.958699869359814e-27 |
| difference (AtA, trueres) | 3.387e-41 |
| \|J(s_At - s_A)\|/\|F\| | 1.752103e-22 |
| control s_At x 1.001 | rho 9.999999999998899e-4 against float(1.001) - 1 |

The quoted rho values are residuals at the central operator, relative to |F|; they are a measurement at one h, not an enclosure.

What it says: the true-residual stop moved A's step by a relative 1.75e-22 in the residual and changed the pending dDelta by 3.4e-41.
So with pc 23 the pending dDelta of A was already converged to the target. The 17-pc's -2.236e-26 is not explained by the stop of A's GCR.

What the judge and trueres share: the `Jvp` product, F and the state. They differ in the step and in h (2^-140 against 2^-130), not in the operator code.
