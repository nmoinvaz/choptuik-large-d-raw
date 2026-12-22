# I1206-sprite criteria (#1206): the low-D refit's rules, from hp/formula_cut_lowD.py's docstring (code commit 'formula_cut_lowD: write the rules...')

Written 2026-12-22 04:36 UTC (`date -u`), before the scan, the plants or the exponent fit ran on the new rows.

THE RULES (written and committed before any fit on the new rows ran; the tables are main 972dbf4b)
================================================================================================
Rows. dd rows, direct rows and the 11 tilted rows at D >= 3.031 are P's inputs read from main's tables (dd and direct as
formula_cut_refit.load_rows reads them, the a7 CSV for the 11 tilted rows), with every direct row in (P's final fit kept the seven
that #1205 flagged). New rows, all D < 3.031, each class with the error it carries:

  class      rows                                             sigma, and what it is
  tilt_dM    best tilted rows with change_from_lower_M        |change|: the measured M 320 -> 384 change, the dd convention;
                                                              the row's own remaining M error is smaller
  floor      delta_mchange_floor_lowD.csv (M 384, 22 nodes)   sqrt(change^2 + interp_err^2): same, and replaces the best row at
                                                              that D
  tilt_law   other best tilted rows                           3 s(D) on M 320, s(D) on M 384, with
                                                              s = 3.447011e-7 2^((3.0155 - D)/0.002): the M-change law of
                                                              formula_cut_score.py, an assumed model; the 3 covers the ratios of
                                                              the stretched M 384 values to the uniform M 320 rows at D 3.008844
                                                              and 3.009156 (2.4 and 3.0 of s), which the script prints
  str_e320   stretched_walk.csv rows with verdict PASS        |e320_estimate|: the modeled change from M' 320 to infinity,
                                                              an estimator of the truncation, not a bound
  str_M384   stretched_*_mconv.csv, M' 384 rows at D 3.008844, 3.009156, 3.007719, 3.006969 (the s4 pair for W102, W126)
                                                              |Delta(384) - Delta(320)|: the dd convention; replaces a walk row
  A tilted row at the D of a stretched row is left out. Every sigma is at least 1e-15 (dd rows' floor; the others are above it).
  Sensitivity, reported at the selected fit: tilt_law sigma x 1/3 and x 3, and the stretched sigmas x 3.
D as each row was solved (AGENTS.md, Stored D): direct rows at the decimal of the string (dd_parts.D_exact); dd rows at round(D,
6) as a double; tilted, floor and stretched rows at the double (pilot.py). P's reader took the dd and tilted rows' D at the decimal
of repr(D).

Held-out rows (fixed by D, before any fit): ho10 = the ten lowest D of all rows; ho4 = of the other rows below D 3.031, in D
order, those with index mod 4 = 3; hod = the nine direct rows of P's H_d (D 263, 300, 432, 747, 1291, 2231, 4000, 6666, 20000).
The held-out fit leaves these out; the final fit has every row. A held-out row's z = (formula - value) / (sigma sqrt(1 + v)), v =
w^T N^-1 w (the held-out fit's own variance).

Scan: K in 40, 48, 56, 64, 72; the cut's end n_s in -14, -16, -18.2, -20, -24 (D = -12, -14, -16.2, -18, -22). Fits at 1024 bits
and at 384 bits. PASS(n_s, K) iff all of
  (a) max |z| over ho10 <= 3.5      (b) max |z| over ho4 <= 3.5      (c) max |z| over hod <= 3.5
  (d) the final fit's |Delta_inf - ladder| <= E (hp/data/ladder_fit_real22.json: Delta_inf and its E; a spread-free bar, as in
      dh170's criteria)
  (e) the final fit holds every row within 3.5 sigma (the question 'does the form hold every row in range')
  (f) precision-valid: the 384-bit fit gives Delta_inf within 1e-3 E and every held-out residual within 1e-3 sigma of the
      1024-bit one (a cell whose 384-bit ball solve does not certify is not valid; its numbers are the 1024-bit ones)
W = max(maxz_ho10, maxz_ho4, maxz_hod, max|r|/sigma, ...)/3.5 and |dDelta_inf|/E; the cell with the smallest K that passes at K and at
the next K is chosen at each n_s, and the n_s whose chosen cell has the smallest W is the cut's end. If no cell passes, the cell
with the smallest W is reported with the rules it misses and by how much. The selected cell's final fit is written. The spread of
Delta(3) and of the predictions is over every cell with (e) and the three z rules passing (a spread over fit choices, not a bound).

Planted truth, through the same rows, sigmas, roles and code, at the plant's own map (n_s -18.2) and every K: Delta_p = 1.64389 +
0.8 z (1 + z/2) + A F(z), z = zeta(D) at n_s -18.2, A = 10, and F = (1 - z) (a square-root end at D = 3: 1 - zeta ~ sqrt(D - 3);
the form holds it by construction), (1 - z)^1.26 (exponent 0.63 in D - 3), (1 - z)^2 ln(1 - z) ((D - 3) ln(D - 3)). Gaussian noise
of each row's sigma, seeds 1 to 5. A plant is held at a K iff in at least 4 of 5 seeds rules (a), (b), (c), (e) hold, Delta_inf
is within E of the plant's, and every coefficient is within 4.5 formal sigma of the noise-free fit's. Mutation: c_j + 10 sigma_j for j
in {1, K/2, K}, one at a time, on seed 1 of each held plant: each must fail the coefficient rule (it does by construction) and the
script prints which of (a) to (e) fire as well. A control that fires on real data stops the work.

Exponent at D = 3: Delta(D) = a_0 + sum_{j=1..J} a_j x^j + x^beta sum_{j=0..J} b_j x^j, x = (D - 3)/0.03, fitted to the rows below D 3.031
at their sigmas, 256 bits, J = 2, 3, 4, beta on a grid of 0.005 from 0.30 to 0.95. The profile chi^2(beta) gives beta and its
interval chi^2 - chi^2_min <= 1 (a fit spread under the quoted sigmas, not a bound). The same on the three plants.

Reader step: form P's 1411 rows refitted at K 56, n_s -18.2 twice: D as P's reader took it, and D as the solves read it; P's stored
coefficients are reproduced first (57 of 57 strings).

Controls (--selftest): coef (c_0 of P moved by 1e-30: step 0 must fail), row20 (one ho10 row moved by 20 sigma: rule (a) must fail
at the selected cell), plantmut (printed in the plants step).

## Amendment 1 (2026-12-22 04:36 UTC): a timing run printed results first

The rules above were in the script's docstring before it ran, but a timing run of three cells (`time_cell.py`: n_s -18.2 at K 56 and
72, 384 and 1024 bits) printed their held-out z, max |r| and Delta_inf before this file was committed. It showed K 56: z ho10 19.5,
hod 10.1, max |r|/sigma 10.1 (D 3.05); K 72: z ho10 0.34, ho4 1.46, hod 0.21, max |r|/sigma 1.45 (D 3.00775). No rule, row, class
or grid was changed after seeing them. The K grid (40 to 72) ends at a K that passes at n_s -18.2; if the chosen cell is at the end of the grid, an
extension (K 80, 88) is added and reported as made after that sight.

## Amendment 2 (2026-12-22 04:41 UTC, after the first scan on the registered grid)

The scan on the registered grid (25 cells; `logs/scan1.log`) chose (n_s -14, K 64), the grid's smaller-|n_s| end, with W 0.42 (every passing
cell at K 64 or 72 has W 0.417 to 0.455, set by the same row's |r|/sigma of 1.45). So n_s -12, -10 and -8 (D -10, -8, -6) are scanned with the same
rules. The registered selection is the one on the registered grid; the extended grid's is reported beside it. The spreads of Delta(3) and of
the predictions are over every cell of both grids that holds every row and the held-out z rules.

## Amendment 3 (2026-12-22 04:45 UTC, after the first exponent run)

At the registered range (rows below D 3.031) the exponent model with J = 2 and 3 does not hold the real rows (chi2 9.6e6 for 147 dof, and 4346
for 145), and every best beta of the real data sits at the grid's edge, 0.30 (`logs/exponent1.log`). The same profiles are run with the
rows below D 3.0145 and below D 3.0095 as well; the registered range stays the headline. The planted exponent runs are the same.

## Amendment 4 (2026-12-22 04:50 UTC, after the first plant run)

On the plants' Gaussian noise, rule (e) at 3.5 fails the exactly representable square-root plant in 2 of 5 seeds at every K (max |r|/sigma
3.75 and 4.06 at K 64; the maximum of 1596 normal residuals is about 3.4, so the bar fails a true model half the time). For the plants rule (e)'s
bar is 4.5 (probability of exceeding it in 1596 rows 0.011). The real-data bar stays 3.5. `logs/plants1.log` is the first run.

## Amendment 5 (2026-12-22 04:58 UTC, after the first exponent and scan runs)

The exponent grid starts at 0.05, not 0.30: the real rows' best beta sat at the 0.30 edge for J = 2 at D < 3.0095 (chi2 50 for 75 dof, with beta 1/2 at +29.5).
A retrodiction is added to calibrate the predictions: the m = 10, 20, 30, 40 lowest rows are left out, every other row fitted, and every
cell that holds the rows predicts them; the selected cell's miss is printed against the spread over cells and its predictive sd. `logs/final1.log`,
`plants2.log` and `exponent2.log` are the runs before these two changes.
