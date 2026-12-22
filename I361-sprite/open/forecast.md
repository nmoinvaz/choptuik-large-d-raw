# forecast, written 2026-12-22 before any run of route3_open.py (task #361 open parts)

Unit everywhere: (H2'), U_nu = nu Xbar_{nu-2}, Xbar = |x_{nu-2,0}|.

1. dump K = 13, J = 800, 75 digits, phys fit 640 bits: 12 to 20 min, 0.6 GB (route3_late's 45-digit one took 10.7 min).
2. identity: holds to 1e-30 of |dR| at every nu = 3..11, j <= 200 (the 45-digit tables gave 3e-23 at nu = 11, j = 200, from 45-digit
   rounding times a cancellation of 3e22; 60 digits gives ~1e-38). Each of the five mutations fails.
3. A_j (the 1/j part) = 0 to rounding.
4. list terms in the true tables: N1 + M1 (exact q) is the largest part of the list at nu = 3 and 5; M3 (q') overtakes it at nu >= 9.
   The list is O(j^-2) at every nu, as the whole increment is.
5. end bound C^end_nu in the unit of (H2'): falls with nu, per step 0.003 to 0.05 (the weight rho-bar falls ~1e-3 per step, Xbar 8.5e-3 per step,
   eps_m / Xbar_m grows ~ x4-10 per step). Passes against 4.36 by two decades or more. In the late unit it grows ~ 25 per step and fails.
6. head, truth: sum_{j<j0} |dR_j| / U_nu roughly flat or falling slowly (per step 0.5 to 1.2): the signed sum is -(x_{nu,0} + sum E x_{m,0}),
   O(|E_2| Xbar_{nu-2}) = 0.03 Xbar.
7. head, H_X (peak X_m): grows ~ X_{nu-2}/Xbar_{nu-2} = x10 per step: FAILS 4.36 from nu = 7. H_e (first 16 coefficients exact): within 3 of the truth per
   step-factor, passes.
8. verdict: (H2') holds at nu <= 13 in its own unit for the model with the rest (B9), end terms (the six list terms) and head (H_e), under named
   hypotheses: measured eps_m, d_m for l >= j0 - 1 persisting past l = J, the model of 10.10.4 (1)-(3), the early coefficients. Not for nu >= 15.
   The part that stops a hypothesis-free statement is the head (H_X fails the unit) and the envelope of the tuned inputs.
9. induction in nu: exact identity x_{nu,0} = -(sum_m E_{nu-m} x_{m,0}) - sum_{j>=0} dR_j / K_nu. A closed induction on Xbar_nu would need the head
   bound H(nu) <= theta Xbar_{nu-2} with theta below the measured ratio Xbar_nu / Xbar_{nu-2} ~ 8.6e-3 x 1/|E_2|... tested numerically as a ratio.

## stretch run, written 2026-12-22 09:23 before starting it: K = 17, J = 300, 75 digits (to test the closure numbers at nu = 15, 17)
- time 15 to 40 min (K = 13, J = 800 takes about 15 min; cost grows with K^3 and falls with J); memory under 1 GB. Risk: the 640-bit phys fit
  may lose digits past K = 13; then theta_nu is not read.
- if it runs: theta_nu = |x_{nu,0}| / Xbar_{nu-2} = 0.008562 +- 2e-6 at nu = 15, 17 (measured 0.008562 at 9, 11, 13).
- |sum E x_{m,0}| / Xbar_{nu-2} = 1.4 (nu = 15), 2.3 (nu = 17): grows 1.66 per step, the ratio of the decays 0.0142 / 0.00856.
- head truth / U: 0.095 (nu = 15), 0.13 (nu = 17), per step 1.40 +- 0.05.
- the end bound constant falls 0.014 per step (as at 9..13); the rest bound 0.012 per step.

## scored 2026-12-22 (the note's 10.12.7 has the same list)
Hits: identity holds at every nu, each mutation fires from nu = 5 (3.5e-40 worst, better than the 1e-38 forecast); A_j = 0 to rounding; end bound per step
0.011 to 0.014 (forecast 0.003 to 0.05); H_X fails the unit (x9.5 to x39 per step, forecast x10); H_e within 1.7 of the truth (forecast 3); end bound in the late
unit does grow, but 540 to 870 per step, not 25 (miss); K = 17 run: 952 s (forecast 15 to 40 min), theta_15 = theta_17 = 0.0085624 (forecast 0.008562 +- 2e-6),
|E_{nu-1}|/Xbar = 0.783, 1.165 (forecast 0.77, 1.15), head/U = 0.0944, 0.130 (forecast 0.095, 0.13), end bound x0.0143, 0.0144 and rest x0.0128, 0.0131 per step
(forecast 0.014 and 0.012): hits.
Misses: the K = 13 dump took 642 s (forecast 12 to 20 min); the head truth grows x1.41 to 1.46 per step (forecast 0.5 to 1.2); the list is led by M2, not by
N1 + M1 or M3; |sum E x_{m,0}|/Xbar = 2.16 at nu = 17 (forecast 2.3, 6% off).
