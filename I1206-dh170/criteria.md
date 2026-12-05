# I1206-dh170 criteria (#1206): data, sigma, held-out sets, plants, pass rules, written before any real fit

Written 17:17 UTC 5 Dec 2026 (clock reading, `date -u`). No real fit has run. What I have read of the real data before this section: the
tables' columns and row counts, the direct rows' D, err and source, the tilted records' Delta and file names, the dd table's
x-chart rows D 3.04315-3.05 (their dM), and the stored formula's coefficients. Changes go under Amendments with a clock reading,
before the run they affect. Nothing below is loosened to make a result pass.

## Orders that changed the plan

- t5, 5 Dec: use #1205's n_s from the start, skip the -9 pass. #1205 (dh370, comment 7441882598, raw I1205-dh370 b32110ccc): nearest
  singularity at D -16.0 (ratio fit; Dlog -16.5), so in n = D - 2 about -18.0 to -19.3; default n_s = -18.2, scan -18 to -20. The type
  (square root or pole) is not resolved. n_s = -9 is excluded by #1205 and is not run.
- #1205 also reports seven direct rows inconsistent with a smooth series at their quoted errors (chi2/dof >= 2.7e4 with them, 0.2-0.5
  without): D 250, 253.068, 255.055, 256.569, 258.068, 259.0, 259.8994. They are handled below.

## Fit form

Delta(D) = sum_{k=0}^{K} c_k T_k(2 zeta - 1), zeta = u - sqrt(u^2 - 1), u = (2 n - (1 + n_s)) / (1 - n_s), n = D - 2, as
`hp/formula_cut_fit.py`. Weighted least squares by the normal equations in python-flint (arb) at 256 bits, solved on midpoints, as that
script. Delta_inf = sum (-1)^k c_k. The new script is `hp/formula_cut_refit.py`; `hp/formula_cut_fit.py` and `hp/data/formula_cut.json` are
not touched.

Precision control: every fit is rerun at 1024 bits. The 256-bit fit is precision-valid when its Delta_inf agrees with the 1024-bit one to
1e-3 E and every held-out residual to 1e-3 sigma. #1205 found 256 bits wrong for its set at K >= 20, so this can fail. If it fails at a
K, the verdict at that K is read from the 1024-bit fit and the report says so; the 256-bit figure is still listed.

## Data (pinned at main fae52d9b)

| set | rows | sigma | note |
|---|---|---|---|
| dd and lowD points | as `formula_cut_fit.py` `points()` and `dropped()`, run on the tables at fae52d9b (`--data-commit fae52d9b`) | as that script: Delta_err (low-D rows: change from the lower M) floored at 1e-15; 1.2e-9 for lowD-M80, 1e-12 when Delta_err is empty | the same code path as the stored fit |
| direct rows | `delta_all.csv` kind `direct` at fae52d9b, 36 rows | max(err, 1e-25), err the table's `err` (the solve's err_sum, a bound, not a statistical sigma) | see exclusions |
| tilted rows | converged records of raw I1153-*: D, M, Delta | the model below | held-out rule below |

Exclusions and special rows, all named here:
- The seven direct rows above (D 250, 253.06821491606533, 255.05502977642467, 256.5686101485725, 258.06797467813294, 259.0,
  259.89943950473935): in neither the fit nor a held-out set. The fit's prediction at each is reported in sigma and in absolute value
  (an independent test of #1205's finding with a different basis). A variant fit with them in, at their err, is reported for the selected K.
- D 1414 (err 5.3e-10, "held bias, first order"): in the fit at its own sigma, and it counts in no held-out rule (its test is vacuous).
- The tilted D 3.04315 rows: left out (the dd table already holds that solve, M 384, to 2e-15).
- Not in the fit, reported as checks: the chain_fit, pinned, qd and ladder_fit rows of `delta_all.csv` (D 67.7-5657). The gap D 67.8-245
  has no fit data, so the formula's difference to the chain_fit rows there is the gap check, listed per K.
- Direct-row sigma floor sensitivity: 1e-23 and 1e-21, reported at the selected K.

### Tilted rows: what sigma is (an assumed model, not a measurement)

The records carry no error field. The values (M 320 or M 384, A 0.00145 except D 3.031 at 0.0025) are the 14 converged records of
raw I1153-dh610 and I1153-macm3 (the script's table must reproduce them; D 3.030 below). sigma:
- D 3.0425 and 3.0430 (both M): the M 384 value, sigma = |Delta(384) - Delta(320)|, the dd table's dM convention.
- Single-M rows: sigma = 3 x m(D), m(D) = exp(a + b D) the least-squares line of ln dM over the dd table's eight M 384 x-chart rows
  D 3.04315, 3.04335, 3.04355, 3.04375, 3.044375, 3.045, 3.0475, 3.05 (dM 1.0e-10 down to 2.1e-11), extrapolated down to D 3.031. The
  factor 3 covers the extrapolation. A model check that can fail: m(3.0425) and m(3.0430) must be within 25% of the measured pair
  differences 1.164e-10 and 1.042e-10 (the control halves the slope b and must fail it).
- Sensitivity (reported, at the selected K): the sigma of the single-M rows times 1/3 and times 3.
- Held-out residuals are always printed in absolute value as well as in sigma.

D 3.030 (M 320): dh610's third solve (p5y, A 2.5e-3) was running at 17:13 UTC. It enters the data only if a converged record is on raw
origin/main when the real fit starts, and then as a single-M row. Otherwise it is left out and the report says so.

## Held-out sets (fixed here)

- H_t, the four lowest D among the tilted rows in the fit's data (without D 3.030: D 3.031, 3.0325, 3.033, 3.035; with a converged D 3.030:
  3.030, 3.031, 3.0325, 3.033).
- H_d, every third direct row: the 28 direct rows left after the seven exclusions and D 1414, in D order, indices 0-27, those with
  index mod 3 = 2: D 263, 300, 432, 747, 1291, 2231, 4000, 6666, 20000 (9 rows). Both ends (D 245.6366 and 50000) stay in the fit. The
  script asserts this list.

The fit that is tested leaves H_t and H_d out. The deliverable is the refit on all rows (except the exclusions) at the selected K.

## Scan, selection and pass rule

- K in {16, 20, 24, 28, 32, 36, 40, 48}; n_s in {-18.0, -18.2, -18.5, -19.0, -19.3, -20.0}; primary n_s = -18.2.
- PASS(n_s, K) iff (a) max |r| over H_t <= 3.5, (b) max |r| over H_d <= 3.5, (c) |Delta_inf(fit) - Delta_inf(ladder)| <= E,
  and (d) the fit is precision-valid (above). r = (formula - Delta) / sigma. Delta_inf(ladder) = 1.643893745125357513722869 and
  E = 7.817235983191253e-25, `hp/data/ladder_fit_real22.json` (22 points, `ok` true), read by the script and asserted.
- Selected K: the smallest K with PASS at K and at the next K in the scan. None passes: the K with the smallest worst ratio
  W = max(max|r_Ht|/3.5, max|r_Hd|/3.5, |dDelta_inf|/E) is reported with which bar it misses, by how much and at which D.
- The coefficients file is for n_s = -18.2 at its selected K. If -18.2 has no K that passes and another scanned n_s has one, that file is
  written as well and both are reported.
- Reported with every fit, not rules: chi2/dof and max |r|/sigma over the fitted rows, the formal sigma of Delta_inf
  (sqrt(a^T N^-1 a), a_k = (-1)^k: a formal 1-sigma under the quoted sigmas, not a fit-choice spread and not an enclosure), the
  Delta_inf spread over the passing K and n_s (a spread over fit choices), and Delta(3).
- What each +/- is: E is the ladder fit's error as stored in its JSON (its own definition, read from the file); err_sum is a solve's
  bound; the dd table's dM is the change from the lower M; the tilted single-M sigma is the assumed model above.

## Planted truth (before the real fit)

Plants are closed forms in the form's own variable, evaluated at 80 digits: Delta_p(D) = 1.64389 + 0.8 z (1 + z / 2) + A F(z), z = zeta(D)
at n_s = -18.2 (the plant's map, fixed), A = 0.05, and F the singular part:

| plant | F(z) | singularity z_s | what it stands for |
|---|---|---|---|
| S1 | sqrt(1 - z / z_s) | -1 | square-root branch at the cut's end (D -16.2) |
| S2 | sqrt(1 - z / z_s) | -0.42 (D -20, beyond the end, inside the disc) | the hardest: Chebyshev ratio about 3.1 per order |
| S3 | Re sqrt(1 - z / z_s) | exp(i 131.8 deg) (D -13, inside the cut) | a complex pair on the cut |
| P1 | Re 1 / (1 - z / z_s) | exp(i 131.8 deg) | a pole pair on the cut (#1205 cannot tell S from P) |

Delta_inf of a plant is 1.64389 + A exactly (F(0) = 1). The plants have the real Delta's size (range 0.8) and the real fit's variable;
they say what the weighted fit, the sigma pattern (1e-9 to 1e-26) and the truncation at K do to a function of known type and position.
They are not the physics and share the form's variable with the fit; they share nothing else.

Each plant is sampled on the same D list as the real fit (all rows, the held-out and the seven excluded ones treated as the real fit
treats them), with the real sigma per row, plus Gaussian noise of that sigma, seeds 1-5. The same code path, scan (K, the plant fit at
n_s = -18.2) and selection rule apply. Plant pass: PASS at a selected K, with the plant's Delta_inf in place of the ladder's in rule (c),
in at least 4 of 5 seeds, and the coefficient rule below. A plant that fails is reported with its W and by which rule. A plant control that
fires on real-data fits stops the work until the cause is known.

- Coefficient rule: the noise-free fit's coefficients c0_j (the same K, rows and sigma, no noise); the noisy fit must have
  |c_j - c0_j| <= 4.5 sigma_j for every j (sigma_j = sqrt((N^-1)_jj), the formal sigma).
- Mutated plant (must fail): in the noisy fit of each plant (seed 1) at the selected K, replace c_j by c_j + 10 sigma_j for each
  j in {1, K/2, K}, one at a time. Each mutated formula must fail the combined rule (any of the coefficient rule, (a), (b), (c)). The
  coefficient rule fires by construction; the report says which of (a)-(c) fire as well.
- Misspecified cut (reported, not a pass rule): the S1 and S2 data fitted with n_s in {-18.0, -19.3, -20.0}: shows how much the n_s
  scan can tell.
- Real-data analog of the mutation: the final formula with c_j + 10 sigma_j must fail (a)-(c) on the real held-out sets at the same
  rules, reported.

## Order of work

1. `scripts/step1_table.py`: the tilted table from the records (values, M, sigma and its kind) and the stored `formula_cut.json`'s
   prediction against each (reproduces t5's statement that the stored formula predicts the tilted points to their own precision; for
   the rows the fit reads, in sigma, with its control c_0 + 1e-9 failing). The script's checks (1)-(4), exit 1 on a failure, are written in its
   docstring before its first run: the converged (D, M) set equals the 14 listed, duplicates agree to 1e-12, the sigma model is within 25% of
   the two measured pair differences (its control, slope halved, must fail that), and the stored formula is within 3.5 sigma of every row the
   fit reads (its control must fail that). A FAIL of (4) is a finding to report, not a reason to change the bar. The stored formula against the direct rows too.
2. The plant at n_s = -18.2 and its controls.
3. The real fits, 256 and 1024 bits.
4. `hp/data/formula_cut_refit_ns18.2.json` (the name is set by the script from n_s), the commit, `result.md` from the JSON by a script.

## Amendments

### Amendment 1 (plants, 17:18 UTC 5 Dec, before any fit or plant run)

The plant section was first written with #1205's e-series plants (`plant_values`). Their Taylor-subtracted singular term is of order 1e2-1e3
at D 3-4 (e up to 1), so they cannot be sampled over D 3.03-5e4. Replaced by the zeta-variable plants above. Nothing else changed.

### Amendment 2 (record, 17:23 UTC 5 Dec: a real-data fit ran before the plants)

A timing check of `hp/formula_cut_refit.py` fitted the real rows once at K 32, n_s -18.2 (256 and 1024 bits) and printed the held-out
residuals before any plant had run. It showed H_t at -102 to -65 sigma, H_d at +25, 3.1e5, -6.2e3, ..., and Delta_inf 1.4e-23 above the
ladder's (18 E). The two precisions agree to 25 digits. No rule, set, floor or bar was changed because of it. The plants run next on the same code
path, and whatever they show about the setup is reported. Raw origin/main 65491a9b8 holds no converged D 3.030 record (step 1 rerun
17:22 UTC: the converged (D, M) set is unchanged), so D 3.030 stays out.

### Amendment 3 (held-out statistic, 17:27 UTC 5 Dec, before any scan; the plants' result)

The noisy in-class plant S1 fails rule (b) at every K (max |r| over H_d 27 to 1.9e3 sigma, seed 1; noise-free it passes at K 28 and up,
so the code path is right: scripts/plants.py, `diag/diag_heldout_S1.out`). Cause: a held-out row has r = Delta_fit - Delta with variance
sigma^2 (1 + v), v = w^T N^-1 w, w = T / sigma, N the held-out fit's normal matrix, and v is 1e3 to 1e7 at D 300 and 432 (precise rows,
1.7e-25 and 1.3e-25, between neighbours at 1e-20) and 5 at D 747. Their sigma is not reachable from the other rows, so r/sigma cannot be
within 3.5 for an exactly right model. Leave-one-out has the same limit (3 to 6 of 28 rows over 3.5). Over the same fits
z = r / (sigma sqrt(1 + v)) has max |z| 1.3 to 2.7 for H_d: the statistic is N(0, 1) for the right model.

Change: rules (a) and (b) read max |z| over H_t and over H_d (v from the 1024-bit N^-1, the same for both precisions), at the same bar 3.5.
The bar, the sets, the K and n_s scans, rule (c) (Delta_inf within E), rule (d) and the selection are unchanged. The old statistic r/sigma
(rules a0, b0) is computed and printed for every fit, plants and real data, and is not a rule. Before this change the real data were fitted
once (Amendment 2): there z at D 300 would still be of order 1e2 (r 3e5 sigma, sqrt(1 + v) about 2e3), so the change is not made to pass
it. The change is shown to be able to fail: the plant at K 16 and 20 (truncation), the misspecified-cut plants, and the mutated plants must fail
under (a), (b) or (c) as before. A plant that misses the bar under z is reported with its W.

### Amendment 4 (record and diagnostics, 17:33 UTC 5 Dec, after the primary scan, before any variant)

Primary scan (scripts/scan_real.py, `real_primary.out`, 50 s): no K passes at two successive scan points at any of the six n_s. Smallest
W is 36 at K 32 for n_s -18.2, from H_d (D 300: z 123, D 432: -126) and Delta_inf (18 E). At K 40 and 48 H_t passes (z under 2)
and the large-D rows come in (D 20000: -2.7 at K 48), but D 263, 300, 432 and 747 stay at z 83, 197, -84, -20, and K does not reduce them.
No rule, set, bar or floor is changed by this.

Added, as diagnostics that are reported and are not rules: (i) leave-one-out over the direct rows at D >= 245 and over the fit rows of H_t's
neighbours (n_s -18.2, K 40 and 48, 1024 bits), each as r in absolute units, r/sigma, v and z, to see which rows the others cannot
predict; (ii) the pre-registered variants run as written (floors 1e-23 and 1e-21, tilted sigma x1/3 and x3, the seven excluded rows in
the fit). The selection rule and its K list (16 to 48) stay as above; a K above 48 is not added to the rule. The coefficient file is
written at n_s -18.2 and the K of the smallest W (the rule's fallback), and the K 48 fit that keeps Delta_inf within 1.2 E is
written beside it with the miss stated.

### Amendment 5 (post hoc variant "drop650", 17:37 UTC 5 Dec, after the variants and the leave-one-out, before the variant runs)

Result of Amendment 4's runs (all six variants, `real_*.out`; `diag/diag_real_loo.out`): no K passes in any of them. The leave-one-out at n_s -18.2
(K 40 and 48) shows the direct rows disagree with every smooth cut fit of the others, at their stated sigma:
 - coarse rows: D 245.64, 259.903 and 265.08 are off by 2.2e-18 to 3.0e-18 (85 to 480 sigma), while D 263, 267 and 330 (the same stated
   sigma, 1e-20 to 2e-20) are within 3.5 sigma;
 - precise rows (stated sigma 1.0e-25 to 1.7e-25): D 300, 360, 432, 519, 622 are off by 2.9e-20, 1.1e-21, 1.0e-22, 1.7e-23, 4.1e-24 at K 40
   (z 121, -62, 40, -27, 15), and D 747 and above by 6e-25 and less (|z| 3 to 7 at K 40).
So the stated sigma at D 245 to 622 is not the scatter of those rows about a smooth curve (the offset falls with D; K 40 and 48 differ by 2.6x at D 300).

Variant "drop650": the direct rows with D < 650 (the 7 excluded rows, D 245.64, 259.903, 263, 265.08, 267, 300, 330, 360, 432, 519, 622) leave the fit and
the bars and are predicted by the final fit and reported. H_t, D 1414 and the direct rows from D 747 stay, and H_d' = {747, 1291, 2231, 4000,
6666, 20000}. The cut at 650 is read off the leave-one-out above (622 fails at both K, 747 is the first inside 3.5 at K 40), so it is post hoc.
Same bars as the rule: max |z| over H_t and over H_d' at most 3.5, Delta_inf within E of the ladder's, precision valid, smallest K that passes
at K and the next scan K, n_s as in the scan. It can fail (H_t, H_d', Delta_inf) and cannot turn the pre-registered result into a pass: the
report gives both. Code path and plants are as for the primary scan (only the row set differs).

### Amendment 6 (the reader only: D parsed exactly; the rerun of the registered rule, 18:16 UTC 5 Dec, before any rerun fit)

Order (t5, 5 Dec, after #1219, issue reopened): rerun the registered rule (Amendments 1-4, not 5) with every D read as the exact decimal of its
table string. #1219 (raw I1219-dh170, comment 7442883644) found that the tables' D strings are exact decimals (the direct solves and the
ladder band are made at them) and that this run read them with float(): the fit's basis, the plants' sample points, the leave-one-out and the
held-out z (they take their rows from the same loader), final_report's gap rows and eval_check. The float differs from the string by up to
0.46 ulp at the D 245.6-265.08 direct rows (D 259.903: -0.352 ulp, a shift of -3.1e-18 in Delta).

Changed (the reader and nothing else):
- Row D for the basis, the plants and every evaluation = the exact decimal of the table's string: the direct rows' and the gap rows' `D` column
  of delta_all.csv, the tilted rows' `D` of step1/tilted_points.csv, the dd and lowD rows' `D` (the script keys them by round(float, 6) and the
  string is that float's repr for all 1263 + 174 rows, checked by `reader_check.py`). It is taken as the midpoint of arb(string) at 1024 bits,
  the same number at 256 and 1024 bits. Roles (H_t, H_d, the seven excluded rows, D 1414) are still found by the float, as before.
- `D_READER=float` (an environment variable of `hp/formula_cut_refit.py`, default `exact`) restores the old reader.
- The code is branch wip/i1206-exactd of the code repository (from wip/i1206 8a74707d); the scripts of this folder read `R.D_READER`.

Not changed: the rows and their sigma, the floors, the seven exclusions, H_t and H_d, the K list, the n_s list (n_s itself stays the double
nearest the decimal, n_s_exact in the JSON), the form, 256 and 1024 bits, rules (a)-(d) with z at 3.5, the selection rule, the plants (closed
forms and seeds, now sampled at the exact D), Delta_inf(ladder) and E, the sigma model of the tilted rows. Amendment 5's variant is not run.

What is run, in the folder `exactD/`: `reader_check.py`; step 1 (checks 1-4, and the tilted CSV must be byte-equal to `step1/tilted_points.csv`);
the plants (`plants.py`: four plants, five seeds, coefficient rule, mutated and misspecified); `scan_real.py` at the six n_s and the five variants
of Amendment 4 (floors 1e-23 and 1e-21, tilted sigma x1/3 and x3, excluded rows in); the leave-one-out and held-out diagnostics of Amendments 3
and 4; coefficient files at n_s -18.2 for the selected K, or, if none passes, for the K of the smallest W and for K 32 and 48 as before;
`final_report.py`, `eval_check.py` and `gap_by_D.py` on them. New: `rows_below650.py` writes, for every direct row below D 650, its own
column of z (z of the registered statistic where the row is in H_d: D 263, 300, 432; the leave-one-out z of the all-rows fit for the rows in the
fit; the final fit's prediction for the excluded rows), at the K of the rerun's smallest W and at K 32, 40, 48.

Controls (must be able to fail):
- Reader mutation: `D_READER=float` on `scan_real.py` (primary) and `plants.py` must reproduce the old outputs (`real_primary.out`,
  `real/scan_primary.json`, `plants/plants.out`): the same W, z and selected K to the printed digits. If it does not, the old result is not
  reproduced by the code and the rerun's comparison stops there.
- `reader_check.py`: exact reader equals the string to 1e-60 on every row; the float reader must be off by at least 0.3 ulp on some row (it is,
  by construction at D 259.903 and 245.6366); under `D_READER=float` the check must exit 1.
- `eval_check.py` keeps its n_s control (decimal n_s must exceed the producer's bound) and gains the float-D control on the tilted rows.

Expectations written before the run (they can fail, nothing below is a bar): (E1) the registered rule still fails at every n_s. The rows the
reader moves are the non-integer D in 245.6-265.08 (shift 0.03 to 0.46 ulp, 1.5e-19 to 4.3e-18); the registered fit carries D 245.64, 259.903
and 265.08 at sigma 1e-20 and the misfit of the others at D 263-622 is at integer D (250, 263, 267, 300, 330, 360, 432, 519, 622), which the
reader does not move. For the formula of the drop650 fit, the miss at D 259.903 falls from 593 to 115 sigma, at 265.08 from 184 to 67, at
256.57 from 8.6e3 to 2.2e3, and D 250, 300, 360, 432, 519 stay at 5e3 to 5e6 sigma (#1219 `trace/direct_rows_K40_drop650.out`). So I expect
H_d (D 300, 432) to stay above the bar at every K. (E2) The tilted rows and the dd rows move by under 1e-4 sigma (#1219 measured 1.2e-5 at most
on the tilted rows); the dd rows' effect is measured in this rerun and reported. If the rule passes at some K, that K is reported with its W and
nothing else is built on it before t5 reads it.
