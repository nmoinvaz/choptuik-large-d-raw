## Pass rules (written before the check ran on real data)

### C1: step 1, the reproduction of Amendment 7's K 48 fit

Command (from `~/out1228/work`, so that nothing is read from the raw folder's directory):
`HP_DIR=$HOME/w1228/hp D_READER=exact OPENBLAS_NUM_THREADS=1 nice -n 10 ~/venv/bin/python -I ~/out1228/scripts/final_a7.py --tilted ~/raw1228/I1206-mac/step1/tilted_points_a7.csv --data-commit b540c8c9e --ns -18.2 --K 48 --out ~/out1228/step1/K48.json`

PASS iff all of: (i) the printed lines equal `I1206-mac/final/final_K48.out` line for line, except the "written ..." path; (ii) the JSON's `Delta_inf`
(25 digits), `Delta_3`, `rows`, `rows_by_group` and all 49 `c` strings equal the stored `formula_cut_refit_ns-18.2_K48_a7.json`'s;
(iii) `max_abs_residual_over_sigma` and `chi2_per_dof` equal the stored floats to 1e-12 relative.
If (i)/(ii)/(iii) fail but Delta_inf agrees to 1e-20 and max |r|/sigma to 0.01, the verdict is "PASS, not bit for bit" and the differences are listed.
Anything else is FAIL and stops the work.
Controls (each must FAIL the same comparison): C1a `D_READER=float` (the registered mutation of the D reader); C1b the K 48 output compared with the stored K 56 file.

### E0: the fit engine (`scripts/fitlib.py`) reproduces the stored fits

The engine builds the normal equations once from the A7 rows (all 1285, the seven formerly excluded direct rows in, as `final_a7.py`), then adds or removes
rows by rank-1 updates of N and g and solves (midpoint solve at 256 bits, as `formula_cut_refit.System`).
PASS iff (a) the engine's A7 K 48 coefficients equal the C1 run's JSON `c` to 1e-40 absolute, and its A7 K 56 coefficients equal the stored
`I1206-mac/final/formula_cut_refit_ns-18.2_K56_a7.json` `c` to 1e-40 (the K 56 file is the stored one; I do not rerun `final_a7.py` at K 56);
(b) for the four new rows, a rank-1 update gives the same coefficients, Delta_inf and grid values as a full rebuild with the rows in the row list (`R.System`), to 1e-30 absolute;
(c) 256-bit and 1024-bit solves agree to 1e-30 absolute in the grid values and Delta_inf, at K 48 and K 56 with the four new rows.
Control E0m: the same rank-1 update with the row's sign flipped (a downdate) must move the grid values by more than 1e-19, and a rebuild with one new row's y shifted by +1e-18
must move the value at that row's D by more than 1e-20 (the engine can see a changed row).

### C2: step 2, the four new rows in the fit (K 48 and K 56)

New rows: the four `direct_s.jsonl` of `I1177-win2/below216_records/D{206.0,196.0,187.5,150.0}/record/` at raw commit 41085c67a's folder (Delta and err_sum read from the file;
sigma = err_sum, not floored: err_sum is above the 1e-25 floor), group `direct`, role `fit`; the row's D is its decimal string, parsed exactly.
Reported: Delta_inf (all digits) and its shift from the A7 fit and from the ladder value, max |r|/sigma over every row and over the four new rows, chi2/dof, the formal sigma of Delta_inf,
and, on D = 70, 80, ..., 240, the K 56 value, the K 48 value and their difference, for the A7 fit and the refit.
Rule (the project bar `MAXS` = 3.5 on |r|/sigma, the same one the A7 fits use for the held-out rows): a new row's fitted residual above 3.5 sigma at either K is flagged as
a defect of the fit, not loosened. Delta_inf with the new rows must stay within E = 7.817e-25 of the ladder value (`formula_cut_refit.ladder()`), the criterion that selected K 48; if not, flagged.

### C3: step 3, leave-one-out over the new rows

For each new row i and K in {48, 56}: miss_i = (formula(D_i) - Delta_i) / err_sum_i, the formula fitted on the A7 rows plus the other three new rows (LOO-3).
Second variant, A7-only: the A7 fit with none of the four, which is what the issue quotes.
Check C3a (reproduces the issue's numbers): the A7-only K 48 miss is within 5% of the issue's 4.7e-20 at D 187.5 (1.0 err_sum) and of 1.25e-18 at D 150 (37 err_sum, 37.3 in I1220-win2/results.md),
and the A7-only K 48 prediction at D 150 equals 1.711867026613914796452512 (the value quoted there) to the 25 digits. Failure is reported as a discrepancy.
Also reported: the predictive z = r / (sigma sqrt(1 + v)), v = w^T N^-1 w, to say how far the misses are from the formal error under the rows' sigmas.
The miss is an out-of-sample difference between two numbers, each with the row's err_sum as its own error (err_sum is a sum of bounds and estimators, `err_sum_basis` in each record); it is not a confidence interval.

### C4: step 4, the design estimate

Candidates: every D with a stored `anm_pin3_D<D>.npz` chain state in `T138-win2/{pilot,chain,chain_o}` (names listed with `ls`; D 74 to 215), plus D 73.0 and 72.8 of `T81/` (the chain pilot's start, `git ls-tree`; the blobs are not checked out),
minus the D that already has a direct row (206, 196, 187.5, 150) or a solve under way (D 180; D 179.5 has no stored state: it started from the degree-2 guess, as D 187.5 did).
A synthetic row at candidate D_c: sigma 5e-20 (the order of the four new err_sum: 3.4e-20 to 6.4e-20), value = the K 48 formula's own value at D_c (variant P, primary);
variants Q (the K 56 value) and M (the mean of both) are sensitivity checks. The K 48 coefficients do not move under P (zero residual); the K 56 fit is refitted.
Objective J = max over the fine grid {67.8, 70, 72.5, ..., 215, 216} of |K 56 - K 48| (the "largest gap spread"). Secondary: the same maximum of the formal sigma of the K 48 formula
(sqrt(T^T N^-1 T), under the rows' sigma; it knows nothing about truncation error), and the RMS of the spread over the fine grid.
Baseline A: the A7 rows plus the four new rows. Baseline B: A plus synthetic rows at 179.5 and 180.0 (the two solves the issue says follow). Greedy: pick the candidate with the smallest J, add it, repeat five times.
This is a design estimate with a synthetic row on the K 48 curve, not a measurement. A real row will disagree with the curve by an unknown amount (D 150 was 37 err_sum off), and the spread proxy is blind to a bias common to K 48 and K 56.
Checks: C4a (null) under P the K 48 coefficients and Delta_inf are unchanged by the synthetic row to 1e-30; C4b the formal sigma never rises at any fine-grid point after an added row (to 1e-12 relative);
C4c Sherman-Morrison coefficients equal the full solves to 1e-30 for 5 random candidates (if the update path is used); C4m mutation: a synthetic row at the K 48 value + 1e-17 must make the K 48 value at D_c move by more than 1e-19;
C4v calibration: the design estimate for adding D 150 (and for all four) to the A7 fit, against what the real rows did (max grid spread of A7 + real rows vs A7 + synthetic): ratio within a factor 3, else the report says the estimate does not predict the real shrink.

### R5: step 5, the recommendation

The first 3 to 5 D of the greedy order on baseline B under variant P, kept if the same first three are within the top 5 of variants Q and M and of baseline A; otherwise the report says where they disagree.
D below 100 carry a risk the order does not price: a chain start was tested only at D 100, 150, 180, 206 (I1220-win2/results.md), and the held-harmonic mismatch of the stored state grows as D falls (first-order dDelta at the held solution: -1.2e-6 at D 100).
The cost is the same (about 54 min) at every D; it is not in the objective.

