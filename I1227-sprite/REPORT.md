# #1227: the cut formula continued to complex D, targets for #1225

Written 2026-12-05 21:04 UTC by the Sonnet agent on the t5 sprite. Nothing committed, pushed or posted; `~/w1227` is unchanged (`git status` clean at main 583f1b1b);
2 unauthenticated GitHub API calls; at most 2 processes at a time, each under `nice -n 10`, every run under 3 minutes. Software: Python 3.14.4, mpmath 1.3.0, python-flint 0.9.0 (FLINT 3.6.0), numpy 2.5.4.
Data: `hp/data/formula_cut_refit_ns-18.2_K48_allrows.json` and `_K56_allrows.json` at main 583f1b1b (byte-identical to raw `I1206-mac/final/*_a7.json`, raw-data HEAD 5d059897; `cmp` run).

## Verdicts

1. **Evaluator (step 1): PASS, controls fire.** mpmath, 60 digits, principal roots. Against an independent real evaluator (python-flint, 512 bits, the repo's form, forward recurrence) the largest difference at D 4, 10, 1000 for K 48 and K 56 is 4.0e-60 (rule 1e-30). Δ(conj D) − conj Δ(D) is exactly 0.0 at D = 10 + 1i (rule 1e-30). The other branch of the square root misses the real formula by at least 2.9e17 (C1). A branch error below the real axis only breaks the conjugate symmetry by at least 1.6e36 (C2). The plain other branch is conjugate-symmetric, so C1 alone does not test the symmetry; that was written in the rules before the run.
2. **Further checks R3–R8, R10′, R11–R13: PASS, their controls fire.** In particular the refit of `hp/formula_cut_refit.py` on the 1285 rows reproduces all 49 and 57 stored coefficient strings exactly; the evaluator reproduces every one of the 1285 rows within the files' own max |r|/σ (0.8314, 0.8294); the Cauchy integral gives the same complex values as the series (differences 2e-45 at K 48, 1e-39 at K 56).
3. **One check failed: R10 (planted pipeline on an exact cubic, fits at 256 bits).** Continuation errors reach 1.1e-28 (K 48) and 6.5e-24 (K 56) at D = 5 + 8i, against a limit of 1e-30. R10′ (same, fits at 1024 bits) passes, so the cause is the 256-bit normal-equations solve, amplified by T_k growth. For this cubic truth the error is below 7e-24 at every point of the grid; for the real rows R12 (below) bounds the same effect at 1.6e-18 of the spread, so it does not matter for 1e-12.
4. **Values at the pilot points (T1, step 2):** given with 17 digits. The K 56 − K 48 spread is 5.6e-17 to 1.6e-14 on D = 10 + {1e-6, 0.25, 0.5, 1, 2} i, 1.0e-16 at 20 + 1i, and 7.3e-11 at 5 + 1i. dΔ/dD at D 10 is −0.077966422399878 (K 48 and K 56 differ by 1.2e-16).
5. **Growth off the axis (step 3):** slow near the axis, then steep, and it depends strongly on Re D (T3, T4). The spread first passes 1e-12 / 1e-10 / 1e-6 at Im D = 0.23 / 1.06 / 3.23 on Re D = 5; 3.5 / 5.8 / not reached on Re D = 10; 10.8 / 22.4 / not reached on Re D = 20; never on Re D = 50 (largest 4.8e-14, at Im D 53.6). The spread is not monotone in Im D: it peaks and falls back as D → ∞, where both fits tend to the same Δ∞.
6. **Planted test (step 4): the method works on a truth analytic in the ζ-disc except at ζ = 1.** The planted error grows with Im D like the real spread; the planted K 48 error is 0.007 to 1.2 times the planted spread at every grid and pilot point where the spread is above 1e-15, except on the axis at D = 5 (5 times; T6). The real spread sits between the planted spreads at 0.15σ and 1σ noise for Re D = 10 (Im D ≥ 0.5) and 20, below both at Re D = 5 (Im D ≤ 2) and above both at Re D = 50 and on the axis at D = 10, where it is at the f64 floor (6e-17).
7. **Two of my own pre-registered expectations were wrong** (amendment A1): R9a was expected to fail and passed (noise-free max |r|/σ 1.5e-3 at K 48, bar 3.5); the R9b calibration rule, taken literally, selects ζ_s = 1.000, the same truth as R9a, but my code started its bisection with 1.000 untested and ran ζ_s = 1.001. Both are reported; the results do not depend on it (T8).

## Answer for #1225

Take K 48 as the comparison value (the selected fit) and K 56 − K 48 as its spread over fit choices. At the f64 accuracy of the solves, about 1e-12, the continuation is a usable target up to Im D ≈ 3.5 on Re D = 10, up to Im D ≈ 10 on Re D = 20, and for every Im D tried (to 5000) on Re D = 50; on Re D = 5 only up to Im D ≈ 0.2 (and there the planted error is already 2e-13 to 7e-13 on the axis, 1.2e-12 for the worst seed), so the pilot point 5 + 1i is good to about 1e-10 only (spread 7.3e-11, planted K 48 error 3.4e-11 at 0.15σ and 2.3e-10 at 1σ) and should be compared at that tolerance. Every other pilot point (10 + {1e-6 … 2} i, 20 + 1i) has a spread of 1.6e-14 or less, below the solves' accuracy. The planted test puts the K 48 error at 0.2–1.2 times the spread at the pilot points other than 10 + 1e-6 i (where both are at the f64 floor), and puts the first Im D at which the planted K 48 error passes 1e-12 at 3.5–4.6 (Re 10) and 13.7–21 (Re 20) for noise of 1σ to 0.15σ, consistent with the real spread's 3.5 and 10.8. These numbers describe the sensitivity of the fit to its inputs for a truth analytic everywhere except at the cut end. They do not show that the true Δ(D) has no singularity in the complex D plane near the axis; that is what the complex solves of #1225 test, and a disagreement larger than the spread would be a finding about Δ(D), not about the fit.

## What was done

All scripts and outputs are in `~/out1227` (commands in the last section). Order: pass rules written (`PASS_RULES.md`, with its timestamps); R1–R7 and controls (`run_checks.py`); refit and data check (`run_refit.py`); the value runs (`run_values.py`), which refuse to start unless the two check files passed; planted test (`run_planted.py`); precision checks (`run_prec.py`); Cauchy check (`run_cauchy.py`). D is parsed from its decimal string everywhere (`mp.mpf(str)`, `arb(str)`); the coefficients and `n_s_exact` are the files' strings. Three amendments to the rules were written after seeing results and before running what they add (A1, A2, A3); their text and times are in the rules section below.

Error bars used in this report:

| quoted | what it is |
|---|---|
| spread K 56 − K 48 | difference of two fit choices on the same rows; not a bound |
| planted error | abs(fit − truth) for a known truth; 0.15σ and 1σ columns are medians over 5 noise seeds (tables.md also gives the maximum); the noise-free column is one run |
| crossing Im D (real spread) | first scan point above the level, refined by bisection to about 1e-4 |
| crossing Im D (planted) | upper edge of the scan bracket: step 0.05 up to Im D 8, then ×1.05 |
| evaluator and precision checks | arithmetic differences (60 vs 100 digits, mpmath vs flint, 256 vs 1024 bits); not statistical |

## Pass rules, as written before the runs

#### Pass rules (written 2026-12-05 20:47 UTC, before any check ran; R10 reworded at 20:47 UTC, also before any run; R11 added at 20:48 UTC after R1–R7 ran and passed (checks.log), before R8–R11 ran)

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

#### Amendment A1 (written 20:52 UTC, after R1–R8, R11 and steps 2–3 ran; before any planted code ran)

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

#### Amendment A2 (written 20:56 UTC, after R10 ran at 256 bits and failed; before the rules below ran)

R10 at 256 bits failed (planted.log): the polynomial truth is continued with errors up to 1.1e-28 (K 48) and 6.5e-24 (K 56) at D = 5 + 8i,
against a limit of 1e-30 that assumed the 50-digit rounding to be the only error. Hypothesis to test: the 256-bit normal-equations solve
(weights up to 1e25, the stored fit's own precision) leaves coefficient errors that T_k growth amplifies. Two checks, written now:

* R10' = R10 with the fit and the basis at 1024 bits (same rows, same rule max(1e-30, 3 B_round)). The hypothesis predicts PASS.
* R12: the stored coefficients (256-bit solve, 50 digits) against a 1024-bit refit of the real rows (same K, all 1285 rows; coefficients
  to 80 digits; both evaluated at 100 digits) at every point of steps 2 and 3: |Δ_stored − Δ_1024| ≤ 1e-6 × (K 56 − K 48 spread) at that point.
  Control C7: stored c_10 + 1e-12 must violate the rule at some point.

#### Amendment A3 (written 20:59 UTC, after the planted run; before the check below ran)

Results of the planted run that change earlier text (reported again in REPORT.md): R9a passed (noise-free max |r|/σ 0.0015 at K 48, 1.2e-5 at K 56, bar 3.5), so the
A1 expectation that it would fail was wrong. The R9b calibration rule, taken literally, selects ζ_s = 1.000 (it passes the 0.83 bar), the same truth as R9a; the code
started its bisection with the grid value 1.000 untested and returned 1.001. R9a is the headline planted truth; the ζ_s = 1.001 run is a sensitivity run. R10 at 256 bits failed (see A2).

* R13 (independent evaluation of the continuation): Cauchy integral Δ(D) = Δ_inf + (1/π) ∫_0^π ρ(θ) b sinθ / (a + b cosθ − D) dθ, a = (D_s+3)/2, b = (3−D_s)/2, ρ(θ) = Im Σ c_k T_k(2e^{−iθ} − 1) (the representation of hp/formula_cut.py, here for complex D, written anew), 60 digits, mp.quad on 9 equal sub-intervals,
  against the series, at D = 10 + 1i and 5 + 1i, K 48 and K 56. Pass: \|integral − series\| ≤ 1e-20. If the quadrature does not reach that for K 56 it is reported as not done, not loosened.
  Control C8: ρ → −ρ must give a difference above 1e-20.

## Results of the checks

| rule | result | value |
|---|---|---|
| R1 | PASS | largest difference to the real flint evaluation 4.0e-60 (K 56, D 4); `checks.json` |
| C1 | fires | smallest difference 2.95e17 (K 48, D 4) |
| R2 | PASS | Δ(conj D) − conj Δ(D) = 0.0 at 10 + 1i, K 48 and K 56 |
| C2 | fires | 1.6e36 (K 48), 3.8e44 (K 56) with the half-plane branch; the plain other branch is conjugate-symmetric (difference 0.0), as noted in R2 |
| R3 | PASS | max abs ζ over the 31 points of steps 2–3 (28 distinct) is 0.53005 (< 1); ζ equals the root-in-the-disc choice of `hp/formula_cut.py` to 6.2e-61 |
| R4 | PASS | 60 vs 100 digits: 4.4e-58 relative |
| R5 | PASS | B_round (rounding of the stored 50-digit coefficients, as an upper bound) at most 1.4e-45 over the grid |
| R6 | PASS | analytic dΔ/dD at 10 vs central difference: 1.0e-41 (K 48), 8.3e-42 (K 56) |
| C3 | fires | without the factor 2/(3 − D_s): differs by 0.67 |
| R7 | PASS | Im Δ(10 + 1e-6 i)/1e-6 vs dΔ/dD: 6.5e-16 |
| R8 | PASS | refit equals the stored coefficients: 49/49 and 57/57 strings, max relative difference 0.0; ball solve certified; rows 1285 = 1236 dd + 38 direct + 11 tilted (`refit_check.json`, `rows_used.csv`) |
| C4 | fires | dropping the row D = 3.031 changes the coefficients by a relative 0.83 (K 48) and 3.4 (K 56) |
| R11 | PASS | max abs(formula − Δ)/σ over the 1285 rows: 0.83144 at D 35.473229 (K 48, bound 0.8324), 0.82944 (K 56, bound 0.8304) |
| C6 | fires | decimal n_s instead of `n_s_exact`: 7.3e6 at D 300 |
| R9a | PASS | noise-free planted fit, max abs r/σ: 1.5e-3 (K 48), 1.2e-5 (K 56); bar 3.5 |
| R9b | PASS (ζ_s = 1.001 run) | 1.3e-3, 1.0e-5; the rule's own answer is ζ_s = 1.000 = R9a |
| C5 | fires | 9.5e12 (c_10 + 1e-12) on the ζ_s = 1.001 truth; run on R9a's own truth: not run (the two differ by 0.1% in ζ_s) |
| R10 | **FAIL** | cubic truth, 256-bit fits: errors 1.1e-28 (K 48), 6.5e-24 (K 56) at 5 + 8i; limit 1e-30 (3 B_round); `planted.log` |
| C5 on R10 | fires | 9.5e12 |
| R10′ | PASS | same at 1024 bits: worst error 1.6e-61, i.e. 1.6e-31 of the 1e-30 limit (`prec.json`) |
| R12 | PASS | stored vs 1024-bit refit: abs(difference) / spread at most 9.7e-23 (K 48), 1.6e-18 (K 56), both at 5 + 0i |
| C7 | fires | stored c_10 + 1e-12 violates R12 |
| R13 | PASS | Cauchy integral vs series at 10 + 1i and 5 + 1i: 1.9e-45 and 2.4e-45 (K 48), 8.6e-40 and 1.1e-39 (K 56) |
| C8 | fires | ρ → −ρ: 1.7 and 3.1 |

R12 also gives a coefficient-level fact (`prec.json`): the stored 256-bit coefficients differ from a 1024-bit solve by up to 7.9e-25 (K 48) and 8.5e-19 (K 56), both at k = 1, and by 1e-36 and 3.5e-32 at the highest orders; the values on the data and off the axis agree far better, consistent with differences along directions the weighted rows barely constrain (not tested separately).

## Step 2: values at the pilot points

**T1.** Step 2: Delta at the pilot points (17 significant digits; spread = |K 56 − K 48|, complex modulus)

| D | K 48: Re Δ | K 48: Im Δ | K 56: Re Δ | K 56: Im Δ | spread | \|ζ\| |
|---|---|---|---|---|---|---|
| 10 + 1e-6 i | 2.5210789195619374 | -7.7966422399877683e-8 | 2.5210789195619373 | -7.7966422399877568e-8 | 5.589e-17 | 0.318487 |
| 10 + 0.25 i | 2.5206345219999967 | -0.019481435493623132 | 2.5206345219999966 | -0.019481435493623100 | 8.07e-17 | 0.31842 |
| 10 + 0.5 i | 2.5193040551535352 | -0.038901965032279566 | 2.5193040551535351 | -0.038901965032279480 | 1.637e-16 | 0.318221 |
| 10 + 1 i | 2.5140228248823168 | -0.077320111591458082 | 2.5140228248823163 | -0.077320111591457587 | 7.615e-16 | 0.317431 |
| 10 + 2 i | 2.4935321655983683 | -0.15087781316588350 | 2.4935321655983643 | -0.15087781316586852 | 1.55e-14 | 0.314357 |
| 5 + 1 i | 3.1978151867732137 | -0.24110545613782912 | 3.1978151867493708 | -0.24110545620634634 | 7.255e-11 | 0.519765 |
| 20 + 1 i | 2.1110718002111382 | -0.021526496198718922 | 2.1110718002111381 | -0.021526496198718952 | 1.033e-16 | 0.186582 |

**T2.** dΔ/dD at D = 10 (real; imaginary part below 1e-40)

| K 48 | K 56 | abs(K 56 − K 48) |
|---|---|---|
| -0.077966422399878334 | -0.077966422399878219 | 1.153e-16 |

## Step 3: how the spread grows off the axis

**T3.** Step 3: spread |K 56 − K 48| on the grid (rows Re D, columns Im D)

| Re D \ Im D | 0 | 0.5 | 1 | 2 | 4 | 8 |
|---|---|---|---|---|---|---|
| 5 | 5.682e-14 | 4.56e-12 | 7.255e-11 | 1.279e-8 | 6.054e-6 | 0.0002878 |
| 10 | 5.589e-17 | 1.637e-16 | 7.615e-16 | 1.55e-14 | 2.945e-12 | 2.382e-9 |
| 20 | 4.927e-17 | 6.22e-17 | 1.033e-16 | 3.267e-16 | 2.857e-15 | 1.186e-13 |
| 50 | 6.211e-17 | 6.357e-17 | 6.786e-17 | 8.372e-17 | 1.389e-16 | 3.612e-16 |

\|ζ\| and Bernstein parameter ρ of x = 2ζ − 1 (|T_k(x)| grows like ρ^k), same grid:

| Re D \ Im D | 0 | 0.5 | 1 | 2 | 4 | 8 |
|---|---|---|---|---|---|---|
| 5 | 0.53005 / 1.0 | 0.52732 / 1.0836 | 0.51976 / 1.1661 | 0.49579 / 1.3082 | 0.4399 / 1.4883 | 0.34831 / 1.6304 |
| 10 | 0.31849 / 1.0 | 0.31822 / 1.0255 | 0.31743 / 1.0514 | 0.31436 / 1.1035 | 0.30328 / 1.2021 | 0.27101 / 1.3516 |
| 20 | 0.18674 / 1.0 | 0.1867 / 1.0097 | 0.18658 / 1.0195 | 0.1861 / 1.0392 | 0.1842 / 1.0786 | 0.17725 / 1.1534 |
| 50 | 0.085425 / 1.0 | 0.085421 / 1.0027 | 0.085411 / 1.0055 | 0.085369 / 1.011 | 0.085203 / 1.0221 | 0.084547 / 1.0442 |

**T4.** Where the real spread first passes a level (first Im D on the scan; largest spread on the scan)

| Re D | > 1e-12 at Im D | > 1e-10 at Im D | > 1e-6 at Im D | largest spread, Im D ≤ 5000 |
|---|---|---|---|---|
| 5 | 0.2266 | 1.057 | 3.229 | 0.0004115 at Im D 10.210 |
| 10 | 3.545 | 5.759 | not reached | 2.161e-7 at Im D 19.252 |
| 20 | 10.84 | 22.4 | not reached | 2.078e-10 at Im D 31.359 |
| 50 | not reached | not reached | not reached | 4.78e-14 at Im D 53.634 |

Where the spread passes a level is one line per Re D in T4. At Re D = 5 the real spread is already 5.7e-14 on the axis (the planted 0.15σ spread there has median 1.3e-13) and passes 1e-12 at Im D = 0.23.

## Step 4: planted test

Truth f(ζ) = √(ζ_s − ζ) P(ζ), P cubic with f equal to the stored K 56 values at D = ∞, 100, 10, 3.0425 (R9a: ζ_s = 1.000, P = 1.64389 + 2.92978 ζ + 4.77143 ζ² − 0.220232 ζ³; `planted.json`). Data y_i = f at the exact decimal D of each of the 1285 rows, σ_i the rows' σ, the same K, and the same code path as the stored fits (`System`, `basis` of `hp/formula_cut_refit.py`); coefficients to 50 digits into the same evaluator. The planted truth has its only singularity at ζ = 1 (D = 3, the cut end).

Real-axis fit quality of the planted fits (max |r|/σ over the rows; real fit 0.83): noise 0: 1.5e-3 (K 48), 1.2e-5 (K 56); 0.15σ: 0.61, 0.60; 1σ: 4.1, 4.0 (largest over seeds). The real fit's chi2/dof of 0.021 corresponds to residuals of 0.15σ.

**T6. Continuation error against Im D, next to the real spread** (medians over 5 seeds for the noisy columns):

| Re D | Im D | real spread K56−K48 | planted, noise 0: err K48 / err K56 | planted 0.15σ (median of 5): err K48 / err K56 / spread | planted 1σ (median of 5): err K48 / err K56 / spread |
|---|---|---|---|---|---|
| 5 | 0 | 5.682e-14 | 7.8e-15 / 5e-18 | 7.1e-13 / 1.9e-13 / 1.3e-13 | 4.8e-12 / 1.2e-12 / 9.1e-13 |
| 5 | 0.5 | 4.56e-12 | 1.3e-13 / 1.9e-15 | 4.4e-12 / 1.2e-11 / 1.1e-11 | 3e-11 / 8e-11 / 7.6e-11 |
| 5 | 1 | 7.255e-11 | 1.3e-12 / 3.7e-14 | 3.4e-11 / 1.3e-10 / 1.8e-10 | 2.3e-10 / 9e-10 / 1.2e-09 |
| 5 | 2 | 1.279e-8 | 6.5e-11 / 5e-12 | 1.4e-09 / 1.7e-08 / 1.9e-08 | 9.2e-09 / 1.2e-07 / 1.3e-07 |
| 5 | 4 | 6.054e-6 | 5.7e-09 / 1.3e-09 | 9.7e-08 / 5.3e-06 / 5.3e-06 | 6.3e-07 / 3.5e-05 / 3.5e-05 |
| 5 | 8 | 0.0002878 | 7e-08 / 3.1e-08 | 1e-06 / 0.00015 / 0.00015 | 7.3e-06 / 0.001 / 0.001 |
| 10 | 0 | 5.589e-17 | 3.7e-19 / 2.2e-21 | 2.9e-17 / 2.8e-17 / 6.5e-18 | 1.9e-16 / 1.8e-16 / 4.1e-17 |
| 10 | 0.5 | 1.637e-16 | 8.9e-19 / 6.6e-21 | 1.1e-16 / 1.1e-16 / 1.1e-16 | 7.3e-16 / 7.1e-16 / 7.1e-16 |
| 10 | 1 | 7.615e-16 | 3.7e-18 / 3.5e-20 | 3.9e-16 / 5.3e-16 / 4.8e-16 | 2.6e-15 / 3.6e-15 / 3.2e-15 |
| 10 | 2 | 1.55e-14 | 5.7e-17 / 8.4e-19 | 4.4e-15 / 1.2e-14 / 9.3e-15 | 2.9e-14 / 8.1e-14 / 6.2e-14 |
| 10 | 4 | 2.945e-12 | 5.8e-15 / 1.8e-16 | 2.6e-13 / 1.6e-12 / 1.6e-12 | 1.7e-12 / 1.1e-11 / 1e-11 |
| 10 | 8 | 2.382e-9 | 1.6e-12 / 1.4e-13 | 3.6e-11 / 9.7e-10 / 9.6e-10 | 2.3e-10 / 6.4e-09 / 6.4e-09 |
| 20 | 0 | 4.927e-17 | 3.7e-20 / 7.5e-22 | 2e-17 / 5.9e-18 / 8.8e-18 | 1.4e-16 / 3.9e-17 / 5.9e-17 |
| 20 | 0.5 | 6.22e-17 | 9.1e-20 / 9.3e-22 | 2e-17 / 1.1e-17 / 1.5e-17 | 1.3e-16 / 7.6e-17 / 9.7e-17 |
| 20 | 1 | 1.033e-16 | 1.9e-19 / 1.5e-21 | 2.2e-17 / 3e-17 / 2.9e-17 | 1.5e-16 / 2e-16 / 2e-16 |
| 20 | 2 | 3.267e-16 | 5.7e-19 / 5e-21 | 4.5e-17 / 1.1e-16 / 9.6e-17 | 3e-16 / 7.1e-16 / 6.4e-16 |
| 20 | 4 | 2.857e-15 | 4e-18 / 4.8e-20 | 2.1e-16 / 8.9e-16 / 8.5e-16 | 1.4e-15 / 5.9e-15 / 5.6e-15 |
| 20 | 8 | 1.186e-13 | 1.2e-16 / 2.5e-18 | 3.8e-15 / 3.9e-14 / 3.8e-14 | 2.6e-14 / 2.6e-13 / 2.5e-13 |
| 50 | 0 | 6.211e-17 | 1.3e-19 / 8.6e-23 | 1.9e-17 / 8.3e-18 / 3.6e-18 | 1.2e-16 / 5.5e-17 / 2.3e-17 |
| 50 | 0.5 | 6.357e-17 | 1.3e-19 / 1.3e-22 | 1.9e-17 / 8.6e-18 / 3.6e-18 | 1.2e-16 / 5.7e-17 / 2.3e-17 |
| 50 | 1 | 6.786e-17 | 1.3e-19 / 2.2e-22 | 1.9e-17 / 9.8e-18 / 3.7e-18 | 1.2e-16 / 6.5e-17 / 2.4e-17 |
| 50 | 2 | 8.372e-17 | 1.4e-19 / 4.4e-22 | 1.9e-17 / 1.4e-17 / 6.7e-18 | 1.3e-16 / 9.6e-17 / 4.5e-17 |
| 50 | 4 | 1.389e-16 | 1.9e-19 / 9.8e-22 | 1.9e-17 / 2.4e-17 / 1.5e-17 | 1.3e-16 / 1.6e-16 / 1e-16 |
| 50 | 8 | 3.612e-16 | 3.8e-19 / 3.1e-21 | 3.1e-17 / 5.4e-17 / 3.4e-17 | 2.1e-16 / 3.6e-16 / 2.3e-16 |

**T7. First Im D where each quantity exceeds 1e-12** (planted columns use the maximum over the 5 seeds, T6 the median; planted value = upper edge of the scan bracket; "0.00" means above the level on the axis already for the worst seed):

| Re D | real spread > 1e-12 | planted 0.15σ: K48 err > 1e-12 | K56 err > 1e-12 | spread > 1e-12 | planted 1σ: K48 err > 1e-12 | K56 err > 1e-12 | spread > 1e-12 |
|---|---|---|---|---|---|---|---|
| 5 | 0.2266 | 0.00 | 0.00 | 0.05 | 0.00 | 0.00 | 0.00 |
| 10 | 3.545 | 4.55 | 3.60 | 3.60 | 3.50 | 2.85 | 2.85 |
| 20 | 10.84 | 21.226 | 13.030 | 13.030 | 13.682 | 9.724 | 9.724 |
| 50 | not reached | not reached | not reached | not reached | not reached | not reached | not reached |

Reading T6 and T7:

* The planted error grows with Im D at the same rate as the real spread: on Re D = 10 the real spread goes 5.6e-17, 7.6e-16, 1.6e-14, 2.9e-12, 2.4e-9 at Im D = 0, 1, 2, 4, 8, and the planted 0.15σ spread goes 6.5e-18, 4.8e-16, 9.3e-15, 1.6e-12, 9.6e-10.
* The real spread lies between the planted spreads at 0.15σ and 1σ at Re D = 10 (Im D ≥ 0.5), Re D = 20 (all Im D) and Re D = 5 (Im D = 4, 8). It is below both at Re D = 5 for Im D ≤ 2 (0.4–0.7 of the 0.15σ spread) and above both at Re D = 50 and on the axis at D = 10, where it is 6e-17, at the f64 floor, which the planted noise model does not reproduce.
* In the noisy runs K 56 amplifies the noise more than K 48: the K 48 error is 0.007 to 1.2 times the K 48–K 56 spread (median over seeds, 10 grid points with spread above 1e-15 at 0.15σ; 5.4 times on the axis at D = 5; `analysis.md` and T6), the K 56 error is about the spread (0.75–1.4 times). Noise-free, K 56 is the better fit (3.5e-20 against 3.7e-18 at 10 + 1i), as expected when only truncation is left.
* The spread as an error indicator fails (q > 10, worst seed) at four points where the planted error is at most 5.6e-16 (10 + 0i, 10 + 1e-6i, 50 + 0i, 50 + 0.5i), and on the axis at D = 5 (q 32 at 0.15σ, 38 at 1σ; planted error 1.2e-12 and 8.0e-12 for the worst seed). Near the axis at D = 5 the spread understates the error by up to 5 times.
* Sensitivity to the truth's ζ_s (T8, 1.000 vs 1.001, same noise seeds): the medians move by at most 0.08 in log10 noise-free and by less than 0.005 in the noisy runs (T8; the noise draws are the same).

**T8.** Sensitivity of the planted medians to ζ_s, max over the 31 points of abs(log10(median(1.001)/median(1.000)))):

| noise | err K 48 | err K 56 | spread |
|---|---|---|---|
| 0.0σ | 0.07 | 0.08 | 0.07 |
| 0.15σ | 0.00 | 0.00 | 0.00 |
| 1.0σ | 0.00 | 0.00 | 0.00 |

Full planted tables (every point, medians and maxima, three noise levels, both ζ_s): `tables.md`.

## What could not be done, and limits

* **No independent value of Δ at complex D exists to compare with.** The formula's continuation is checked against itself (the series against the Cauchy integral, the real fit against the stored one), not against a computation of Δ(D) at complex D; #1225 is that computation.
* **The planted truth has one singularity, at the cut end.** A truth with singularities in the complex D plane near the axis would plausibly be continued with larger error, and the spread may not flag it (untested). I did not plant that case (the issue asks for one planted test); it would show how near to the axis the data allow a hidden singularity.
* **The noise model is a guess:** Gaussian at 0.15σ and 1σ of the rows' σ. The real rows' errors are not Gaussian. The two levels bracket the real spread at Re D = 10 (Im D ≥ 0.5) and Re D = 20, not at Re D = 5 or 50 (T6 bullets).
* **The crossing scan above Im D 8 is a post-hoc extension** (steps ×1.05 to 5000) after the pre-registered scan to 8 found no crossing on Re D = 20 and 50; it is labeled in the code (`cutcont.scan_ims`). The scan to Im D = 8 is the pre-registered one.
* **Near D = 3 the continuation is not usable** (not asked; seen in passing): the files' own Δ(3) = Σ c_k is 2.0395 (K 48) and 13.607 (K 56), against agreement to 1e-9 at D = 3.031 (the data end), and I reproduced both values with the evaluator. Complex D close to 3 inherits this.
* **Raw-data repository:** the task gave `~/out1227` as the output folder and forbade pushing, so nothing was put in a `choptuik-large-d-raw` folder; the outputs are small (`ls ~/out1227`).
* Not run: anything on hp, any process above 2 at once, any run over 3 minutes.

## Discrepancies with the notes and the issues

1. `hp/data/formula_cut_refit_ns-18.2_K56_allrows.json` has `Delta_3` = 13.6074252165858, outside the "Δ(3) is not determined (1.87–2.13 across forms)" of README.md (line 302). The two statements agree in spirit (Δ(3) is an extrapolation of 0.031 beyond the data), but the README range does not contain the K 56 value.
2. The refit's coefficients are reproducible bit for bit from the stated rows, but individually fragile: dropping one row changes some by order 1 relative (C4), and the stored 256-bit solve differs from a 1024-bit solve in c_1 by 8.5e-19 at K 56. Values on the data and off the axis are not affected at the levels of this report (R12). A reader who quotes or compares single coefficients should know this.
3. The JSON `form` text writes u in terms of n_s, the issue in terms of D_s; they are the same (D_s = n_s_exact + 2) and I verified that numerically (R1, R3, R11). The JSON's `form` uses √(u² − 1), the issue's ζ the product of two principal roots; they are equal for Re u > 0, and every point of this report has Re u > 0.
4. AGENTS.md asks that raw output go to the raw-data repository; the task for this run overrides that (see above).
5. Amendment A1 of my own rules was wrong on two counts (see verdict 7); they are kept in the rules section as written.

## Files and commands

All in `~/out1227`; `P = nice -n 10 ~/venv/bin/python -I`.

| step | command | output |
|---|---|---|
| rules | (written first) | `PASS_RULES.md` |
| R1–R7, C1–C3 | `P run_checks.py` | `checks.json`, `checks.log` |
| R8, C4, R11, C6 | `P run_refit.py` (42 s) | `refit_check.json`, `refit.log`, `rows_used.csv` |
| steps 2, 3 | `P run_values.py` (10 s) | `values.json`, `values.log` |
| step 4, R9, R10, C5 | `P run_planted.py` (about 100 s) | `planted.json`, `planted.log` |
| R10′, R12, C7 | `P run_prec.py` (60 s) | `prec.json`, `prec.log` |
| R13, C8 | `P run_cauchy.py` (23 s) | `cauchy.json`, `cauchy.log` |
| tables | `P make_tables.py; P final_tables.py; P analysis.py; P build_report.py` | `tables.md`, `report_tables.md`, `analysis.md`, `REPORT.md` |

The evaluator is `cutcont.py`; the tilted rows are `inputs/tilted_points_a7.csv` (raw `I1206-mac/step1/tilted_points_a7.csv`, blobless clone in `~/raw1227/raw`). The refit and planted scripts import `hp/formula_cut_refit.py` and `hp/formula_cut_fit.py` from `~/w1227/hp` and read the tables at data commit b540c8c9e through `git show`.
