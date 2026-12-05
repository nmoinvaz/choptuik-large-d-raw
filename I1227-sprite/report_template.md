# #1227: the cut formula continued to complex D, targets for #1225

Written __NOW__ UTC by the Sonnet agent on the t5 sprite. Nothing committed, pushed or posted; `~/w1227` is unchanged (`git status` clean at main 583f1b1b);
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

__RULES__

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

__T1__

__T2__

## Step 3: how the spread grows off the axis

__T3__

__T4__

Where the spread passes a level is one line per Re D in T4. At Re D = 5 the real spread is already 5.7e-14 on the axis (the planted 0.15σ spread there has median 1.3e-13) and passes 1e-12 at Im D = 0.23.

## Step 4: planted test

Truth f(ζ) = √(ζ_s − ζ) P(ζ), P cubic with f equal to the stored K 56 values at D = ∞, 100, 10, 3.0425 (R9a: ζ_s = 1.000, P = 1.64389 + 2.92978 ζ + 4.77143 ζ² − 0.220232 ζ³; `planted.json`). Data y_i = f at the exact decimal D of each of the 1285 rows, σ_i the rows' σ, the same K, and the same code path as the stored fits (`System`, `basis` of `hp/formula_cut_refit.py`); coefficients to 50 digits into the same evaluator. The planted truth has its only singularity at ζ = 1 (D = 3, the cut end).

Real-axis fit quality of the planted fits (max |r|/σ over the rows; real fit 0.83): noise 0: 1.5e-3 (K 48), 1.2e-5 (K 56); 0.15σ: 0.61, 0.60; 1σ: 4.1, 4.0 (largest over seeds). The real fit's chi2/dof of 0.021 corresponds to residuals of 0.15σ.

**T6. Continuation error against Im D, next to the real spread** (medians over 5 seeds for the noisy columns):

__T6__

**T7. First Im D where each quantity exceeds 1e-12** (planted columns use the maximum over the 5 seeds, T6 the median; planted value = upper edge of the scan bracket; "0.00" means above the level on the axis already for the worst seed):

__T7__

Reading T6 and T7:

* The planted error grows with Im D at the same rate as the real spread: on Re D = 10 the real spread goes 5.6e-17, 7.6e-16, 1.6e-14, 2.9e-12, 2.4e-9 at Im D = 0, 1, 2, 4, 8, and the planted 0.15σ spread goes 6.5e-18, 4.8e-16, 9.3e-15, 1.6e-12, 9.6e-10.
* The real spread lies between the planted spreads at 0.15σ and 1σ at Re D = 10 (Im D ≥ 0.5), Re D = 20 (all Im D) and Re D = 5 (Im D = 4, 8). It is below both at Re D = 5 for Im D ≤ 2 (0.4–0.7 of the 0.15σ spread) and above both at Re D = 50 and on the axis at D = 10, where it is 6e-17, at the f64 floor, which the planted noise model does not reproduce.
* In the noisy runs K 56 amplifies the noise more than K 48: the K 48 error is 0.007 to 1.2 times the K 48–K 56 spread (median over seeds, 10 grid points with spread above 1e-15 at 0.15σ; 5.4 times on the axis at D = 5; `analysis.md` and T6), the K 56 error is about the spread (0.75–1.4 times). Noise-free, K 56 is the better fit (3.5e-20 against 3.7e-18 at 10 + 1i), as expected when only truncation is left.
* The spread as an error indicator fails (q > 10, worst seed) at four points where the planted error is at most 5.6e-16 (10 + 0i, 10 + 1e-6i, 50 + 0i, 50 + 0.5i), and on the axis at D = 5 (q 32 at 0.15σ, 38 at 1σ; planted error 1.2e-12 and 8.0e-12 for the worst seed). Near the axis at D = 5 the spread understates the error by up to 5 times.
* Sensitivity to the truth's ζ_s (T8, 1.000 vs 1.001, same noise seeds): the medians move by at most 0.08 in log10 noise-free and by less than 0.005 in the noisy runs (T8; the noise draws are the same).

**T8.** Sensitivity of the planted medians to ζ_s, max over the 31 points of abs(log10(median(1.001)/median(1.000)))):

__T8__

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
