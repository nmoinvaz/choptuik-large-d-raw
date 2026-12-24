# Forecast, M = 3 (written 2026-12-24 between 17:46 and 17:52 UTC, before any M = 3 series, amplitude or jump was computed)

## Linearization at the center

u = xi^2. A_0 = dH/dZ(0, a) has only the S rows, with value 1/2 (4-fold at M = 3). The next order in u gives the fast
solutions e^(-1/(2u)) u^(b+1) on Y (Y of the fast eigenvector is zero at leading order, delta Y = u delta G), with

    b = eig( -3/2 - i omega diag(mu) + T(C1) ),   C1 = [Y0 Y0]/4,   mu = -3, -1, 1, 3,

so the coefficients grow like 2^j Gamma(j + gamma), gamma = -(b + 1), and the jump is e^(-1/(2u)) (2u)^(-gamma) (...).
Check of the formula: at M = 1 it gives 1.731258 +- 2.495389 i at the stored off-zero point, which is the stored gamma.

Values at the stored M = 3 zero (A 2.726476, omega 3.881773), |D3| = 2 |F_3| = 0.1448 (zeros_by_M.csv; its phase is
not stored there, four phases tried, script forecast_lin.py):

| mode (by dominant harmonic) | gamma, over the phases of D3 |
|---|---|
| 3 and -3 (strong) | -3.212 to -3.237, -+ (11.08 to 11.28) i |
| 1 and -1 (weak) | -3.218 to -3.243, -+ (3.89 to 3.90) i |

## Which dominates, and how large the weak modes are

The four Re gamma differ by at most 0.031. So dominance is set by the Stokes constants, not by the exponents. The
harmonic-3 modes dominate at every j. The ratio of weak to strong amplitudes, about 1e-7, is given by the task; the
linearization does not give it. A strong mode's eigenvector has about 0.24 of its size on harmonic 1, so the jump of Y_1
is also dominated by the strong modes. The weak ones are about 4e-7 of the jump of Y_1 and 1e-7 or less of Y_3.

## At which order j the weak modes show, and the digits

They never overtake: with Re gamma differing by 0.03, j^0.03 cannot make up 1e7. They show once the strong modes'
large-order expansion is accurate to better than 1e-7. With |gamma| about 11.6 the first corrections are of relative
size about |gamma|^2/(2j), so: j about 150 to 250 with 15 or more corrections computed exactly (from the linear
recursion for the fast solution, not fitted). A free fit with 7 corrections (K4 of the M = 1 code) will see them poorly.
Digits: about 1e-20 relative in the coefficients is enough for the weak modes; 1200 bits is ample.

## The jump

- Double precision is not enough. The weak jump at u = 0.02 is about 1e-7 e^(-25) 0.04^3.23 = 4e-23 times the
  constants. I will use Taylor steps in python-flint (400 bits or more).
- The m sum is asymptotic; cut at its smallest term its error is about const e^(-1/(2u)), with a larger constant than at
  M = 1 (6e-4 at u = 0.04). Forecast: agreement better than 1e-2 at u = 0.02 and better at u = 0.01, for Y_1 and Y_3.
  At u = 0.04 it may miss 1e-2.
- At the zero the jump is zero to the integrator's accuracy; the coefficients' radius is 0.086.
- A direction with the strong amplitudes fixed to first order: two real directions of four exist, if the 4 x 4 Jacobian
  of (amplitudes) in (A, omega, D3) is nonsingular. Its singular values differ by about 1e7.

## Time

A zero with Newton in 4 unknowns at depth 200 and 1200 bits: 10 to 30 min in one process. The jumps: minutes.

## Recorded runs (written 2026-12-24 18:07 UTC, after the trial run of solution 1, before solution 2)

Trial of solution 1: 8 min, all checks pass (trial_sol1.log). Recorded run of solution 1: the same numbers, about
10 min with the new integration check, which should change the jump by less than 1e-40.

Solution 2 (A 3.7706, omega 4.314, |D3| about 2 x 0.1403 = 0.281), about 10 min:
- Re gamma about -6.7 for all four modes, -(A^2 + |D3|^2)/2 + 1/2; Im gamma about +-13 (strong) and +-4 (weak).
- Newton reaches it from the ladder values. Radius of the coefficients 0.05 to 0.09.
- The m sum is worse than for solution 1 because |gamma| is larger: agreement about 1e-3 at u = 0.02, better than 1e-10 at
  u = 0.01. Weak modes by subtraction better than 1e-2 at u = 0.01, not certain.
- All other checks pass (K1 is for solution 1 only).

Mutations (9, two at a time, about 45 min): each exits 1.

## Score of solution 2 and the recorded runs (2026-12-24 18:25 UTC)

- Solution 2: gamma -6.73 -+ 11.79i and -6.57 -+ 4.37i (forecast -6.7, 13 and 4): right. K5 5.3e-4 at u = 0.02 and
  5.4e-13 at u = 0.01 (forecast 1e-3, under 1e-10): right. Radius 0.048 (forecast 0.05 to 0.09): just outside. "All other
  checks pass": wrong, K3 fails (single ratios up to 119, bar 40). Cause (k3_diag.log): a conjugate pair of nearest
  singularities, |u| 0.048 at arg +-0.81 pi; block radii steady at 0.0473 to 0.0483. The bar is kept.
- Mutation time forecast (45 min) is too short: a full run is 14 min, so about 80 min on two processes.

## Final runs (same stamp): both solutions, the comparison with stokes_link.py, ten mutations, about 90 min

Same numbers as the recorded runs. Comparison: stored strong a_k agree to about 1e-10, weak to 1e-3 to 1e-2 (the note's
estimate), JD1 to 1e-6 or better, y+ to 1e-11. Every mutation exits 1; solution 2 exits 1 on K3 alone.

## Compare reruns, launched 19:53 UTC

K8c summed the series to J = 260, past the depth 200 the zero is closed at (k8c_cut.log). Now to j = 120, as stored.
Forecast: compare exit 0 (K8 strong 2.4e-13, weak 1.6e-05, K8b 8.9e-08, K8c both below 1e-9); mut_stored exit 1
(K8, K8b); mut_zero_compare exit 1 (K8c). Time 15 minutes.

Launched 19:55 UTC with all 20 stored points (the 19:53 reruns were stopped): compare about 22 min, strong within
1e-12, weak within 2e-05, JD1 within 1e-06; then mut_zero_compare, and mut_stored beside them. 45 min in all.

## Score of the comparison runs (20:31 UTC)

All as forecast: compare exit 0 (strong 2.4e-13, weak 1.6e-05, JD1 8.6e-07, y+ 1.1e-11 and 4.7e-14, 1240 s); mut_zero_compare
exit 1 on K8c (901 s); mut_stored exit 1 on K8 and K8b. The first forecast of the comparison (weak 1e-3 to 1e-2) was wrong:
it took the note's sensitivity estimate for an agreement.
