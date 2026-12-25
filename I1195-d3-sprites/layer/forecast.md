# forecast (written 2026-12-25 before any computation on the states)

Scaling. The rows are first order and quadratic. At small xi D^+- = +-d_t + mu (1 +- xi) d_xi -> +-d_t + mu d_xi, so
(t, xi) -> (t/l, xi/l), omega -> l omega keeps the quadratic terms and the 1/xi terms (both ~ l^2) and drops the terms linear
in omega with a constant coefficient (mu omega, n2 W, ~ l). If the layer obeys the quadratic part alone, height ~ l and
width ~ 1/l in BOTH t and xi: height x width = const in each coordinate.

Hypothesis A (a point in (t, xi)): d3(t,0) max ~ eps^-0.38 (the note) asks for widths ~ eps^+0.38 in t and in xi.
  From eps 0.0332 to 0.0026 the widths fall by (0.0026/0.0332)^0.38 = 0.38 (so by a factor 2.6, as the height rises).
  At M = 128 a t-width of 0.38 x w(0.033) must still be >= 4 grid steps (dt = 0.049) to be resolved.
Hypothesis B (a strip at small xi, width in t of order 1): the growth is carried by xi alone, t-width stays constant.

Forecast: A, with probability 0.55. Local exponent of the xi-width between neighbouring eps: +0.38 +- 0.2; of the t-width the same
+-0.3. Collapse (field x width against scaled coordinates) of the last four eps: spread of the scaled peak below 15% (A) ;
the collapse with another field's widths worse by a factor 2 or more.
Step 4: the reduced system is the D = 3 plain quadratic system in the scaled variables without mu and n2 terms. I expect NOT
to have a solution I can name (probability 0.75). The outer W = a/xi with a^2 = 8 mu^2 will not appear for xi < 0.3.
Step 5: the growth of int (s2 - s3) dxi sits at xi below 0.3 (probability 0.8).
Step 6: only if an exponent is derived. Probability 0.25 that it is. If done, expect a miss > 1e-3 on the four Delta.
Step 2: the integrator lands on the stored node to 1e-8 (relative to the field's max) for eps >= 0.005 and to 1e-6 below.
Time: about 3 h of the 5. 

## Score (2026-12-25 07:04 UTC)
- Point, not a strip: right (d3: hw_t 0.47 of 2 pi, hw_xi 0.057 at eps 0.00247).
- Widths eps^+0.38 in t and xi: wrong in size. Overall 0.22 (t) and 0.15 (xi); the last interval 0.64 and 0.28.
- Collapse of the last four, spread below 15%: right (13.5% in t, 7.4% in xi, spaced four; 3.9% and 1.2% for the four lowest).
  Other-field widths worse by 2x: only for W and s2 in t; not in xi.
- Step 4, no named solution; a/xi absent: right.
- Step 5, growth at xi < 0.3 with probability 0.8: wrong. 84% of it sits at xi 0.3 to 0.5.
- Step 6 not run (probability 0.75 of no derived exponent): right.
- Landing: better than forecast (2.8e-10 at most, 3.4e-11 below eps 0.0031).
- Time: forecast 3 h, took about 0.6 h of the sprite clock (06:29 to 07:05).
