# Forecast (written before runs)
Step 1 reruns: --check ~ 10-15 min (exit 0), --certify r=1e-200 ~ 9 min (passes, Delta enclosure same as note 13.4).

# Forecast for the radii (written 17:51 UTC, before any radii number)
Setting: NK / radii polynomial in R^10 x l1_h x l1_c at weights rho >= R (R = t_l 0.51, x_l 0.7), ||Y|| = 1.1e5.
- Tail block: Z1 tail = Lipschitz factor of T on orders > K0 at weight rho. Known at rho = R: 0.811 (h), 0.606 (c).
  Forecast: <1 up to rho about 0.55 (h), 0.73 (c); coupling of the tail into the 10 join rows (R/rho)^(K0+1) ||A|| small.
- Z2 = ||A|| C2. With an exact finite-order resolvent beta_N: ||A|| = ||Y|| ||S|| beta_N, forecast r_max ~ 1/(||Y|| beta_N C2)
  ~ 1e-10 to 1e-14 for beta_N C2 ~ 1e4..1e8 (true value by finite differences of J: ||Y D2F|| about 1e3..1e4, r_true ~ 1e-4).
- With only majorant bounds for the finite-order resolvent: growth (R/rho_plain)^K0 with rho_plain 0.46 (h), 0.44 (c):
  1e16 (h, K0 320), 1e124 (c, K 620): r_max about 1e-140 or below, i.e. no better than the 1e-200 box.
- Forecast of the verdict: Z1 < 1 reached (both series); r >= 1e-30 NOT reached rigorously, the block that stops it is the
  finite-order resolvent (I - D_y T)^-1 on orders <= K0 (3852 and 7452 unknowns), not Z1.
- D interval: delta limited by the divisors, not by r: sigma_min(L_27) = 0.0595 at D 50 falls with D (z fixed: 0.007 at D 50.2).

# Score (written after the runs)
- Tail block: forecast Z1 < 1 up to rho 0.55 (h), 0.73 (c). Measured lambda 0.930 (h, 0.54), 0.956 (c, 0.72): met.
- Exact-resolvent r ~ 1e-10..1e-14 from beta C2 ~ 1e4..1e8: wrong. Sampled beta_h >= 2.7e13 (divisor window k 20-30), beta_c 21.
- Majorant 1e16 (h), 1e124 (c): h within 200x of the sampled true value; c 1e126 too pessimistic (true 21).
- Verdict forecast (r >= 1e-30 not reached, finite block decides): met; the reason differs (window, not dimension).
- D: forecast divisors limit delta: met, pole at D* = 50.2759 (det L_27 = 0), found only because sigma_min(L_27) was 0.06.
- True Krawczyk radius forecast 1e-4 from FD: ||Y dJ||/r = 62..6.7e3, r_true 1.5e-4: met.
