# criteria.md: #1203 design study, which gamma points below D 3.0625 would make step 4's planted test pass

Written 2026-12-06 00:58 UTC (clock), after step 4's planted results (`../fits/README.md`: P1 failed) and before any run of `design_fit.py run` on the real table. Order of t5, hc to mm5, 2026-12-06.
Code: `design_fit.py` (sha256 b34fe3a987ce6620b74b9572d181b7fb26658fef9189cfc57dffa80fb41d4694), which imports `../fits/fit_gamma.py` (sha256 dcf71169019fba5de2e69b29d0571aa6f7225340c3cac416c2fd8ca6d93a9e15, checked before the import) for `pl_fit`, `off_fit`, `verdict`, `truths`, `wrong_calls`. Status words as in AGENTS.md.

Planted data only. No solve, and no fit of the real values. The real gamma enters only as the truths' two anchors, gamma(0.044375) and gamma(0.3), exactly as in step 4.
Question: which added gamma points (D below 3.044375) make step 4's planted truths pass P1 and P2? If none does down to D 3.02, then the sign of gamma0 is not decidable by this method on the solves named.

## What was seen before this file

* Step 4's planted run (`../fits/planted.json`): T0 with c = -0.1 is called NEGATIVE in 100 of 100 draws at sd 1e-7, the median gamma0 range of its 16 OFF windows is [-0.1802, -0.0232]. The nine real gamma values print in `../fits/table.txt`; no fit of them was run.
* The measured gamma(M' 128) - gamma(M' 96) changes at seven D (the noise basis, section 3): read from `../fits/inputs/`.
* `design_fit.py` was run on a made-up table (gamma = 0.45 eps^0.3 at the nine eps, not the real values), 1 to 2 draws, sets N9, A1, B1 and the mutations tau0, noneg, ignorenew, to test that it runs and that its exit codes fire. I read those outputs. What they showed, on made-up anchors:
  the windows with eps_max 1 and 0.5 keep T0 c = -0.1's gamma0 at about -0.04 to -0.2 in every set (B1: -0.04 to -0.1 in the windows that use the new point, -0.07 to -0.2 in the others), and adding one point at 0.02 moved the narrow windows' gamma0 from about -0.027 to -0.016.
  The anchors differ from the real ones (and the real gamma at 0.05 to 1 is not 0.45 eps^0.3), so this is a hint, not a result.
* The design below was fixed before the real run: the sets, the windows' rule, the noise scaling and the pass rule are not changed after it.
* **Prediction, written before the run:** no set passes P1 and P2 at noise N1. The expected best case is that T0 c = -0.1 moves from NEGATIVE to OPEN in the sets that reach 0.02 to 0.03, never to ZERO, because the eps_max = 1 and 0.5 windows keep their gamma0 below -0.02. I do not predict SEC (section 5).

## 1. The added points and the sets

D 3.05 (eps 0.05) is already one of the nine (M' 128, `grid_gamma.csv`), and so is D 3.044375 (eps 0.044375, M' 160). Adding D 3.05 changes nothing and is not run. The added candidates are:

| D | 3.04 | 3.035 | 3.03 | 3.025 | 3.02 |
|---|---|---|---|---|---|
| eps | 0.04 | 0.035 | 0.03 | 0.025 | 0.02 |

Nested sets, each the nine plus:

| set | added D | added points |
|---|---|---|
| N9 | none | 0 (step 4's table) |
| A1, A2, A3, A4, A5 | nearest first: 3.04; +3.035; +3.03; +3.025; +3.02 | 1 to 5 |
| B1, B2, B3, B4 | lowest first: 3.02; +3.025; +3.03; +3.035 | 1 to 4 (B5 is A5) |

Two orders, because t5 named "the lowest one, two, three" and a solve gets costlier toward D 3 (the cost estimates are `../desk_tilt/README.md`'s: not repeated or redone here).
"Smallest set" = fewest added points; among sets of equal size the one whose lowest added D is higher. The first PASS of chain A and of chain B are both reported.

## 2. What stays as in step 4, and the one change

Unchanged: the laws (PL, OFF), the fit code, space (gamma, ln gamma) and eps_max in {1, 0.5, 0.3, 0.2}, the verdict and tau 0.02, the truths and their anchors (T0 c in {0, -0.1, -0.25}, T1 gamma0 in {0.03, 0.05, 0.10}, T2 gamma0 in {-0.03, -0.05}), 100 draws per truth and noise level, the seeds
`SeedSequence([20261206, truth index, noise index])`, P1 and P2 of `../criteria_fits.md` section 4.
The truths are evaluated at the added eps by their own form (they are anchored at 0.044375 and 0.3 only).

**Changed: eps_min.** Step 4's eps_min in {0.044375, 0.05} would never use an added point. For a set it is now {the lowest eps of the set, the second lowest}: "all points" and "drop the lowest", the same two cases as step 4's. For N9 this is step 4's 16 variants exactly (checked by `selftest`).
Each set has 16 variants, each window at least 5 points. In A1 and B1 the "drop the lowest" windows are the nine's own windows.

## 3. Noise on the added points, and its scaling

The basis is the measured |gamma(M' 128) - gamma(M' 96)| (the change of gamma from the lower resolution to the finer one), the unit step 4 used for its sd. Seven measured values (D 3.3, 3.2, 3.1, 3.075, 3.0625, 3.05 from `grid_gamma.csv`; D 3.044375 from `gamma_tau_lowD.csv`, M' 96 to 128):

| eps | 0.3 | 0.2 | 0.1 | 0.075 | 0.0625 | 0.05 | 0.044375 |
|---|---|---|---|---|---|---|---|
| change | 1.7e-10 | 5.1e-9 | 8.8e-10 | 1.35e-8 | 4.0e-9 | 6.6e-9 | 2.87e-8 |

The signs alternate, and the values scatter by a factor of about 3.4 (rms in ln) about their ln-ln trend.
**Scaling (an empirical trend of seven scattered points, not a theory):** the trend is change = exp(-23.752) eps^(-1.818), slope standard error 0.70. The sd of an added point is `S(eps) = 5.671 x trend`, where 5.671 is the largest ratio of a measured change to the trend, so S lies on or above all seven measured values.
The sd is taken as a Gaussian error of the point's gamma. The measured change is the difference between two resolutions, so it overstates the finer one's error; but an added point solved at one resolution has no pair, and no such error is known.
The noise levels (`design_fit.py noise` prints the table):

| level | the nine | each added point | role |
|---|---|---|---|
| N1 | 1e-7 | max(1e-7, S(eps)) | scored |
| N2 | 1e-5 | 100 x N1's | reported (step 4's second level) |
| N1s | 1e-7 | max(1e-7, S(0.044375) (eps/0.044375)^(-3.218)), the slope 2 standard errors steeper | reported (growth steeper than the trend) |

N1's added-point sds are 1.0e-7 (eps 0.04), 1.2e-7, 1.6e-7, 2.2e-7, 3.4e-7 (eps 0.02); N1s's 1.1e-7, 1.7e-7, 2.8e-7, 5.0e-7, 1.0e-6.
Common random numbers: the nine's draws are the same in every set (they come first in the stream, so N9 at N1 and N2 repeats step 4's draws), and each candidate has a fixed slot after them.

## 4. Pass rule (per set, at N1)

* **P1:** no wrong call on any of the eight truths, T0 c = -0.25 included. A wrong call is ZERO on T1 or T2, POSITIVE on T0 or T2, NEGATIVE on T0 or T1. OPEN is not wrong.
* **P2:** each of ZERO (T0 c = 0 and -0.1), POSITIVE (every T1), NEGATIVE (every T2) is reached in at least 50% of the draws by every truth of its class.
* **PASS** = P1 and P2. N2 and N1s are reported with the same counts, not scored. Each range is a spread over fit choices, not an enclosure, not a standard error.

## 5. Reported next to the score (not scored)

* For T0 c = -0.1 at N1, the median gamma0 of each of the 16 variants, per set: it shows which windows break the call.
* **SEC**, a secondary rule that is not step 4's and not what t5 ordered: the verdict from only the 8 variants with eps_max 0.3 and 0.2, with the same P1 and P2. It is reported to show whether the wide windows alone cause a failure. It is not used to choose the smallest set.
* The coverage of the true exponent by the spread, and the median gamma0 range, as in step 4.

## 6. Controls (each must fire; `design_fit.py`)

| control | expected |
|---|---|
| `selftest`; `selftest --mutate=lowenv` (envelope scaled by 0.1) | rc 0; rc 1 (the envelope falls below the measured changes) |
| N9 repeats step 4 (`run --step4=../fits/planted.json`) | N9's counts and median gamma0 ranges at N1 and N2 equal step 4's planted cells at sd 1e-7 and 1e-5, to the last digit; otherwise rc 2 and the study stops until the cause is known |
| every set with added points differs from N9 in some N1 cell | otherwise rc 3: the added points moved nothing |
| `run --mutate=ignorenew` (the added points dropped from every fit) on N9 and the largest set | rc 1: the set gives N9's result in every cell |
| `run --mutate=tau0` (tau 0) and `--mutate=noneg` (NEGATIVE folded into ZERO), on the smallest PASS set, or on A5 if none passes | rc 1 each: T0 c = 0 wrong or not ZERO under tau0, T2 called ZERO under noneg |

A control that does not fire is reported as not firing.

## 7. What is reported

The table of all sets (counts per truth at each level), the smallest PASS set of each chain (or "none passes down to D 3.02, so the sign of gamma0 is not decidable by this method on the solves named"), the per-variant gamma0 for T0 c = -0.1, SEC, the controls' exits, the prediction above scored against the result, and the raw commit.
Not quoted: any statement about the real gamma(eps). Where the result says "decidable", it means that these planted truths, with this noise model, are called right by the step 4 rule; it is not a forecast of what the real gamma would give.

Reproduce, from this folder: `~/venv-i1157/bin/python -I design_fit.py run ../fits/table_gamma.csv design.json --procs=15 --step4=../fits/planted.json` (numpy and scipy; one BLAS thread per process).
