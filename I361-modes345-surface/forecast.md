# forecast.md (#361, #1326: modes of solutions 3, 4, 5 at D = infinity, every harmonic)

## G1. Written 2026-12-24 22:10 UTC, before any run

**Count of eigenvalues with Re lambda >= -0.1, |Im lambda| <= omega, the exact 0, 1, 2 included.**

| solution | 1 (known) | 2 (measured) | 3 | 4 | 5 |
|---|---|---|---|---|---|
| count | 3 | 5 | 9 | 13 | 17 |

Basis, weak: third from the finite-D preliminary in the task (7 beyond 0 and the gauge mode at D 58); fourth and fifth
assume the same step of +4. A count of 7, 9, 11 (step +2, as 3 to 5) would not surprise me.

**Resolution.** The radius of convergence falls with the solution (0.07, 0.049, 0.036 for the first three in u), so
float64's conditioning gets worse. Second solution: errors 3e-7 at best. Forecast: the third meets 1e-6 and 1e-4 with
--tj; the fourth is marginal (1e-6 on 0, 1, 2 may fail); the fifth fails the 1e-6 bar in float64.

**Time.** Remake: third about 45 min, fourth 1 h, fifth 1.5 h, with two lanes of one thread. Centres (nk_point): 20 to
40 min each. Counts: 20 to 30 min a solution. Total 4 to 5 h of a 7 h cap (ends 2026-12-25 05:06).

**Memory.** conv_v at M 21, J 140 or M 25, J 120 about 4 GB (to be measured at a smaller size first).

## G2. Scored 2026-12-24 23:34 UTC

| forecast | result |
|---|---|
| third 9 | 7, not resolved |
| fourth 13, fifth 17 | not counted: no center |
| third meets the bars with --tj | missed: 0, 1, 2 within 3e-4 only |
| fourth marginal, fifth fails | neither reached a count |
| 4 to 5 h | under 2 h |
| conv_v about 4 GB | 2.0 GB at M 21, J 100 and 2.8 GB at M 25, J 100 |
