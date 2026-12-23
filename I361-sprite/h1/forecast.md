# forecast (written 2026-12-23 02:22 UTC, before steps 2 and 3)
Step 2 (exact tables of the tuned orders). Plan: rebuild the tuned tables inside the model of 10.10.4 from x_1 alone (lapses, s, the plain
recursion, and the constant c of x = x^p + c T^nu from the limit of R/T^nu by Richardson in 1/J), check it against the dump F17 for nu <= 17, then go on.
- How far: nu = 41 to 61 within an hour. Limit: precision of c, because |rho_inf| falls like |x_{nu,0}| (both about 1e-40 near nu = 41), so
  the tuning constant needs relative accuracy of the Richardson tail in 1/J, not bits; and J (about 400) for the lower tables. 600 to 900 bits.
- Law: the peak of |u_nu| is C r^nu with r between 0.3 and 1 (guess 0.55). The level at L0 = 100 falls faster (guess r = 0.2 to 0.3, near |q_nu|).
- Slack at L0 = 25 and 100: grows like 10^(0.5 nu) to 10^(0.9 nu) (the notes: 1e23 to 1e25 at nu = 41 to 99).
Step 3 (the bound). Odds that a crude bound closes for every nu, with every constant explicit: 10%. Most likely result: the induction in
(X_m, eps_m, d_m) of 10.12 has explicit end constants, and the head j < 2nu or the tuned constants |E_k|, |g_1| are the ones that grow faster than 2.5 per unit of nu.
Odds that a bound evaluated on the exact tables (using the tables, not a ν-uniform proof) dominates the true u at every nu I compute: 70%.
## scoring, step 2 (02:40 UTC)
Built the tuned tables from x_1 in 10 s to nu = 41 (forecast: 41 to 61 in an hour: it is faster by a factor 300). The tuning constant is
fit with rho_J times a series in 1/J, not a plain series in 1/J (the phase of rho_J turns with J). Matches the dump at 1e-21 for nu <= 17.
Peak rate per unit of nu at nu = 41: 0.184 (forecast 0.55: wrong, much smaller).
## scoring, step 3 (03:40 UTC)
- Odds 10% that a crude bound closes for every nu with every constant explicit: every constant is explicit (10.17.2), and it does not close for every nu: scored as forecast.
  The place that fails is not the one guessed (head, E_k, g_1): the zeta form of the backward recursion has no E_k and no (E2); the loss is Lambda_nu of B9 (the true j^2|rest| is 8e-4 of it)
  and the rate of the bound (x2.9 per unit of nu) against Ymax at fixed L0, which needs a rate between 0.0925 and 0.0961.
- 70% that the bound dominates the exact tables at every nu computed: yes, every gate, by >= 18 at the peak, 25 / 6.4 / 4.6 at L0 = 25 / 100 / nu.
- Not forecast: with the proved bound as the late level (Crude at L0 = 148, 240) the arb majorant table is <= 0.0092286 per step to nu = 151 with levels <= 1.4e-4 of X_nu(0): H1 is not needed there.
