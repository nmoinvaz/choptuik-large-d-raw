# I1189-win2: part 2 (the formula's 11 constants refitted): criteria, written before the fit ran

Written 2026-12-05 03:25 UTC, before any refit of the constants. Known at this point: a linearized, unweighted refit on the dd rows D 10-67.77 reproduced D 30.2-67.78 to 3.3e-12 and D 10-30.2 to 7.9e-12 (#1178 step 3, `step3/formula_refit.out`); the stored constants give 5.84e-8 and 8.06e-9 there. Nothing of the final fit.

**Data.** The rows of kind dd in `hp/data/delta_all.csv` with 4 <= D <= 67.78: 1222 rows (214 up to D 30.2, 1008 above), Delta = the sum of the parts. The form Delta(D) = (a0 + ... + a8 e^8) / (1 + b1 e + b2 e^2), e = 1/(D - 2): 11 constants. Weights 1/max(err, 1e-12) (err the row's own err column; the floor keeps the 1e-22 row at D 4 from dictating the fit).

**Fit.** Gauss-Newton from the stored constants (`solver/data/formula_coefficients.json`), each step the weighted Jacobian against the weighted residual (computed in mpmath at 60 digits, rounded to float64) through `la.lstsq` (`solver/proof/la.py`); it stops when every constant moves by less than 1e-12 of itself, at most 40 steps. The constants are float64.

**Criteria (each can fail).**
- A1: max |formula - computed| over D 30.2-67.78 is at most 1e-11.
- A2: every row with D <= 30.2 has |formula - computed| <= max(err_row, 1e-11).
- B: the constants printed to 14 significant digits (the form the README table would carry) give a max error over D 30.2-67.78 within 10% of the unrounded fit's.
- C (planted fit): truth T = the fitted formula; data T(D_i) + Gaussian noise, sigma 1e-16 for D <= 60.1 and 7e-16 above (planted_dinf's), at the 1222 real D; refit by the same code from the same start; seeds 1, 2, 3: max |refit - T| over D 4-67.78 <= 1e-12.
- D (held out): the dd row nearest D = 49.0 is left out of the fit; |formula(D_h) - computed| <= 3 x the in-sample max error over D 30.2-67.78. Also reported, not graded: the rows nearest D 35, 42, 56, 63 left out one at a time.
- E (independent solve): the last step's solution against mpmath's 60-digit weighted normal equations of the same Jacobian: every constant agrees to 1e-9 relative. (la.lstsq and mpmath share no code.)

**Controls, each must fail.**
- K1: the form without b2 (10 constants), same fit and data: A1 must fail.
- K2: planted data from T + s h(1/D), h = t^3 / (1 + t/0.12), |s h(0.1)| = 1e-9 (a structure outside the form): C must fail for at least one seed.
- K3: the held-out row's data moved by +1e-10: D must fail.
- K4: the constant a4 moved by one part in 1e6 in the solution handed to E: E must fail.

**Output.** `hp/data/formula_refit.json` (the constants and every number above), `hp/formula_refit.py`, `notes/FORMULA_REFIT.md` with the README lines it would change, proposed and not edited. `solver/data/formula_coefficients.json` and the README are not touched. The gamma constants are not refitted.

## Addendum, 03:20 UTC 5 Dec, before the fit ran

- The time in the header ("03:25 UTC") is wrong: the file was committed at 03:15 UTC (raw `a676ac03f`).
- E as written compares the last Gauss-Newton step's solutions. At the converged constants the step is zero, so that comparison would be vacuous. E is applied to one step from the converged constants moved by 1e-3 relative: the two steps (la.lstsq's and the normal equations') are compared component by component, and must agree to 1e-9 of the largest. K4 moves a4 by one part in 1e6 on the mpmath side only. Nothing else changed.
