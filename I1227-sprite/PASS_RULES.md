## Pass rules (written 2026-12-05 20:47 UTC, before any check ran; R10 reworded at 20:47 UTC, also before any run; R11 added at 20:48 UTC after R1–R7 ran and passed (checks.log), before R8–R11 ran)

Inputs: `hp/data/formula_cut_refit_ns-18.2_K48_allrows.json` and `_K56_allrows.json` at main 583f1b1b (identical to
raw `I1206-mac/final/*_a7.json`). Evaluator `~/out1227/cutcont.py`: mpmath, coefficients and `n_s_exact` parsed from their
decimal strings (n_s_exact is an exact double, so D_s = n_s_exact + 2 is exact at 60 digits), every D parsed from a decimal
string, ζ = u − √(u−1)√(u+1) (principal roots), Σ c_k T_k(2ζ−1) by Clenshaw.

| id | check | pass rule | control (must fail) |
|---|---|---|---|
| R1 | real axis: D = 4, 10, 1000, K 48 and K 56 | \|Δ_mpmath − Δ_flint\| ≤ 1e-30. Δ_flint: python-flint arb, 512 bits, real form u − √(u²−1), forward T_k recurrence, none of the evaluator's code | C1: other branch ζ' = u + √(u−1)√(u+1); \|diff\| must exceed 1e-30 at all three D |
| R2 | conjugate symmetry at D = 10 + 1i, K 48 and K 56 | \|Δ(conj D) − conj Δ(D)\| ≤ 1e-30 | C2: branch ζ' used only for Im D < 0; \|diff\| must exceed 1e-30. (The plain other branch is also conjugate-symmetric, so C1 does not fire R2; stated, not hidden.) |
| R3 | branch: \|ζ\| < 1 at every point of steps 2 and 3, and ζ equals the root-in-the-disc choice of `hp/formula_cut.py` (`z1 if \|z1\| ≤ \|z2\| else z2`, with r = principal √(u²−1)) | \|ζ\| < 1 and \|ζ − ζ_hp\| ≤ 1e-50 | C1's ζ' has \|ζ'\| > 1 |
| R4 | evaluation precision: every value of steps 2 and 3 at 60 and at 100 digits | \|Δ_60 − Δ_100\| ≤ 1e-30 · max(1, \|Δ\|) | none (a failure raises the digits and is reported) |
| R5 | stored coefficients are rounded to 50 digits: B_round = 1e-50 Σ \|c_k\| \|T_k(2ζ−1)\| | max over the grid ≤ 1e-16 (below f64 eps); reported | none |
| R6 | derivative at D = 10: analytic series dΔ/dD vs central difference of the evaluator (mp.diff, 60 digits) | agree to 1e-25 | C3: analytic derivative without the factor 2/(3 − D_s); must differ by more than 1e-25 |
| R7 | consistency of the values: Im Δ(10 + 1e-6 i)/1e-6 vs dΔ/dD at 10 | differ by ≤ 1e-10 (the O(h²) term) | none |
| R8 | the refit reproduces the stored coefficients: `hp/formula_cut_refit.py` `load_rows` + `basis` + `System.solve` on the rows of data commit b540c8c9e and `~/out1227/inputs/tilted_points_a7.csv`, K 48 and K 56, all 1285 rows (1236 dd, 38 direct, 11 tilted) | every coefficient string (50 digits) equal to the stored one | C4: drop the lowest-D tilted row; the coefficients must change |
| R9 | planted pipeline: truth f(ζ) = √(1−ζ) P(ζ) (P cubic, fixed before the fit by matching the K 56 formula's real values at D = ∞, 100, 10, 3.0425), data y_i = f at the rows' exact D, σ_i the rows' σ, same K and rows, same JSON-string path (50-digit coefficients) into the same evaluator. Noise-free fit: max\|residual\|/σ over the rows ≤ 3.5 | ≤ 3.5 | C5: add 1e-12 to c_10 of the planted fit; the same measure must exceed 3.5 |
| R10 | planted evaluator check: the polynomial truth f_poly(ζ) = 1.5 + 0.7ζ − 0.4ζ² + 0.3ζ³ (no cut), fitted by the same pipeline (noise-free, same rows, K 48 and K 56, 50-digit coefficients), continued by the evaluator to the complex points of step 2 | \|fit − f_poly\| ≤ max(1e-30, 3·B_round) at every point (the 50-digit rounding of the coefficients amplified by T_k growth explains the error) | C5 |
| R11 | the evaluator against the data: every one of the 1285 rows (rows of R8; D from the table's decimal string, Δ from the row), K 48 and K 56 | max \|formula − Δ\|/σ ≤ the file's own max_abs_residual_over_sigma + 1e-3 (0.8314 for K 48, 0.8294 for K 56) | C6: n_s = the decimal −18.2 instead of n_s_exact; the maximum must exceed 3.5 |

Reading rules fixed in advance:

* The K 56 − K 48 difference is a spread over fit choices (two truncation orders of the same weighted least squares on the same rows). It is not a bound.
* Crossings (spread = 1e-12, 1e-10, 1e-6): the first Im D (scanning up from 0, step 0.05, then bisection to 1e-3) at which |K56 − K48| exceeds the level, on each line Re D = 5, 10, 20, 50.
* Planted: the quantity reported is the error |fit_K − f| (a resolution-free, exact error against a known truth) at each complex point, for K 48 and K 56, noise 0, 0.15σ (the real fit's chi2/dof is 0.021, residual rms 0.15σ) and 1σ, five seeds each (numpy default_rng, seeds 0–4), median and max over seeds.
* The spread is called a usable error indicator at a point when planted max(|fit_48 − f|, |fit_56 − f|) ≤ 10 × planted |fit_56 − fit_48| there (ratio q ≤ 10); the planted result bounds only what a truth analytic in the ζ-disc except at ζ = 1 does, not a truth with nearer singularities.
* "Useful target for #1225 at 1e-12": the largest Im D (per Re D) at which the real spread is ≤ 1e-12 and q ≤ 10 for the noise level matching the real fit (0.15σ).

### Amendment A1 (written 20:52 UTC, after R1–R8, R11 and steps 2–3 ran; before any planted code ran)

Why: the data interval is ζ ≤ 0.943 (D ≥ 3.031) and the real fit reaches max |r|/σ 0.83 at K 48, with row σ down to 1e-15. A truth
√(1−ζ) P(ζ), singular at ζ = 1, has Chebyshev-fit truncation error of order (1.63)^−K ≈ 1e-11 at K 48 on that interval (estimate from the
Bernstein ellipse of the data interval), which R9 would reject at σ ~ 1e-15. R9 is kept as written for that literal truth (R9a). A second
planted truth places the singularity as near as the real fit tolerates (R9b). Both are reported; R9b is the headline.

* Planted truth: f(ζ) = √(ζ_s − ζ) P(ζ), P cubic fixed by f(ζ_k) = Δ_K56(D_k) at D = ∞ (ζ = 0), 100, 10, 3.0425 (values of the stored K 56 formula).
* R9a: ζ_s = 1 (the cut end). Noise-free fit at K 48 and K 56: max |r|/σ ≤ 3.5 over the 1285 rows. Expected to fail; the failure is reported, with its cause, not tuned away.
* R9b: ζ_s = the smallest value on a 1e-3 grid in [1, 1.6] for which the noise-free fits at K 48 and K 56 both have max |r|/σ ≤ 0.83 (the real fit's own maximum, 0.8314 and 0.8294). Control C5 as in R9 (c_10 + 1e-12): must exceed 3.5.
* R10 as written (polynomial truth, exact).
* Noise: 0, 0.15σ_i and 1σ_i (Gaussian, numpy default_rng(seed), seeds 0–4 for the two noisy levels), added to y_i before the same weighted fit.
* Reported per point: planted error |fit_K − f| for K 48 and 56 (an error against a known truth, exact up to the 50-digit coefficient rounding) and planted spread |fit_56 − fit_48|; q = max(err_48, err_56)/spread.
* Headline answer rule: for each Re D, Im D_max = min(first Im where the real spread exceeds 1e-12, first Im where max over the five seeds of the 0.15σ R9b error of K 56 exceeds 1e-12). The scan for planted crossings uses the same Im list as run_values.py.

### Amendment A2 (written 20:56 UTC, after R10 ran at 256 bits and failed; before the rules below ran)

R10 at 256 bits failed (planted.log): the polynomial truth is continued with errors up to 1.1e-28 (K 48) and 6.5e-24 (K 56) at D = 5 + 8i,
against a limit of 1e-30 that assumed the 50-digit rounding to be the only error. Hypothesis to test: the 256-bit normal-equations solve
(weights up to 1e25, the stored fit's own precision) leaves coefficient errors that T_k growth amplifies. Two checks, written now:

* R10' = R10 with the fit and the basis at 1024 bits (same rows, same rule max(1e-30, 3 B_round)). The hypothesis predicts PASS.
* R12: the stored coefficients (256-bit solve, 50 digits) against a 1024-bit refit of the real rows (same K, all 1285 rows; coefficients
  to 80 digits; both evaluated at 100 digits) at every point of steps 2 and 3: |Δ_stored − Δ_1024| ≤ 1e-6 × (K 56 − K 48 spread) at that point.
  Control C7: stored c_10 + 1e-12 must violate the rule at some point.

### Amendment A3 (written 20:59 UTC, after the planted run; before the check below ran)

Results of the planted run that change earlier text (reported again in REPORT.md): R9a passed (noise-free max |r|/σ 0.0015 at K 48, 1.2e-5 at K 56, bar 3.5), so the
A1 expectation that it would fail was wrong. The R9b calibration rule, taken literally, selects ζ_s = 1.000 (it passes the 0.83 bar), the same truth as R9a; the code
started its bisection with the grid value 1.000 untested and returned 1.001. R9a is the headline planted truth; the ζ_s = 1.001 run is a sensitivity run. R10 at 256 bits failed (see A2).

* R13 (independent evaluation of the continuation): Cauchy integral Δ(D) = Δ_inf + (1/π) ∫_0^π ρ(θ) b sinθ / (a + b cosθ − D) dθ, a = (D_s+3)/2, b = (3−D_s)/2, ρ(θ) = Im Σ c_k T_k(2e^{−iθ} − 1) (the representation of hp/formula_cut.py, here for complex D, written anew), 60 digits, mp.quad on 9 equal sub-intervals,
  against the series, at D = 10 + 1i and 5 + 1i, K 48 and K 56. Pass: \|integral − series\| ≤ 1e-20. If the quadrature does not reach that for K 56 it is reported as not done, not loosened.
  Control C8: ρ → −ρ must give a difference above 1e-20.
