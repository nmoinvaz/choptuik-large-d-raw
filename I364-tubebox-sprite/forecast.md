# Forecast (written 2026-12-23, before the tube code runs)

- Part 1: F and rho at the centre come from the lowest nonzero order of the residual numerators, k = N = 44 (p, v rows) and
  N - 1 = 43 (c rows); order N + 1 is about 10 times smaller. Of the box run's 2.2e28 b about 99.99 percent is wrapping
  (the ball over the box multiplies every series coefficient's radius into the cancelling products); the real first
  derivative is ~1.5e15 (sampled: 1.4e15 to 2.0e15 b).
- Part 2: R1 (sum of |d/dp_i| over the four parameters, rho units, b-coefficient) = 3e15 (range 1.5e15 to 8e15). The sampled
  value 1.4e15 to 2.0e15 is a corner value, so the sum of absolute values should be 1x to 4x it. R2 (second order, rho units
  per b^2) about 1e17 to 1e19, so b^2 R2 is negligible at 1e-9 (<= 1e3) and at most 1e5 at 1e-7. Contraction over the box stays
  0.9936 to 0.9940 (box run: 0.99357 at 1e-9, 0.99392 at 1e-7).
- Wall time of the TM run: 1 to 10 minutes at K = 2.
- Part 3: with tube factor rho/339 (about 1e4 at 1e-9) the flow closes: ||(I+R~)^-1|| about 1.1122, Sigma about 1.5765.

# Scored / new forecasts (2026-12-23 ~14:35)
- Scored: R1 forecast 3e15 (1.5e15 to 8e15): got 2.726e15 as sum of |d/dx_i| and 1.960e15 as the largest corner value (the
  tube is then within 1.2e-4 of the largest sampled rho). R2 forecast 1e17..1e19: got 9.3e16 (near the low edge). Wall time forecast 1-10 min: 8 s (K = 2), 27 s (K = 3).
  Contraction 0.9936 to 0.9940 forecast: 0.993566 at 1e-9 and 1e-7 (right).
- Flow runs (u* = 0.00855, z1 = 5.0429e-4, fine pieces as the review): two processes (b = 1e-9 with tubefac 5781, b = 1e-7 with 578000), each
  12 to 16 min (the review's box runs took 11 min with 4 jobs at a time). Forecast: ||(I+R~)^-1|| <= 1.11218 (1e-9) and 1.11233 (1e-7);
  Sigma 1.5765; radius of I+R~ 7.9e-7 and 7.9e-5 as the review's (the tube enters only at 1e-17 there).

# Scores (date -u 2026-12-23 14:5x)
- Part 1 forecast: order N carries F (right: 98 percent of the first three orders); wrapping "99.99 percent" (right: 99.99999999999);
  real first derivative about 1.5e15 (got 1.96e15 as the largest corner value, 2.73e15 as a sum of absolute values: the task's
  1.5e15 was the sampled lower end; the sampled maximum is 1.96e15, so my forecast was low by 1.3x).
- R1 forecast 3e15 (range 1.5e15 to 8e15): right, in range (2.73e15 sum, 1.96e15 corner). R2 forecast 1e17 to 1e19: got 9.3e16, just below
  (miss, harmless: b^2 R2 is 0.09 at 1e-9). Remainder: not forecast; b^3 wrapping 229 at 1e-9 with K = 2.
- Contraction forecast 0.9936 to 0.9940: got 0.993566 at 1e-9 and 1e-7 (right). Wall time of the tube 1 to 10 min: 8 s (K = 2), 27 s (K = 3) (miss, 10x faster).
- Flows: forecast 12 to 16 min each with two processes: 673 s and 674 s (11 min; right to the low side).
  Forecast ||(I+R~)^-1|| 1.11218 / 1.11233: got 1.112180 / 1.112328 (right). Sigma 1.5765: got 1.576530 / 1.576645 (right).
  Radius 7.9e-7 / 7.9e-5: got exactly those (right).
