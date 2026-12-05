# #1228: which direct solves in D 67.8–216 cut the formula's gap error (desk task)

Status: IN PROGRESS. Verdicts are filled in at the end. Written by the sprite agent (Sonnet 5.5) for t5; nothing committed, pushed or posted.

Environment: `~/venv/bin/python` 3.14.4, python-flint 0.9.0, numpy 2.5.4; worktree `~/w1228` at main 583f1b1b (hp/formula_cut_fit.py, hp/formula_cut_refit.py,
hp/data/ladder_fit_real22.json and the three tables are byte-equal to b540c8c9e, the A7 data commit: `git diff --stat b540c8c9e HEAD -- <those>` is empty);
raw data: `~/raw1228` (blobless sparse clone of choptuik-large-d-raw at 5d059897, folders I1206-mac, I1177-win2, T138-win2, I1220-win2);
scripts in `~/out1228/scripts` (copies of `I1206-mac/scripts/final_a7.py` and `scan_lib.py`, `cmp`-identical to the raw files), outputs in `~/out1228`.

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

## Results as run (filled in as the checks ran)

### C1: step 1, reproduction of Amendment 7's K 48 fit: PASS, bit for bit

Command as in the rule; `step1/K48.out`, `step1/K48.json`, comparison `step1/compare_C1.txt` (`scripts/compare_c1.py`). Run time about 1 min.

| quantity | sprite | stored (`I1206-mac/final/final_K48.out`, `formula_cut_refit_ns-18.2_K48_a7.json`) |
|---|---|---|
| Delta_inf | 1.643893745125357513722869 | 1.643893745125357513722869 |
| max abs r/sigma | 0.8314446672585682 | 0.8314446672585682 |
| chi2/dof | 0.022537138388627347 | 0.022537138388627347 |
| rows | 1285 (dd 1236, direct 38, tilted 11) | 1285 (same) |
| Delta_inf - ladder (final fit) | -6.715e-26 | -6.715e-26 |
| 49 coefficients (50 digits) | all equal | |

Controls (both fire as required): C1a `D_READER=float` (`step1/K48_float.out`): Delta_inf 1.643893745125357513722821, max |r|/sigma 10784, all 49 c differ, VERDICT FAIL (`step1/compare_C1a_control.txt`);
C1b the K 48 output against the stored K 56 file: VERDICT FAIL (`step1/compare_C1b_control.txt`).
The hp code and tables are the same as at the data commit (empty `git diff --stat b540c8c9e HEAD` on the five files), python-flint 0.9.0 as the stored run.

### E0: the fit engine. PASS on values, FAIL as written on coefficients (rule amended after the result; see below)

`scripts/fitlib.py`, run by `scripts/step2.py` (`step2/step2.out`, `step2/step2.json`; 39 s plus 33 s of row loading). N has cond 8.8e50 (K 48) and 1.4e55 (K 56) (`step2/diag2.out`).

| check | result | rule | verdict |
|---|---|---|---|
| E0(a) engine's A7 coefficients against the stored fits | K 48 vs the C1 JSON 4.8e-50, K 56 vs `formula_cut_refit_ns-18.2_K56_a7.json` 3.0e-50 (max abs difference of the 50-digit `c`) | at most 1e-40 | PASS |
| E0(b) rank-1 update against a full rebuild, 4 new rows, grid values and Delta_inf | grid values at most 6.3e-37 (K 56, 256 bits), Delta_inf at most 3.1e-41 | at most 1e-30 | PASS |
| E0(b) the same, coefficients | 4.4e-25 (K 48) and 2.0e-19 (K 56) at 256 bits | at most 1e-30 | **FAIL as written** |
| E0(c) 256 against 1024 bits, grid values and Delta_inf, with the four rows | grid 5.4e-41 (K 48), 2.8e-36 (K 56); Delta_inf 5.4e-45, 8.2e-41 | at most 1e-30 | PASS |
| E0m controls | a downdate moves the grid by 2.1e-16; a +1e-18 shift of one row's value moves the fit at that D by 9.9e-19 | more than 1e-19 and 1e-20 | both fire |

The coefficient part of E0(b) was a mistake in the rule: a coefficient vector at cond 1e51 to 1e55 is not determined to 1e-30 by a 256-bit solve. The rebuild at 256 bits differs from the rebuild at 1024 bits
by 1.1e-24 (K 48) and 6.4e-19 (K 56), and the rank-1 fit differs from the rebuild by less than that (`step2/diag2b.out`, `scripts/diag2b.py`), so the gap is the 256-bit solve's own noise in
directions the values do not see. The rule is amended to values and Delta_inf (the quantities every table below uses), and E0(c) bounds their noise at 2.8e-36, 16 orders under the smallest sigma used (5e-20).
This amendment was made after I saw the coefficient numbers. One by-product: the coefficients stored in `I1206-mac/final/*.json` are good to about 1e-24 (K 48) and 6e-19 (K 56) only, not to 50 digits; their values are good.

### C2: step 2, the four new rows in the fit (K 48 and K 56, 256 bits; 1024-bit values equal to E0(c))

New rows (read from the files `I1177-win2/below216_records/D<D>/record/direct_s.jsonl`, 41085c67): D 150.0 Delta 1.711867026613914795203556500270791869725, err_sum 3.351200431169999e-20;
D 187.5 1.698455386500742255428141775780489119411, 4.661839367601264e-20; D 196.0 1.696119945010719991629185405599545172499, 5.312823288729647e-20; D 206.0 1.693616144903736112835829955686822851402, 6.444039148548381e-20.
The fit has 1289 rows. (The table's err is rounded to two digits, 3.4e-20 etc.; err_sum in full is used here.)

| | K 48, A7 | K 48 + 4 rows | K 56, A7 | K 56 + 4 rows |
|---|---|---|---|---|
| Delta_inf (25 digits) | 1.643893745125357513722869 | 1.643893745125357513722869 | 1.643893745125357513722869 | 1.643893745125357513722869 |
| Delta_inf - ladder (E = 7.817e-25) | -6.715e-26 | +3.393e-25 (0.43 E) | -1.278e-25 | -1.463e-25 (0.19 E) |
| Delta_inf shift from A7 | | +4.065e-25 | | -1.850e-26 |
| max abs r/sigma, all rows | 0.831 | 1.332 (D 622, a direct row, sigma 1.6e-25) | 0.829 | 0.830 |
| max abs r/sigma on the 4 new rows (D 150, 187.5, 196, 206) | | 0.418, -0.279, -0.139, -0.055 | | 0.008, -0.112, -0.051, -0.018 |
| chi2/dof | 0.02254 | 0.03474 | 0.02123 | 0.02119 |
| chi2 (total) | 27.86 | 43.08 (+15.2) | 26.07 | 26.10 (+0.04) |
| formal sigma of Delta_inf (rows' sigmas) | 2.844e-25 | 2.642e-25 | 3.471e-25 | 3.145e-25 |

The sign of r is formula minus value. No row passes the 3.5 bar at either K, and Delta_inf stays inside E. K 56 takes the four rows at no cost. K 48 takes them by moving the formula at the
high-D direct rows (D 519 to 1291, sigma about 1e-25) by up to 1.3 sigma of those rows (D 622: -0.20 to +1.33; D 1291: 0.00 to +1.00; `step2/diag2.out`) and pays 15 units of chi2 for four rows
(the mean contribution of a row is 0.03). All of this is inside the 3.5 bar, so it is a strain and not a failure.

K 56 - K 48 on D = 70 ... 240 (`step2/grid.csv` has the 25-digit values and the formal sigmas of both orders; the K 56 value minus the K 48 value, absolute):

| D | A7 | with the four rows | | D | A7 | with the four rows |
|---|---|---|---|---|---|---|
| 70 | -1.226e-16 | +6.839e-17 | | 160 | -4.531e-19 | +1.421e-20 |
| 80 | -1.321e-16 | +1.489e-17 | | 170 | -1.946e-19 | +1.594e-20 |
| 90 | -8.871e-17 | -2.605e-18 | | 180 | -8.216e-20 | +1.133e-20 |
| 100 | -4.893e-17 | -4.207e-18 | | 190 | -3.393e-20 | +6.758e-21 |
| 110 | -2.443e-17 | -2.533e-18 | | 200 | -1.358e-20 | +3.604e-21 |
| 120 | -1.154e-17 | -1.145e-18 | | 210 | -5.191e-21 | +1.746e-21 |
| 130 | -5.274e-18 | -4.237e-19 | | 220 | -1.843e-21 | +7.603e-22 |
| 140 | -2.361e-18 | -1.201e-19 | | 230 | -5.741e-22 | +2.834e-22 |
| 150 | -1.041e-18 | -1.373e-20 | | 240 | -1.315e-22 | +7.625e-23 |

The spread is not a bound (it is the difference of two fits to the same rows). With the four rows the spread falls by 1.8 (D 70) to 76 (D 150) times and its sign flips above D 150 (K 56 above K 48),
and below D 100 it is still 2.6e-18 to 6.8e-17, 50 to 1400 times the err_sum of a direct solve (5e-20). The A7 spread at D 150 is -1.041e-18, the "1.0e-18" of #1206 comment 7444736750.
The largest |K 56 - K 48| on the fine grid D 67.8 to 216 (step 2.5, `scripts/step4.py`) is 1.399e-16 at D 75.0 for A7 and 8.393e-17 at D 67.8 with the four rows.

### C3: step 3, leave-one-out over the four new rows (miss = formula - Delta; in err_sum units; z = r/(sigma sqrt(1+v)), v = w^T N^-1 w)

`step2/step3_table.md` (`scripts/step3_table.py`, from `step2/step2.json`). A7-only is the fit with none of the four rows; LOO-3 has the other three.

| D | err_sum | A7 spread K56-K48 at D | A7-only K 48 miss | A7-only K 56 miss | K 48 miss / (K 48 - K 56) | LOO-3 K 48 miss [z] | LOO-3 K 56 miss [z] |
|---|---|---|---|---|---|---|---|
| 206.0 | 6.444e-20 | -7.68e-21 | +8.41e-21 (+0.13) | +7.3e-22 (+0.01) | 1.10 | -3.52e-21 (-0.05) [-0.05] | -1.16e-21 (-0.02) [-0.02] |
| 196.0 | 5.313e-20 | -1.968e-20 | +2.166e-20 (+0.41) | +1.98e-21 (+0.04) | 1.10 | -7.40e-21 (-0.14) [-0.14] | -2.73e-21 (-0.05) [-0.05] |
| 187.5 | 4.662e-20 | -4.243e-20 | +4.705e-20 (+1.01) | +4.61e-21 (+0.10) | 1.11 | -1.305e-20 (-0.28) [-0.28] | -5.47e-21 (-0.12) [-0.11] |
| 150.0 | 3.351e-20 | -1.041e-18 | +1.249e-18 (+37.27) | +2.080e-19 (+6.21) | 1.20 | +1.137e-18 (+33.91) [+3.76] | +1.405e-19 (+4.19) [+0.18] |

C3a PASS: the A7-only K 48 miss is 4.705e-20 at D 187.5 (issue: 4.7e-20, 0.10% apart) and 1.2490e-18 at D 150 (issue: 1.25e-18, 0.08% apart); the A7-only K 48 value at D 150 is
1.711867026613914796452512, equal to the one quoted in #1206 comment 7444736750 and in `I1220-win2/results.md`.

What the table shows (all of it for these four rows only):
- At each of the four D the direct solve lies on the K 56 side of K 48 and beyond it by 10 to 20% of the spread: K 48's miss is 1.10 to 1.20 times (K 48 - K 56). K 56's miss is 0.01 to 0.2 of the spread. So the K 56 - K 48 spread was an honest scale of K 48's error here (it is not a bound, and on four rows it says nothing about K 56's own error), and it under-stated K 48's miss at D 150 by 20%.
- The LOO-3 miss of K 48 is 0.05, 0.14, 0.28 err_sum at the three D within 10 of another direct row (the nearest other rows are 216.13, 206, 196: distances 10, 10, 8.5), and 33.9 err_sum (1.14e-18) at D 150, 37.5 below the nearest other row (187.5). It grows by a factor of 120 to 700 for a distance 4.4 times larger, roughly as distance to the power 3 to 4.4 (two points per side, so a rough indication). K 56's LOO-3 miss: 0.02, 0.05, 0.12, 4.19 err_sum.
- The K 48 LOO-3 miss at D 150 is above the 3.5 bar on z (3.76) even with the predictive variance inflated by 1 + v = 81; K 56's z is 0.18 with 1 + v = 526. K 56's formal predictive sigma at D 150 is 23 sigma_row = 7.7e-19, wide enough to hold its own miss of 1.4e-19.
- The K 56 value of the A7 fit at D 150 is 2.08e-19 above the solve (6.2 err_sum), not 2.49e-19 (7.4 err_sum) as in #1206 comment 7444736750 and `I1220-win2/results.md`: those subtract the rounded "1.0e-18" spread from the exact miss. A small discrepancy in the notes, not in the data.

### C4: step 4, the design estimate: what ran, and two changes to the written rule

Run 1 (`scripts/step4.py`, as written plus a sensitivity list of five unstored D 68 to 72): baselines A and B, variants P, Q, M, greedy on J, five picks (`step4/step4_{A,B}.out`, `.json`). 150 candidates: 143 stored `anm_pin3` states of T138-win2 (pilot/chain/chain_o: D 74 to 215, integers, plus 173.5, 190.5, 191.5, ..., 214.5), 2 of T81 (D 73.0, 72.8), 5 unstored.
Checks (`step4/step4_B.out`, line "checks"): C4a PASS (K 48 value and Delta_inf change under P at most 1.4e-42); C4b PASS (formal sigma never rises, asserted on five candidates); C4c PASS (Sherman-Morrison against the full inverse, relative difference 0.0 = equal doubles, five candidates);
C4m PASS (+1e-17 on the synthetic value moves the K 48 value at D_c by 1.0e-17, threshold 1e-19).
C4v PASS (the design estimate against the real rows): the largest K 56 - K 48 on the fine grid with the real row(s) against with synthetic rows at the A7 K 48 value (err_sum as sigma):

| rows added to A7 | max spread, real rows | max spread, synthetic at the A7 K 48 value | real / synthetic |
|---|---|---|---|
| D 150 | 8.53e-17 (D 67.8) | 7.17e-17 (D 72.5) | 1.19 |
| D 206, 196, 187.5 | 1.284e-16 (D 75.0) | 1.034e-16 (D 75.0) | 1.24 |
| all four | 8.39e-17 (D 67.8) | 6.78e-17 (D 72.5) | 1.24 |

A7 alone: 1.399e-16 at D 75. The design estimate under-states the real maximum by about 20% on these three cases (within the factor 3 of the rule). The check is only about the same four rows and only about the maximum of the spread, not about where a new row's value would fall.

Two changes made after run 1, with the reason:
1. The greedy on J stalls. J is a maximum over the fine grid, and with two peaks of equal height (D 67.8 and D 90) no single added row lowers it (rounds 3 to 5 gain under 2% in baseline B, `step4/step4_B.out`), so the order of later picks there is noise. I added the L6 norm of the spread on the fine grid, (mean |S/1e-18|^6)^(1/6) * 1e-18, as the score, a joint search (greedy, then exchange sweeps that re-optimize each pick given the others, `scripts/step4b.py`), and report J and RMS of the result. This is not in the rule written before the run.
2. The first pick of run 1 is always an unstored D (72.0, 71.0): the lowest stored state is T81's D 72.8 / 73.0, then the chain's D 74. The recommendation uses stored candidates only (`CANDS=stored`: chain plus T81; `CANDS=chain`: chain only), as the rule says; the unstored list is a sensitivity only.
