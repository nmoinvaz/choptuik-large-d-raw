# Criteria: which law β(D) follows toward D = 3 (registered before any real row is scored)

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1273. Written 2026-12-17 03:00 UTC, before any candidate
form below was fitted to a real row. The planted runs come after this file is pushed, and the real rows after them.
Any change to these rules made after the planted runs (and before the real rows) is recorded below under
"Amendments", with its reason and its commit.

## Data and the quantity fitted

- Rows: `hp/data/f1_beta_lowD.csv` of choptuik-large-d main at 5320ed8d, 117 states, D 3.00915625 to 4 (window
  k 21–63 of `solver/lowD_spectrum.py`).
- D is read as the double `float(D)`, since these states were solved at that double (AGENTS.md "Stored D"), and
  e = float(D) − 3 (exact in binary64).
- The fitted quantity is y = β/√e, read from the column `beta_over_sqrt_e`. It was written with six decimals from the
  unrounded β, so its rounding is at most 5×10⁻⁷. The column `beta` has six decimals of β, which is 10⁻⁵ in y at the
  lowest D.
- Every fit minimizes the weighted sum of squared residuals in y, Σ wᵢ (yᵢ − f(eᵢ))². Each linear solve goes through
  `solver/proof/la.py` (`la.lstsq` on rows scaled by √w). Every power of e comes from `la.fpow_columns`, and every
  logarithm from `la.flog`.

## Candidate forms

Written as β(e) and as y = β/√e. With s = √e and L = ln(1/e):

| Name | β(e) | y = β/√e | Free parameters | Why |
|---|---|---|---|---|
| S1 | c√e(1 + a√e) | c + c a s | 2 | the published line (F662); the first two terms of a regular series in √e |
| S2 | c√e(1 + a√e + b e) | c + c a s + c b s² | 3 | the next term of that series, so that a curvature in s is not mistaken for another law |
| LG | c√e(1 + a/ln(1/e)) | c + c a / L | 2 | a logarithmic approach to the √ law, which a marginal limit at D = 3 would give |
| PW | c e^p | c e^(p − ½) | 2 (p scanned) | a power law with its own exponent |
| PW1 | c e^p (1 + a√e) | e^(p − ½)(c + c a s) | 3 (p scanned) | added: S1 with a free exponent. It nests S1 (p = ½) and PW (a = 0), so it tests whether the data select the exponent ½ or the form imposes it |
| LS | c√e(1 + a√e ln(1/e)) | c + c a s L | 2 | added: the correction a resonance between the √e terms of a series would give (a term in √e ln e at first order) |

- p is found by a scan of the weighted rms over p, on 0.20 to 0.80 in steps of 0.02, then golden-section search on the
  best interval to 10⁻⁶. A p at either end of the scan is flagged EDGE and makes the form inadmissible.
- c is β/√e at D = 3 for S1, S2, LG and LS. For PW and PW1 that limit is 0 or ∞ unless p = ½, so c is only a
  coefficient there. The stability score below uses each form's value at D 3.005, which means the same for every form.
- Nesting, used by the parsimony rule: S1 ⊂ S2 (b = 0), S1 ⊂ PW1 (p = ½), PW ⊂ PW1 (a = 0).

## Weights of the rows

The walk's 58 rows lie 3.125×10⁻⁵ apart in D. A count of rows would give them half the weight of every fit.

- **Weights by spacing in ln e (trapezoid rule).** Over all rows of the reading, sorted by e, row i gets
  wᵢ = (xᵢ₊₁ − xᵢ₋₁)/2 with x = ln e, and the two end rows get half their one-sided gap. A fit over a window uses the
  rows in the window with these weights, so each window's fit approximates the integral of the squared residual over
  ln e.
- The 58 walk rows then carry the weight of their span in ln e, 0.18, out of 2.4 for the window e ≤ 0.1 (all rows).

## The noise unit σ

Every score is in units of σ, the row-to-row scatter of y.

- σ comes from the Gasser, Sroka and Jennen-Steinmetz pseudo-residuals (Biometrika 73, 625–633, 1986) over the rows
  with 3.0135 ≤ D ≤ 3.2, which are not clustered. That is the scatter left after linear interpolation between each
  row's neighbours in ln e: ε̃ᵢ = aᵢ yᵢ₋₁ + bᵢ yᵢ₊₁ − yᵢ, with aᵢ = (xᵢ₊₁ − xᵢ)/(xᵢ₊₁ − xᵢ₋₁) and bᵢ = 1 − aᵢ, and
  σ² = mean of ε̃ᵢ²/(1 + aᵢ² + bᵢ²). No candidate form enters it.
- It holds the M offsets between neighbouring rows (M 320, 384 and 512 alternate on D 3.0135–3.05), which are the
  real rows' scatter.
- Both readings use the same σ. The same estimator runs on every planted data set, through the same code.

## The two readings

The walk's rows below D 3.0135 are uncertain: they are all M 320, where the M error is largest and not measured.

- **R_hi:** only the rows with D ≥ 3.0135.
- **R_all:** all 117 rows.

Every form is scored twice, once in each reading, on the windows e ≤ 0.05, 0.1 and 0.2 (D ≤ 3.05, 3.1, 3.2) intersected
with the reading's rows.

## Scores of a form in a reading

- **Q, the fit:** the weighted rms residual of the fit on e ≤ 0.1, in σ.
- **Z, the residual structure:** the residuals of that fit are averaged (with their weights) in bins of 0.1 in ln e,
  counted from the reading's lowest e, and the signs of the non-empty bins go through the Wald–Wolfowitz runs test.
  Z is its z-score. Too few runs, Z < −2, means structure that the form does not hold. Binning keeps the walk's 58
  correlated rows to two bins.
- **H, the prediction of held-out windows toward D = 3:** the form is fitted on e_cut < e ≤ 0.1 and predicts the
  reading's rows with e ≤ e_cut. Per split, the held-out score is the weighted rms of (prediction − row), with the
  rows' global weights, in σ. H is the rms of the splits' scores.
  - R_hi: e_cut = 0.02 and 0.03 (held out down to D 3.0135).
  - R_all: e_cut = 0.0135, 0.02 and 0.03 (held out down to D 3.00915625).
- **S, the stability over the windows:** the range of the form's y at D 3.005 over the fits on e ≤ 0.05, 0.1 and 0.2,
  divided by the noise std of that prediction from the e ≤ 0.05 fit. That std propagates iid row noise σ through the
  weighted fit (the sandwich form σ² G (AᵀWA)⁻¹AᵀW²A(AᵀWA)⁻¹ Gᵀ, by `la.lstsq`'s covariance; for PW and PW1 at their
  best p, which leaves out p's own uncertainty). The range of c over the three windows is reported as well.

## The rule (per reading)

1. **Admissible:** Q ≤ 2, Z ≥ −2 and p not at a scan edge.
2. If no form is admissible, or the lowest H of the admissible forms is above 3: **no pick**.
3. Otherwise let H_best be the lowest H. The candidate set T is every admissible form with H ≤ 1.5 H_best.
4. **Parsimony:** a member of T that nests another member of T is dropped (S2 or PW1 when S1 is in T; PW1 when PW is
   in T).
5. If one form is left, it is the **pick** if its S ≤ 3. If its S is above 3 the reading gives **no pick (unstable)**.
6. If two or more are left, the reading gives a **tie** among them.

## How the two readings combine

R_hi is primary, since its rows are not in doubt. R_all is a confirmation, and the walk alone cannot make a pick.

| R_hi | R_all | Verdict |
|---|---|---|
| pick f | pick f | **f**, holding to D 3.00915625 |
| pick f | anything else | **f** on D ≥ 3.0135, with the walk's rows not following it (reported with what R_all gives) |
| tie or no pick | pick g | R_hi's tie or no pick; g is reported as conditional on the walk's rows |
| tie or no pick | tie or no pick | R_hi's tie or no pick |

## Planted truth (run before the real rows)

- **Planted forms:** each of the six forms, at the real rows' D. Their parameters are fixed by three published
  values, not by fits to the rows: y = 0.1651 at D 3.0135 (the walk's peak, LOW_D.md §21) and y = 0.1624 at D 3.05 and
  0.1591 at D 3.10 (LOW_D.md §20, before the M 512 lifts). The two-parameter forms pass through the first and last,
  the three-parameter forms through all three.
- **Noise:** independent Gaussian noise of the real σ (the estimator above, on the real rows) on every row. The walk's
  rows below D 3.0135 also get correlated noise like the walk's own: a Gaussian-smoothed white noise whose
  autocorrelation falls to 1/e at the lag ℓ_w, scaled to an rms σ_w about its own line in D. σ_w and ℓ_w are the rms
  and the 1/e autocorrelation lag of the real walk rows' residuals about their own line in D (the 58 rows from
  D 3.00915625 to 3.0109375: a local detrend over 0.0018 in D, not one of the forms). Fixed seeds, 20 data sets per
  plant.
- **Bias cases:** the clean data plus b(D) = b₀ 2^((3.0155 − D)/0.002) on every row, which doubles every 0.002 in D
  toward D = 3, like a truncation error. Two sizes:
  - B1: b₀ = 3×10⁻⁷, as the task states. It reaches 2.7×10⁻⁶ at D 3.00915625, far below σ, and it should change
    nothing.
  - B2: b₀ = 6.2×10⁻⁵, the move of β/√e at D 3.0155 from M 320 to M 384 (LOW_D.md §21), with its sign (M 320 above
    M 384). It reaches 1.2×10⁻⁴ at D 3.0135 and 5.6×10⁻⁴ at D 3.00915625. Expected beforehand: R_hi still picks the
    planted form, since it sees the bias on its lowest rows only; R_all is pulled toward forms that bend up toward
    D = 3, or gives no pick.
- **Pass (clean case):** for every plant and in each reading, the planted form is picked in at least 18 of the 20
  data sets, and one other form is picked alone in at most 1. The bias cases are reported, not graded.
- **Controls, each must fail (exit 1):** `--mutate=swap` expects LG where S1 is planted and S1 where LG is planted;
  `--mutate=design` fits S1 with the column e in place of √e; `--mutate=sigma` scores with σ/10.

## Outputs

- Each form's y at D 3.005 and 3.001, from its fit on e ≤ 0.1, in each reading, with three spreads, none an error bar
  of the law: the range over the three windows (a spread over fit windows), the noise std (iid row noise through the
  fit, conditional on the form being the law), and the range over the admissible forms (a spread over models).
- The script `solver/lowD_beta_forms.py`, the CSV `hp/data/beta_forms_lowD.csv` (coefficients and scores per form,
  reading and window) and a graph `hp/data/beta_forms_lowD.svg`, all in choptuik-large-d.

## Amendments

Made 2026-12-17 03:05 UTC after planted runs of one and two data sets per plant, and before any form was fitted to a
real row. The real rows have so far entered only the noise estimates: σ = 1.713×10⁻⁵ (rows 3.0135 ≤ D ≤ 3.2), and for
the walk σ_w = 9.07×10⁻⁵ and ℓ_w = 2.08×10⁻⁴ in D.

- **A1. The noise std of a PW or PW1 prediction includes p.** The Jacobian of the fit gains the column ∂y/∂p = y ln e,
  and the sandwich runs over it. Planted PW with one data set gave "no pick (unstable PW)" in R_hi: with p held at its
  best value, the std left out the term that dominates an extrapolation, and S read above 3 for the planted form
  itself.
- **A2. A row below D 3.0135 has the unit √(σ² + σ_w²) instead of σ,** in Q, in H and in the noise std of the
  predictions (the sandwich takes each row's own variance). σ_w is estimated on each data set by the walk's noise
  model above. The fits' weights are unchanged. With σ alone, every plant gave "no pick" in R_all, because the walk's
  correlated scatter (5.3σ on the real walk, and so on the planted walk) put H above 3 for the planted form itself.
- **A3. A second graded noise case, het,** since the real scatter is not uniform. Each row gets iid noise of its own
  region's pseudo-residual σ on the real rows: D 3.0135–3.03 2.46×10⁻⁵, 3.03–3.05 3.35×10⁻⁶, above 3.05 1.82×10⁻⁵
  (where the rows are sparse, this holds curvature as well as scatter), and the 58 walk rows 7.4×10⁻⁷, plus the
  correlated walk noise below D 3.0135. The pass rule is the clean case's. The bias cases stay on the clean noise.
