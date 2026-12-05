# I1177-win2: criteria for the rerun of the pilot's B3 and B4 (and B1 to B5 restated), written before any run

Written 2026-12-05 (see this file's commit time in the raw repository). Task: t5's hc after the pilot (#1177, mm5 raw `I1177-mm5`): B3's sigma_Delta is undefined for mixed modes at two D, and B4's planted fold test does not transfer to the pilot's grid. No solve and no `sv.py` run is part of this file; the rerun is t5's decision.

**What I had seen when I wrote it.** The five stored `sv_kf3.csv` rows (D 250, 255.055, 258.068, 259.8994 from `I1177-mm5`, D 263 from `I1087-mm5`): sigma_1..4, their Delta shares and the gain. From them I computed the numbers in section 1's last table, only to see how the definition behaves. The thresholds below are the ones the pilot posted (the factors 25% and 2) or are set by the planted simulations of section 2, which are synthetic; none is tuned to a real value. Anything the rerun reads is therefore not independent of those five rows if it uses them again: a rerun at the same states can only test the definitions, and a rerun at new D tests the pilot's claims.

## 1. sigma_Delta for mixed modes

**Quantities.** `sv.py` (kfreeze 3, w >= 4 weakest modes) gives per mode i: sigma_i, its Delta share s_i = |v_i[Delta]| (v_i the unit right singular vector, so the shares of all modes satisfy sum s_i^2 = 1), its dominant p1 harmonic, and a convergence estimate conv_i; and the gain G = sum |J^-T e_Delta|. At D 250 to 263 the four weakest are a harmonic-3 pair (sigma 3.3e-10 to 3.5e-10, s about 0.01 to 0.03: not Delta-carrying) and two harmonic-1 modes (sigma 1.1e-6 to 3.0e-6) that share Delta: s_3^2 + s_4^2 = 0.998 at every D, and the split moves from (0.95, 0.30) at D 263 and (0.97, 0.24) at D 255.055 to (0.74, 0.67) at D 258.068 and (0.77, 0.64) at D 259.8994, where sigma_3 and sigma_4 approach (ratio 1.4, against 2.6 to 2.8).

**Definition (frozen).** The Delta-carrying modes are those among the w weakest with s_i >= tau = 0.1. Then

- sigma_Delta = ( sum_i s_i^2 sigma_i^-2 / sum_i s_i^2 )^(-1/2), the Delta-share-weighted harmonic mean of the carrying modes' sigma (sums over the carrying modes). It equals sigma_i for one carrying mode, and falls to 0 if any carrying mode's sigma does.
- sigma_min,Delta = min of sigma_i over the carrying modes. A fold drives it to 0 whatever the share.

The harmonic-3 pair is not Delta-carrying (s <= 0.034) and is not in either. Its sigma is in B3's own lines (sigma_1, sigma_2).

**Kind of error bar.** sigma_Delta and sigma_min,Delta are quantities of a numerical solve, each with two error terms:
1. An estimator: each sigma_i and s_i is converged by subspace iteration, and sv.py's check requires the run at iters and iters + 4 to agree to 1e-3 relative (the stored conv_i are 1e-15 to 1e-16). Since sigma_Delta is a mean of the sigma_i, |d ln sigma_Delta| <= max_i |d ln sigma_i| (the weights' own error, 1e-3 of s_i, moves it by less than that). So the error bar is 1e-3 relative, an agreement of two iteration counts: a cross-check, not a bound.
2. A bound, conditional on the four weakest modes being the four weakest: the modes not computed (i > w) have sigma_i >= sigma_w and total Delta share 1 - sum_(i<=w) s_i^2, so the sum sum_all s_i^2 sigma_i^-2 exceeds its computed part by at most (1 - sum s_i^2) sigma_w^-2. On the stored rows that is 0.01% to 0.04% of the computed sum. The harmonic-3 pair, which would dominate that sum, is excluded by the definition and is not part of this term.
3. A definitional spread: tau = 0.05, 0.1, 0.2 give the same carrying set (two modes) on all five stored rows.

On the five stored rows, sigma_Delta (tau 0.1): 1.2234e-6 (D 250), 1.0887e-6 (255.055), 1.5591e-6 (258.068), 1.6510e-6 (259.8994), 1.1066e-6 (263); sigma_min,Delta = sigma_3: 1.0879e-6, 1.0621e-6, 1.2960e-6, 1.4794e-6, 1.0633e-6. The curve bumps by 1.5 at 258 to 260 (the two modes' near crossing) and returns by D 263.

## 2. A planted fold test for this grid

The pilot's grid is D = 250, 255.05502977642467, 258.06797467813294, 259.89943950473935, 263 and the fold to exclude is W = 259.9033 (the order-130 system's, #829). The old test (`held_control.py planted`, #1087's grid within 2 of the wall) assumed a smooth factor 1 + 0.05 (D - 263), 50% over this grid, against 0.5% measured for the gain. It is replaced by a test of the same fit code (`held_control.fold_fit`: y = c (D* - D), least squares, D* = zero) with smooth factors that bracket what the quantities do on this grid.

**Worlds** (y is sigma^2 or gain^-2; relative Gaussian noise 1e-3, the convergence tolerance; seeds 1-40 per setting):
- F (a fold at W): y = (W - D) h(D) at the grid's D below W (250, 255.055, 258.068, 259.8994).
- S (smooth, no fold): y = h(D) at all five D.
- smooth factor h: family E, exp(a (D - 259)) with a in {-0.07, -0.06, ..., +0.07} (a factor of 2 over 10 units at the ends), a = 0 only for F; family M, the measured bump: h = the stored sigma_min,Delta^2 normalized by its geometric mean over the five D.

**Pass rule (frozen), the test passes if all hold:**
- P1: in every F draw |D*_fit - W| <= 2.0.
- P2: in every S draw |D*_fit - W| >= 5.0.
- P3: F with W moved to 260.1: the fit moves by the planted 0.1967 within 10% (median over draws).

**Controls (each must fail, i.e. read the stated way):**
- C1: F with a = +0.3 (a factor of 18 over the grid, outside the declared class): P1 must fail (some draw above 2.0).
- C2: F with the fit's point at 259.8994 multiplied by 100 (the fold's signature destroyed): |D*_fit - W| must exceed 2.0 in every draw.
- C3: the mutation `--mutate=sign`: the fit given y with the sign of D reversed, P1 must fail.

**What the fit does not do.** It locates a zero of y near W; it does not identify the exponent (a world y ~ (W - D)^(1/2), sigma ~ (W - D)^(1/4), is read as a fold too, with |D*_fit - W| of 0.3 to 1.7); B4 is a statement about a zero of sigma^2 or gain^-2 near W, not about a square root.

**A second statistic, no fit.** R = sigma(259.8994) / sigma(255.055), for sigma = sigma_min,Delta and for 1/gain. A square-root fold at W gives R = (0.0039 / 4.85)^(1/2) = 0.028 times the smooth factor's ratio (0.020 to 0.040 for family E; 0.039 for family M); a smooth world gives 0.7 to 1.4 (family E) and 1.39 (family M). Rule: R <= 0.1 reads FOLD, R >= 0.3 reads NO FOLD, between is INCONCLUSIVE. The rule is a statement about the planted worlds (the margins are 2.5 and 5.4 to either side); the real positive control, a quantity known to vanish at W: the order-130 system's weakest pivot at the same three D (1.14e-32 at 255.055, 4.63e-35 at 258.068, 2.87e-37 at 259.8994: R = 2.5e-5, #1177's table, `probes/p1_pmin.csv`) must read FOLD.

## 3. B1 to B5 restated (for a rerun, at the pilot's D or others)

| # | criterion with thresholds | fails when |
|---|---|---|
| B1 | \|Delta_direct - Delta_pred\| <= E + err_sum, E the ladder fit's quoted spread at that D (`hp/i1087/predict.py`): at the pilot D 1.14e-19, 8.50e-20, 7.09e-20 (plus err_sum, at most 2.4e-20) | any D exceeds it |
| B2 | final octo-double \|F\| <= 1e-48; the k* stage rc 0; the ks gate change <= 1e-64; err_xcheck_M <= err_sum | any |
| B3 | at kfreeze 3 on the final state, `sv.py --w 4` or more: the gain, sigma_1 and sigma_2 within 25% of 1.1818e9 exp(0.00506 (263 - D)) and 3.548e-10 exp(-0.00647 (263 - D)); sigma_Delta (section 1) within [0.5, 2] x the log-linear interpolation of sigma_Delta between D 250 (1.2234e-6) and D 263 (1.1066e-6); and the Delta-carrying set non-empty (some s_i >= 0.1). If the D 250 state's sv row disagrees with the trend by more than 25%, the trend is replaced by the interpolation between D 250 and 263 and said so | any |
| B4 | no fold: (a) the section 2 planted test passes (P1, P2, P3 and C1 to C3 fail as required); (b) `fold_fit` on sigma_min,Delta^2 and on gain^-2 at the grid's D gives |D* - W| >= 5.0 for both; (c) R >= 0.3 for sigma_min,Delta and for 1/gain; (d) Newton converges at the D nearest below W | FOLD if any D* has |D* - W| <= 2.0 or any R <= 0.1 or Newton fails there; INCONCLUSIVE if (a) fails or a statistic lies between; otherwise PASS |
| B5 | \|Delta_row - Delta_direct\| <= err_row at the three D (#603's rows 255.055, 258.068, 259.8994); predicted ratios 0.649, 0.365, 0.033 | a ratio above 1; the K-halved mutation of the row's err must fail at D 255.055 (0.649 x 2) |
| Stop | a step that cuts max\|F\| by less than 10x ends the run at its floor | |

**Controls of the whole bar** that stay: `hp/i1087/verdict.py`'s six mutations (each must report BAD); the B1 stand-ins of the pilot (order-130 rows, order-293 states, the prediction + 1e-18 must read BAD, the prediction itself ok); `sv.py planted` and its `--mutate=sigma`.

## 4. What this does not decide

Whether to rerun, at which D, and with which machine is t5's. A rerun at the stored states reads the same five sv rows; a rerun at new D (say 256.5, 257.3, 259.0, 259.6) would add points to the fold test and make P1 to P3 hold for a different grid, which the test script re-evaluates (`GRID` is a parameter) before the real data are read.

## Addendum, after the first run of `planted_fold_1177.py` (output kept as `planted_fold_1177_run1.out`)

The first run, with the criteria as registered above, gave: P1 pass (largest |D* - W| 1.035), P2 pass (smallest 10.96), P3 pass (median move 0.1967), C1 pass (the fit fails outside the class: 26.4), the R statistic and the real positive control pass (R of the folds 0.020 to 0.040, of the smooth worlds 0.71 to 1.40, of the order-130 pivot 2.5e-5). **C2 as registered did not fire**: with the point at 259.8994 multiplied by 100 its y is 0.39, still the smallest of the four, and the fit still sees a zero near W (smallest |D* - W| 0.03). The sign mutation (C3) as I wrote it, `fold_fit(...) * -1`, maps the reversed axis back and so changes nothing: it too did not fire. Both are errors of my control design, found by the run, not a property of the data (no real row was read).

The amendment, before any rerun on real data: **C2'** replaces C2: the point at 259.8994 gets the y of the point at 258.068 (the fall that a fold needs is removed); every |D* - W| must exceed 2.0. **C3'**: the D axis reversed and not mapped back; P1 must fail. The amended script is `planted_fold_1177.py` and its outputs `planted_fold_1177.out` and `planted_fold_1177_mutate_sign.out`; the registered C2 is printed as information. The criteria otherwise stand.

## Addendum 2, after the second run (`planted_fold_1177_run2.out`)

C2' as amended also failed (smallest |D* - W| 0.04). The cause, computed afterwards on synthetic worlds only: removing the fall at D 259.8994 from an F world moves the fit's D* by only 0.6 to 2.8 (median 1.2), because the first three points (y = 9.9, 4.85, 1.84 for a = 0) already extrapolate to a zero near 261, and the fourth point, 0.0039 below W, carries little weight in a line through four points. So the fit reads whether y falls linearly toward zero across the grid and is nearly blind to the point nearest W; that point is read by R. C2' therefore does not measure what I meant and is **dropped** (C2 and C2' are printed as information with the shift). The no-fold side of the sensitivity is already P2 (smooth worlds are at least 5.0 from W). The test's controls are C1 (outside the class: P1 must fail) and C3' (the reversed axis: P1 must fail). B4's rule in section 3 stands as written, with the reading that (b) tests the trend of y over the grid and (c) tests the point nearest W; (a) is the planted test with C1 and C3'.
