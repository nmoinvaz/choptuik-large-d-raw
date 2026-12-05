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

