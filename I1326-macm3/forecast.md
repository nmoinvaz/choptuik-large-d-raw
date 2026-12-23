# Forecasts, task "x2 at seven harmonics" (times UTC)

## F1, written 2026-12-22 21:16: known-good control and x2 at M = 5
- Control: #1272's winding cell (1,1), 4 points, 1 process. r1 at (2.7170, 0.9990) equals the stored
  2.8047e-19 + 1.1196e-19 i to 5 digits or more; the cell winds +1; bilinear zero within 5e-5 of the stored
  M = 7 first zero. Time: about 250 s per evaluation here, 35-50 min for the cell.
- x2 at M = 5 in multiprecision (m7_zero_mp.py, rho 0.12, 2 evaluations): the full Newton step in (A, w) is
  below 1e-6, so p means what zeros.csv means by (A, w, B3, C3, B5, C5). Time: under 10 min.

## F2, written 2026-12-22 21:20: x2 at M = 7
- Tune at x2's M = 5 place with F7 = F5 (F5/F3): inner rows converge (H step at most 1e-14) within 6 evaluations;
  tuned |F7/F5| between 0.3 and 0.6, so #1027's rule drops x2 either way.
- F7 = 0 start: reaches the same tuned point, or fails in the rows from harmonic 5 up.
- Time: about 11 min per evaluation here (mm5 took 3 min), so 1 to 1.5 h per tune.

## F3 (2026-12-22 21:51 UTC): x2 M=7 tune at num_rate=4
- Time: ~200 s per evaluation (measured twice: 201, 202 s); the tune ends within 6 more evaluations (~20 min).
- Result: it converges, the H step continuing to fall (0.054, 0.025); tuned |F7/F5| 0.4-0.6, above 0.3, so x2 fails the rule wherever its M = 7 zero is.

## F4 (2026-12-22 22:23 UTC): locating x2's M = 7 zero
- F3 scored: converged after 4 more evaluations than forecast (10 in all at rate 4, 33 min); tuned |F7/F5| 0.490, inside 0.4-0.6.
- Tune at the linearized zero (3.4712, 0.2043): converges within 8 evaluations (30 min); |r1| there is below a third of its value at the M = 5 place; the full Newton step from it is below 0.015.
- The zero lies within 0.06 of the M = 5 zero (under the M 3 to 5 shift 0.0815), with |F7/F5| 0.45-0.6, so x2 fails on the ratio only.

## F5 (2026-12-22 22:30 UTC): winding grid at A 3.472/3.488/3.504, w 0.195/0.207
- F4 partly scored: |r1| at the predicted zero after 2 evaluations is 0.14 of its value at the M = 5 place (forecast: below a third).
- 320 bits (scored against no forecast): same r1 to 25 digits.
- Time: 2 to 5 evaluations per point at 170-220 s; 6 points on 2 processes in 30-45 min.
- Result: cell 0 (A 3.472-3.488) winds once, +1 or -1; cell 1 counts 0; bilinear zero within 0.004 of (3.480, 0.201).

## Scores (2026-12-22 23:57 UTC)
- F1: met. r1 matches the stored value, the cell winds +1, and the M = 5 full step is 4e-15.
- F2: the ratio met (0.49, inside 0.3-0.6). Missed: 14 evaluations in all, not 6, and about 3-6 min each, not 11.
  The F7 = 0 start did not reach the tuned point; it diverged.
- F4: met: the zero is 0.059 from the M = 5 zero (below 0.06), |F7/F5| 0.529. Missed: the tune at the predicted zero
  took 10 evaluations, not 8, and the zero is 0.026 from that point, not below 0.015.
- F5: missed on both results: cell 1 (A 3.488-3.504) winds, -1, and cell 0 counts 0; the bilinear zero is
  (3.4962, 0.1984), 0.016 in A from the forecast. Time met (30 min, 3-7 evaluations per point).
