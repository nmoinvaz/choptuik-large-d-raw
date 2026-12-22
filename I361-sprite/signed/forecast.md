# forecast.md (#361, route3_signed), written before any new computation (2026-12-22, see start.txt)

Structure, by hand (to be tested on the tables):
- dem_j = sum_k E_k (x_{m,j+1}/T_{j+1} - x_{m,j}/T_j) is an exact discrete derivative. Summed over 0 <= j < J it gives
  sum_k E_k x_{m,J}/T_J - sum_k E_k x_{m,0}/T_0. The second part is exactly the "sum E x_{m,0}" of the formula for x_{nu,0}.
  So summation by parts removes the 100x-larger term exactly, and x_{nu,0} = -sum_j (near_j + rest_j) - (boundary at J).
- The boundary at J is rho_J sum_k E_k u_m(J) -> -rho_J q_nu, which oscillates in log J. It is cancelled by the
  oscillating partial sums of the near end's 1/j parts (A_j = 0 is exactly this).

Forecasts (numbers or yes/no):
1. Route "by parts" (telescope dem, keep near + rest + boundary): the abs sum of near_j over all j is NOT small. I expect
   sum_j |near_j| to stay within a factor 0.3 to 3 of sum_j |dem_j| (0.88 X-bar at nu = 13), because the near end's 1/j lead
   is the partner of dem's 1/j lead. So by parts alone does not reduce the loss by 100; it removes only the head's constant.
   Rate of the best signed bound: 0.3 to 0.5 per unit of nu, NOT below 0.1932.
2. Route "generating function": F's equation does not close as a convolution. nu enters the kernels through a^nu, T^nu and
   rho^(nu) ~ l^{i w (1 - nu)}, i.e. as the operator eps d/d eps and a Mellin shift, and E = exp(-P(F)) is nonlinear in F.
   I expect: no closed equation for F alone on a disc; the equation is a differential-difference system in (eps, l).
   Pole at 116.79: not derivable from the lemmas; a rate below 0.1932 from this route: no (cannot be made rigorous here).
3. Route "signed envelope" (keep N1+M1 exact as a complex sum, bound the rest of the list by signed pairs N2+N3, M2+M3 with the
   exact 1/l coefficient of u_m, i.e. delta_m(l) = c_m/(l+1) + O(l^-2) with c_m exact): the cancellation among N2..M3 is in the
   1/l coefficient; each of c_m needs the connection constant of the lower order. I expect the gain per step to be below
   0.0373 for the end terms at nu <= 17 on the tables, but not provable for every nu with the lemmas as they stand because c_m's
   recursion has gain (nu-3)/8 (Lemma G1) unless the signs are kept.
4. Overall verdict forecast: the route fails to give a rate below 0.1932 as a theorem for all nu; what holds is a signed identity
   (summation by parts, exact) and a numerical-evidence step. First inequality that fails: the bound of |c_m| (the 1/l
   coefficient of u_m) in terms of the lower orders, because it is again (nu-3)/8 times the lower c.
Time: dumps 11 min (K=13) and 16 min (K=17) in the background; analysis scripts < 2 min each.

# Scored (after the runs; times from `date -u`, 2026-12-22)

1. By parts leaves loss 0.3 to 3 times sum|dem|, rate 0.3 to 0.5 per unit: MISS. After summation by parts the loss is 1.001 of |x_nu,0| at nu = 11, 13
   (sum|near| + sum|rest| over |x|, --sums) and the plain majorant's rate is 0.0961 per unit. The cancellation was entirely the de-mixing telescope.
2. Generating function: no closed convolution equation for F: HIT (nu enters the kernels as eps d/d eps; E = exp(-P(F)) is nonlinear). The pole of the
   majorant series is at x = 108.4 (from x_1) or 115.6 (from the tables); the true f_nu series cannot be read beyond its nine terms.
3. Signed envelope (keep the signs of the tails): gain per step below 0.0373 on the tables but not provable for all nu: PARTLY. The exact signed identity
   holds (Lemma S, 5e-40), the (nu - 1) of M2 is gone, but its majorant has the pole Gbar(eps) = 2 at rate >= 0.2172 > 0.1932: the route fails, by hand.
4. Overall: "no rate below 0.1932 as a theorem": HIT for Lemma S; MISS in that a different route (the plain recursion, no E) gives 0.0961 per unit
   numerically (arb for the majorant, certified), unproved for nu > 99.
   First failing inequality predicted "the bound of |c_m|, the 1/l coefficient of u_m, again (nu-3)/8": MISS; it is Pbar_2/r_max^2 = 0.876 > ln 2.
5. Extreme channels (k = 2, nu - 1) dominate X_nu(0): MISS (--shares: the middle channels carry 80 to 97% at nu = 19 to 99).
Time: dumps 624 s (K = 13) and 956 s (K = 17), forecast 11 and 16 min: HIT; analysis modes under 30 s each (forecast < 2 min): HIT.
