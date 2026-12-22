# Forecast and bars for n0_margin.py (#364, B7's margin at M = 3)

Written 2026-12-22 05:05 UTC (clock: `date -u`), after the M = 1 planted run and after two exploratory M = 3 runs made while
the script was being built. Those runs showed, before this file: the singular values of J at M = 3 (1.10e7, 1.07e7,
0.419, 0.233), the Schur complement's (0.443, 0.238), the tilt, chi of order 1e27, ||l~_nu||_1 = 5.9e-7 and 2.2e-6, r = 0.578,
and a first look at three boxes. They are NOT forecast; the rows marked "seen" below are recorded, not predicted. The rows
marked "open" were not seen when this was written.

## Bars (M = 1, from the certified run; each of mine must lie on the right side and close)

| quantity | certified | right side | close means |
|---|---|---|---|
| ||l~||_1 (sup over X_C) | <= 1.626e-6 | mine <= | within a factor 1.5 (the bound has (1 + eps_L) = 1.35 where the run has 1 + r = 1.05) |
| l~0 part | <= 1.139e-6 | mine <= | within 1 % (same formula, box radius 1.95e-4 relative) |
| ||J(X)^-1|| | <= 44.4 | mine <= | within 10 % |
| min over dX of |J_D|, h = 1e-9 | >= 2.63e-11 | mine >= | within 10 % |
| chi (b7_adjoint.json midpoints) | order 1e25, relative radius 1.95e-4 | inside the ball | relative 1e-6 |
| margin, n0_levers.py, u* = 0.0081 | 11.70 | mine <= (smaller bounds give a smaller margin) | within 0.5 |
| r(u*) | 0.0541 (b5_label_check.log) | | 1 % |

Checks that must be able to fail: chi against the forward transfer matrix and psi against chi psi (`--mutate=transpose`),
J against a central difference of g along the whole path (`--mutate=jac`, `dw`, `jstart`), l~ = l~0 (I + R~) + rest with the
rest under 10 % of l~0 (`--mutate=conv`), the Jacobian of the right-hand side against a difference quotient (`jac`).

## Forecast for M = 3

| quantity | forecast | status when written |
|---|---|---|
| ||l~||_1 | 1.5e-6 to 5e-6 | seen: 2.18e-6 |
| ||J^-1||_inf in p (raw) | 100 to 5000 | open |
| smallest singular direction of J | 0.2 to 0.6 | seen: 0.233 |
| min_dX |J_D| for the cube h = 1e-9 by the linear model | 1e-10 to 3e-10 | open (the linear model's validity: open) |
| the cube's linear model trusted? | no: the inner entries of J (1e7) vary over 1e-9 | open |
| Theorem A(3)'s box: min_dX |J_D| | 2e-11 | open |
| trusted box (max corner change of the Krawczyk matrix <= 0.5) | outer half-width 3e-9 to 3e-8 with inner 1e-16 | open |
| B7's margin, X(3) = tilted or singular box, reading r, literal norm | 11.0 to 12.5 (M = 1 measured value 11.3) | open |
| ln n0(3), f = 1, reading inv, at its best Z_b | 43 to 45 (was 44.0 with the held margin) | open |
| ln n0(3), f = 1, reading r, at its best Z_b | 66 to 68 | open |
| condition 2 of 10.9 (margin near M = 1's) | holds, within 1.5 of M = 1's | open |
| M = 5: margin | 11 to 14 | open |
