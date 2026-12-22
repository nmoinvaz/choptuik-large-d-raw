# Forecast and bars for #364 "held inputs" (f1 and B8's data at M = 3)

Written 2026-12-22 06:41 UTC (file mtime; an earlier draft of this line said 06:44, wrong), before any M = 3 run of any script of this task (exploratory ones included) and before
any M = 1 run of the new script `n0_held.py`. I read B3_scope.md, B5_inner.md, B8_constants.md, P7_scope.md 4.4,
`n0_levers.py`, `b5_numeric.py`, `b5_bounds.py`, `b5_jump.py`, `b8m_formal.py`. M = 3 numbers that already exist in the
repository (n0_inner's M = 3 rows at u* >= 0.0081, Z_max(3) = 0.0027738) are not new runs of mine.

## What is measured, and the definitions

- lead(M): B8's leading (H8) data, delta_Phi = max|phi_1|, delta_C = max|[F^2]|, delta_vt = 2 delta_C (first_order_jet.py).
- d0(M): the light-cone gauge offset |c_5(0)|_1 of the formal series with c_k(1) = 0 at all orders (K = 4), the actual
  size of what Lemma LC bounds by d0 = 3.59e6 at M = 1.
- h(M): the actual remainder constants of the series in the c(0) = c^K(0) gauge, sup over the sector of
  |V_5|/(1+|x|)^10, |S_5|/(theta (1+|x|)^10), |c_5|/(1+|x|)^10 (l1 over harmonics), against the certified h_V, h_S, h_c.
- dPhiR(M, L): the remainder part of delta_Phi on the inner arc |x| = n^0.3, from the order-5 coefficients, at ln n = L.
- f1(M, Z): x_Phi from B5(1)'s super-solution method, rebuilt in double precision from the sampled L(Z) of
  b5_numeric.py plus sampled forcing (R_Phi, R_C, T_F) and the data delta, divided by the actual x_Phi sum of
  n0_inner.py at u* = Z cos(kappa 0.3). At M = 1 the certified value is 80733 / 166.07 = 486.
  The method needs a Perron root of L below 1, so it has no value above Z_max(M).

## Bars for the planted checks at M = 1 (fixed now)

| check | pass criterion | its must-fail mutation |
|---|---|---|
| lead | phi_1 and [F^2] from first_order_jet agree with b5_data.log (74.9299 +- 15.7144i, 3.23125) to 1e-5 relative | `--mutate=lead_sign` flips the gauge sign of [F^2] |
| d0 | 3.6e2 <= |c_5(0)|_1 <= 3.586e6 (below the certified d0, within 1e4 of it) | `--mutate=d0_scale` multiplies it by 1e7 |
| h | for V, S, c: h_cert/1e4 <= h <= h_cert (h_cert at ln n0 = 73.89: 2.415e6, 6.270e6, 1.666e5); and the |x| -> infinity limit of each equals the top-degree coefficient of the certified inner series (series_arb) to 1e-6 | `--mutate=h_scale` multiplies the order-5 series by 1.01 (limit check) and `--mutate=h_cert` replaces h_cert by h/10 |
| dPhiR | at L = 45 and 50 (light-cone gauge): cert 180.1 - 76.56 and 114.7 - 76.56 (P7_scope.md 4.4.7); actual <= cert and cert/actual <= 1e3 | `--mutate=d0_scale` |
| f1 | for each of the five right-hand sides of the super-solution (forcing, unit data P, Phi, C, vt) the sampled x_Phi (max over harmonics) lies in [cert/3, 1.01 cert]; cert from b5_bounds_k0.3_Z0.0085.json | `--mutate=no_forcing` (forcing zero: forcing row must fall below cert/3) and `--mutate=jac4` (Phi <- P entries x4: no contraction, must fail) |
| Z_max | Z_max(1, 0.3) in [0.0090, 0.0100], Z_max(3, 0.3) within 1e-4 relative of B3_scope.md 7's 0.0027738 | `--mutate=jac` of b5_numeric (already exists) |

## Forecast at M = 3 (centre p^ of A(3)); range in brackets is the 90 % range I would accept as "as expected"

| quantity | M = 1 | forecast M = 3 | reasoning |
|---|---|---|---|
| delta_Phi = max abs phi_1 | 76.56 | 150 (90 to 300) | the x_Phi actual of the +-1 harmonics doubles from 83 to 175 (B3_scope.md 10.4) |
| delta_C = max abs [F^2] | 3.2313 | 3.7 (3.3 to 4.3) | A^2/2 with A = 2.726, F_3 small |
| d0 ratio M=3 / M=1 | 1 | 100 (10 to 3000) | series coefficients carry powers of Omega = M omega: 3^5 = 243 at order 5 |
| h ratio M=3 / M=1 (V, S, c) | 1 | 100 (10 to 3000) | same |
| ln n of (H8)(ii) in the light-cone gauge, L_H8(3) | 45 | 70 (55 to 90) | M = 1's certified delta_Phi(L) falls like e^{-0.2 L}; times h ratio 100 is +23; the data margin is smaller (150 of 200), +4 |
| Perron root of sampled L at Z = 0.0125 | 0.937 at 0.0085 | above 2 (1.5 to 10) | Z_max(3) = 0.0028 |
| f1(3, Z = 0.9037 Z_max(3)) | 486 | 1500 (300 to 15000) | more harmonics and stronger loops in the majorant, same distance from Z_max |
| f1(3) / f1(1) | 1 | 3 (1 to 30) | |
| ln n0(3), nothing held, best Z_b | ln n0(1) = 45 | reading inv: 72 (60 to 100); reading r: 75 (65 to 100) | the larger of the lever-(a) row with f1 and L_H8; both near 70 |
| growth ln n0(3) / ln n0(1) | 1 | 1.6 (1.3 to 2.2) | B8's floor and the lever row are close |

Which input dominates (forecast): B8's (H8)(ii) floor, then f1, then nothing else (B7's margin is measured in 11).

M = 5 (only the cheap items, lead, d0, h, dPhiR): delta_Phi(5) 200 (100 to 500), h ratio M=5 / M=1 3000 (100 to 1e5).
f1(5) is not forecast and is run only if time remains.

## Addendum, written 2026-12-22 06:45 UTC, after the M = 1 planted runs and before any M = 3 run

M = 1 results of `n0_held.py check` (raw `check_M1_*.log`): lead passes (4.5e-6, bar 1e-5); d0 = 1.227e5 (cert bound 3.586e6, 29 below);
h = (5.25e4, 1.77e5, 2.35e4) against (2.41e6, 6.27e6, 1.67e5) (46, 35, 7 below); top-degree moduli agree with series_arb exactly in
doubles; the residual exponents of the original model are 5.00 and 4.00; sampled Perron root 0.9371 at Z = 0.0085 (the stored
0.9371). Two bars of the table above failed at M = 1 and were changed here, after seeing M = 1 and before any M = 3 run:
1. f1: the forcing row's sampled x_Phi is 3121 against the certified 1.537e4 (ratio 0.203, bar was 1/3). Cause: the sampled
   R_Phi is 43.2 against the certified 91.6, and the certified Lambda 0.9664 against 0.9371. The other rows are 0.41 to 0.63.
   The lower bar is now 1/10 and the upper bar 1.01 is kept (a sampled sup cannot exceed an enclosure). Total at u* = 0.0081 with the
   certified data: sampled majorant 32108, certified 80733, so the certification slack is s(1) = 2.51 and the intrinsic
   f_samp(1) = 32108/166.07 = 193.3. The transfer I will use: f1(3) = s(1) f_samp(3), a conjecture (the slack is M-independent).
2. dPhiR: the planted bar "certified R-part / actual <= 1e3" fails by 5e7 (actual 2.0e-6 at L = 45, certified 103.5). Cause: the
   certified bound of the derivative x R_S' is h_S rho^K (it loses a factor 1/rho against the actual ~ rho^(K+1)), so the
   certified (H8)(ii) threshold is not set by the actual remainder. The bar is dropped (actual <= cert stays), and B8's floor at
   M = 3 is forecast by scaling only: R_cert(3, L) = g R_cert(1, L), g = h_S,actual(3)/h_S,actual(1) (S dominates the derivative).
New forecasts: h_S,actual(3)/h_S,actual(1) = 100 (10 to 3000) (as in the table); f_samp(3) at u* = 0.0024 (Z = 0.9057 Z_max(3)):
600 (150 to 6000), so f1(3) = 1500 (400 to 15000); Perron root at Z = 0.0125: 3 (1.5 to 10).
