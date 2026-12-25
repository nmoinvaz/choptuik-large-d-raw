# Forecast, written 2026-12-25 00:52 UTC, before any code change or any solve in W and eps

Read from the states D3.003 ... D3.03 (prof.py): mu 0.1134 (3.003), 0.1148 (3.005), 0.1182 (3.01); Delta 1.9411, 1.9782, 2.0646.
max_t |W| at xi = 0.05 / 0.4 / 0.9: 0.063 / 3.59 / 0.37 (3.003), 0.082 / 3.01 / 0.37 (3.01).

1. **Equations (hand derivation, to be checked symbolically).** With n3 = eps^2, n2 = 1 + eps^2 and W = eps w, every
   term is regular. The W row is xi W' = -n2 W - xi R1t / (8 mu) with R1t = eps R1 =
   2 eps W^2 + 2 eps^3 d2^2 - 4 n2 W s2 + 4 s3 W + 4 eps d3 d2 - 2 eps (s4^2 + d4^2).
   At eps = 0: R1t = 4 W (s3 - s2). The W row is LINEAR AND HOMOGENEOUS in W.
   So the centre series gives W = 0 at every order (the source of W_1 is eps times fields), and an ODE of
   first order with W(0) = 0 and a regular centre has only W = 0. The light cone gives W(1)^2 = -c, c as in LOW_D_LIMIT.
   Matching at the nodes then needs c = 0 at the horizon.
   Prediction: **a solution at eps = 0 with a regular centre has W = 0 everywhere**, it is a solution of the plain D = 3
   system with c = 0 (the horizon condition), and the Jacobian of the W row has the square-root singularity d sqrt(-c)/dc
   at c = 0. The limit D -> 3 of the walk (W about 0.2 to 3.6, not 0) then has a non-uniform layer at the centre,
   or does not exist as a regular solution.
2. **Symmetry (eps, W) -> (-eps, -W)** leaves every row unchanged except the W row's sign, and keeps w = W/eps. It maps the
   branch at +eps to the branch with w of the other sign (the other root of the cone quadratic), not to itself, unless W(0) = 0.
   So it does not forbid odd powers of eps in Delta when W(0) is not 0; it forces Delta even when W(0) = 0.
3. **Newton at eps = 0 from the extrapolated start (W ~ 0.2 to 3.6): probability 65% it does not reach a root with W far from 0**
   (it either goes to W -> 0 slowly with |F| not at the floor, or stops with a constraint above 1e-3). 20% it
   converges to the plain D = 3 root (W = 0, c = 0) or a false root (constraint 0.1 to 1). 15% a W ~ 0.2 to 3 root
   with a small constraint.
4. **Numbers if a root with W far from 0 exists:** Delta(3) = 1.94 +- 0.10, mu = 0.1115 +- 0.003 (linear in D: dmu/dD about 0.65 between 3.003 and 3.005),
   max |W| 3.6 to 4, dDelta/deps = 0 if Delta is analytic in D - 3, else of order 1 (the fits cannot exclude 1 to 2).
5. **Harmonics:** decay 0.47 to 0.50 per harmonic, so M = 96 (top harmonic 48) gives top-quarter residue 1e-8 to 1e-10 at W = 0.5 amplitude;
   128 points are needed for 1e-12.
6. **Solves in W at eps = 0.01 to 0.05 (D 3.0001 to 3.0025) are legitimate states of the old system:** I expect them to converge with 96 points
   and the constraint 1e-9 or below (D 3.003 has 1e-10), as the walk at 3.003 did, but with W at xi = 0.05 falling or the
   centre layer showing up as a rise in the centre series' last terms (tail above 1e-22 at kc 80).
7. **Tests of the new variables at D 3.01 and 3.003:** convert the state, |F| at the floor (3e-28 or below), Delta equal to the old to 26 digits
   (the conversion is done in double-double, sqrt in double-double).
8. **Build time:** the quick profile with large-sizes 10 to 15 min; one M = 96 f64-Jacobian Newton solve 3 to 6 min on 4 threads.

## Score (2026-12-25 07:00 UTC)

1. W row homogeneous at eps = 0, W = 0 and c = 0: right (33 symbolic checks; every Newton start at eps = 0 failed).
2. Symmetry: right (mirror residual 0.90 with the smooth cone root, 9e-30 with --root=sgn).
3. Newton at eps = 0 fails (65%): right.
4. Numbers if a root exists: moot; but the walk gives mu 0.136 at eps 0.0027 (not 0.1115), max W 9.3 (not 3.6 to 4), Delta rising, not 1.94.
5. Harmonics: M 96 enough to eps 0.03, 128 to 0.0045, 192 below, right in order of size; the constraint is 1e-6 at eps 0.0047 at M 128, worse than 1e-9.
6. Solves in W at eps 0.01 to 0.05 converge at M 96: right (constraint 1e-5 at 0.01, kc 120 needed at 0.029).
7. Tests at D 3.01 and 3.003: right, 27 digits.
8. Build time 10 to 15 min: wrong, 6 min.
