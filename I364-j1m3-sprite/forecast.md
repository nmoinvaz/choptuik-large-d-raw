# Forecast, Part 2 step 1 (written before any M = 3 path run), 2026-12-23 06:46 UTC

Quantity: the growth factor e^E of the sup-coefficient Volterra bound for W along gamma' (ray at arg z = pi/2 + 0.3 from
|z| = 0.002, spiral with c = 0.03), M = 3, kappa = 0.3, double precision, sampled sups, forcing/data of B5(1) (n0_held).
It is the growth beyond start data and forcing, i.e. the factor the fast mode would cost (e^130 on the real axis).

| target t | 0.0045 | 0.006 | 0.0072 | 0.00855 |
|---|---|---|---|---|
| E forecast (range) | 2 (0.5-6) | 4 (1-10) | 6 (2-14) | 9 (3-25) |

Reason: the slaved loop gain per unit length is about gamma_PhiP f1/2 + ..., Perron root of B5's L at M = 3 is 1.96 at
Z = 0.0085 (B3_scope 13), and E is about that root times 2 to 4 (path 2.7 u*, spiral kernel weaker near the real end).
Above 60: no. The flow bound of B3_scope 13 at u* = 0.0081 is 31 x the actual sum x_Phi/u* (about 500): about 1.5e4.
My total x_Phi at 0.0081 (start data x ~ 3e5 at z0, e^E): forecast 1e5 to 1e7, 10 to 1000 x the flow bound.
Bridges: at ln n = 82 two or three targets between s0 = 0.00265 and u* = 0.00855; at 89 two; at 100 two; smallest
ln n that closes: 60 (range 50 to 70), set by the pad on |W|/(m z) and G5, not by the fast mode.

## Score (2026-12-23 07:15 UTC)
- E: forecast 2, 4, 6, 9; got 12.6, 14.4, 16.9, 18.9 (E_vol, spiral inside D). Three of four outside the ranges, all too low:
  the Phi <- Phi and Phi <- P loops dominate (dropping either takes 4 off), the sup coefficients are 4.5 times M = 1's.
  The constant-gain Groenwall (rho(R) times length) gives 9.9, 16.7, 43.3, 88.0, 84.6 at 0.0045, 0.006, 0.0072, 0.0081,
  0.00855: above 60 at the last two. Not forecast: the spiral must be steep (c = 0.23) to stay in lemma S's domain.
- sum x_Phi at 0.0081: forecast 1e5 to 1e7; got 7.7e9. The flow bound of B3_scope 13 is 1.6e4 (a start at z0 = 0.0005): 5e5 times.
- Bridges: forecast 3, 2, 2 targets at ln n = 82, 89, 100: got 3, 2, 2 (pad 5e-8). Smallest ln n: forecast 60 (50 to 70): got 52
  with 12 targets (50 fails).
