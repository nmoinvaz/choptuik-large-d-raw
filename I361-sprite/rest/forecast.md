# Forecast, written 2026-12-22 05:36 UTC before any run of route3_rest.py (only the stored inputs' X_m were looked at:
# X_m = sup |x_m,l|/t_l = 1, 0.107, 0.0109, 9.8e-4, 7.7e-5 for m = 1..9, from out361c/dump_K11_J800.json)

1. The coordinator's suggestion is right for the lapse: |g^(k)_i| <= G_k t_{i-1}/i with G_k a polynomial in the X_m
   (power of i checked: e_i/(2i), nested term has an extra 1/r). It needs one change: the i = 1 term must be bounded
   apart (|g_1| <= gamma_k, no factor 2 + t_1), otherwise the a-priori bound of Ss_{m,l} is ~60x too big and Y_m = X_m + ς_m
   grows like ~2.5^m. No term of Ss_j, Sd_{j+1} fails to fit.
2. B8 holds at every (nu, k, i <= 800): worst actual/bound between 0.05 and 0.6 (tight at i = 1 for k = 2).
3. B9 holds at every nu = 3..11, j0 <= j <= 798. Worst actual/bound between 1e-3 and 0.3 (bound is built with t_{j+1},
   the actual rest at tuned nu is smaller by the weight rho). Theta_s 4..10, Theta_d 2..4 (J0 = 10).
4. C^rest_nu (with the factor rho-bar_nu = |rho^1_{j0}|): 1e-4..1e-2 at nu = 3, FALLING with nu (slope of ln C against nu
   between -1 and -3). Without the rho gain: falls like ~0.7^nu (G_k ~ eps*^-k, pole of 1/(1 - c_S tau Gamma) at eps* ~ 1.3-1.5,
   X_m falling geometrically). So no growth, c < 1 << e^{0.736}. If the a-priori Y (from X alone) is used with the crude
   i >= 2 near-end bound, C would grow; with exact sups for small l it should not.
5. True sup j^2 |DR_j / K_nu| over [J/2, J): 1e-5..1e-6 level (sec. 10.8: 2.6..3.2e-6 x X-bar-late x nu). The bound is
   above it by 2+ decades at nu = 3 and the gap grows with nu (the bound does not use the cancellation, rest is only a part).
6. Times: constants < 2 min; amp run K = 11, J = 800 ~ 7 min + checks ~ 5 min.
