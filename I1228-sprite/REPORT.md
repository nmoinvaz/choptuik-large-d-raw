# #1228: which direct solves in D 67.8–216 cut the formula's gap error (desk task)

Written by the sprite agent (Sonnet 5.5) for t5, 2026-12-05 20:44 to about 22:20 UTC. Desk work only: no solve, no hp build; nothing committed, pushed or posted; `~/w1228` is unchanged (`git status` clean).

Environment: `~/venv/bin/python` 3.14.4, python-flint 0.9.0, numpy 2.5.4. Code: main 583f1b1b (`hp/formula_cut_fit.py`, `hp/formula_cut_refit.py`, `hp/data/ladder_fit_real22.json`, `hp/data/delta_all.csv`,
`delta_dd*.csv` are byte-equal to the A7 data commit b540c8c9e: `git diff --stat b540c8c9e HEAD -- <those>` is empty). Raw data: `~/raw1228` (blobless sparse clone of choptuik-large-d-raw at 5d059897: I1206-mac, I1177-win2, T138-win2, I1220-win2; T81 read by `git ls-tree` only).
My scripts and outputs: `~/out1228` (`scripts/`, `step1/`, `step2/`, `step4/`). Appendix C maps every number to its file and command.

## What each error bar and spread is

| quantity | what it is |
|---|---|
| `err_sum` (sigma of a direct row) | a first-order bound (`err_resid`) plus estimators (`err_tail`), the disagreement of independent computations (`err_xcheck_M`, empirical) and measured discretization changes; `err_xcheck_horizon` and `err_xcheck_machine` are missing for the four new rows. Not a confidence interval |
| K 56 − K 48 (and K 64 − K 56) | a spread over fit choices: the difference of two fits to the same rows. Not a bound, and blind to a bias the two share |
| miss, LOO miss (step 3) | formula minus a direct solve, with the solve's `err_sum` as its own error; an out-of-sample difference of two numbers |
| z (step 3) | miss divided by the formal predictive sigma sqrt(sigma² (1 + v)) under the rows' sigmas |
| formal sigma (step 4) | sqrt(T^T N^-1 T) under the rows' sigmas: the fit's own statistical error if the rows' sigmas were right and the model were exact. Knows nothing about truncation |
| J (step 4) | max over the fine grid D = 67.8, 70, 72.5, ..., 215, 216 of the spread of two fits after adding synthetic rows. A design estimate, not a measurement |
| 256 against 1024 bits (E0) | a resolution change of the arithmetic, not of the physics |

## Verdicts

1. **Step 1: PASS, bit for bit.** `final_a7.py` on the sprite gives Delta_inf 1.643893745125357513722869, max |r|/sigma 0.8314446672585682, chi2/dof 0.022537138388627347, 1285 rows and all 49 coefficients equal to `I1206-mac/final`. Both controls fire (float D reader: max |r|/sigma 10784; the K 56 file).
2. **Step 2: the four rows fit.** With the four rows Delta_inf moves by +4.06e-25 at K 48 (0.43 E from the ladder value, inside E = 7.8e-25) and by −1.85e-26 at K 56. No row passes 3.5 sigma. K 56 takes the rows for free (chi2 +0.04); K 48 pays +15.2 and pushes old high-D rows by up to 1.3 sigma.
   K 56 − K 48 on D = 70 ... 240 falls in size from 1.2e-16 (D 70) and 1.3e-16 (D 80) to 6.8e-17 and 1.5e-17 (the sign flips), and is at most 4.2e-18 in size from D = 90 up (table in the results). At D 70 to 90 it is still 2.6e-18 to 6.8e-17, 50 to 1400 times an `err_sum`.
3. **Step 3: K 48 misses more than K 56 at every one of the four D.** A7-only K 48 misses (err_sum): 0.13 (D 206), 0.41 (196), 1.01 (187.5), 37.3 (150); K 56: 0.01, 0.04, 0.10, 6.2. The issue's 4.7e-20 and 1.25e-18 reproduce to 0.1%.
   Leave-one-out, the other three rows in: K 48 0.05, 0.14, 0.28 and **33.9** (z 3.76, above the 3.5 bar); K 56 0.02, 0.05, 0.12, 4.19. At each D the solve lies on the K 56 side of K 48, beyond K 56: K 48's miss is 1.10 to 1.20 times (K 48 − K 56). K 64 is worse than K 56 (A7-only 206 err_sum at D 150).
4. **Step 4: the largest gap spread sits at the left end (D 67.8 to 90), and a single new row helps there or not at all.** A7: max |K 56 − K 48| 1.40e-16 (D 75); with the four rows 8.4e-17 (D 67.8); 9.2e-17 with D 179.5 and D 180 added as synthetic rows.
   One added row lowers J only for D ≤ 92 (and by about 1% at D 151 to 154); the best is the lowest stored state (D 72.8: ×2.8, D 74: ×2.3, D 80: ×1.4, D 90: ×1.05). Every other candidate raises it: D 93 to 150 by 0.7% to 39% (a row there pins K 56 locally and it bends harder at the edge), D ≥ 155 by 0.03% to 7%. D 179.5 and 180 do not lower it (adding them as synthetic rows takes J from 8.4e-17 to 9.2e-17). Sets act as units: the best 4-sets bring J from 9.2e-17 to 1.2e-18 (chain states only) or 4.7e-19 (with T81's states), the worse of two fit pairs and three synthetic values, each member's removal costs a factor 3 to 130.
5. **Recommendation (design estimate, not a measurement):** D 74.0, 78.0, 92.0, 120.0, then 125.0 (or D 72.8 if T81's state can start a solve). Details and alternatives below.
6. **Defects and amendments found on the way** (details in Appendix B and the discrepancy list): E0(b) as written fails on coefficients (the values are fine); the greedy search on J stalls, so I added an exhaustive search; `arb_mat.solve` at 512 bits returns a wrong K 48 fit with no exception (256 and 1024 are fine; audited); the K 56 − K 48 spread is not an order-to-order convergence estimate below D 140 (with the four rows K 64 − K 56 is 1.5 to 44 times larger at D 70 to 140).

## Recommendation: the next solves, in order

All five use stored `anm_pin3` states of `T138-win2/chain` (the layout of the chain starts of #1220 at D 206, 180, 150, 100). J is the largest |K 56 − K 48| (pair 1) or |K 64 − K 56| (pair 2) on the fine grid after adding synthetic rows of sigma 5e-20; the worse of the two pairs and of three synthetic values (the K 48 value, the K 56 value, their mean) is quoted as "robust J". Baseline: the A7 rows, the four new rows and synthetic D 179.5 and D 180 (robust J 9.2e-17 for pair 1, 6.3e-17 for pair 2).

| order | D | stored state | robust J after it, pair 1 / pair 2 | role |
|---|---|---|---|---|
| 1 | **74.0** | `T138-win2/chain/anm_pin3_D74.0000.npz` | 4.0e-17 / 3.6e-17 | the lowest chain-layout state; in 89% of the near-optimal chain 4-sets and 100% of the 5-sets |
| 2 | **78.0** (77 to 79) | `.../anm_pin3_D78.0000.npz` | 1.3e-17 / 1.5e-17 | a second row at the left end (value and slope there) |
| 3 | **92.0** (88 to 93) | `.../anm_pin3_D92.0000.npz` | 3.7e-18 / 1.8e-18 | the lower middle of the hole |
| 4 | **120.0** (115 to 125) | `.../anm_pin3_D120.0000.npz` | 1.2e-18 / 6.2e-19 | the upper middle of the hole |
| 5 | **125.0** (120 to 130) | `.../anm_pin3_D125.0000.npz` | 6.6e-19 / 6.7e-19 | the last gain: pair 1 only |

The rows work together (the optimum is a family: 1389 of the 5-sets of the 26-state pool are within 3 times of the best). Removing any one of the four first rows from the 4-set costs a factor 3 to 26 (leave-one-out robust J 3.1e-17, 2.0e-17, 9.8e-18, 3.7e-18 without 74, 78, 92, 120: `step4/step4e_final_B` output in Appendix C), so
schedule all four before judging the result. After all four the largest K 56 − K 48 is 1.2e-18 (24 err_sum; at D 67.8), against 9.2e-17 now: a design estimate that is 77 times smaller. After all five 6.6e-19.

If T81's D 72.8 or 73.0 state can start a full solve (the files are pin 7 and pin 5 layouts, not the chain's pin 3; nothing here tests it), take it as the first row and move the rest: the best 4-set over every stored state is D 72.8, 77, 90, 130 (robust J 4.7e-19 over both pairs), the best 5-set 72.8, 76, 78, 92, 130 (3.8e-19), and adding D 72.8 to the chain set as a fifth row gives 2.3e-19 (pair 1; 7.5e-19 pair 2). Two rows near D 73 to 74 are what the left end wants.

If only D ≥ 100 is allowed (the tested range of chain starts): best 3-, 4-, 5-sets 101/110/135, 101/105/110/140, 101/110/115/135/140 reach 1.8e-17, 1.4e-17, 1.3e-17 (robust over both pairs): 10 to 30 times worse than the sets with D 74 and 78. Even spacing (80, 100, 120, 140) gives 4.4e-17, no better than the single row at D 74 (4.0e-17).

Before spending 54 minutes each, run the cheap test of `I1220-win2` (the jump and the ks gate from the stored state, about 2 minutes each at 4 threads) at D 74, 78 and 92. Chain starts were tested at D 206, 216.13, 228.13 (to the jump), D 180, 150, 100 (exploratory), D 206 and 150 (to a full solve); the stored state's held-harmonic mismatch grows as D falls (first-order dDelta at the held solution −1.2e-6 at D 100, against +8e-11 at D 180), and D 74 to 99 are untested.
D 179.5 and D 180 do not change this list: they lower no part of the largest spread in the design estimate.

What the estimate cannot say: it places the new rows on the existing curve (or on K 56's), and a real row will differ (D 150 missed K 48 by 37 err_sum). Both K 48 and K 56 will move toward the new solves, so the spread will fall roughly as estimated if the truth lies between the two fits and not outside them. At the four known D the truth was outside them, by 10 to 20% of the spread.


## Results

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


### Step 4: the design estimate

**What it is.** A synthetic row at a candidate D, sigma 5e-20 (the order of the four new `err_sum`, 3.4e-20 to 6.4e-20), is added to the K 48 and the K 56 fit; the K 56 − K 48 difference on the fine grid D = 67.8, 70, 72.5, ..., 215, 216 (61 points; `FINE` in `scripts/step4.py`) is then recomputed.
J is its maximum. The value of the synthetic row is the K 48 formula's own value (variant P, the issue's rule), the K 56 value (Q) or the mean (M); P leaves K 48 unchanged and pins K 56 to it, Q the reverse.
**This is a design estimate, not a measurement.** A real row will differ from the curve it is placed on (D 150 was 37 err_sum off K 48), and J sees only the difference of two fits.

**Candidates** (`step4/candidates.txt`): 146 distinct D with a stored `anm_pin3` state in `T138-win2` (`pilot` D 74, 75, 76 repeat `chain`'s; `chain` 101 files D 74.0 to 173.5; `chain_o` 45 files D 174.0 to 215.0, with half steps 190.5 to 196.5, 197.5, 209.5 to 214.5 and D 173.5), plus two T81 states
(`T81/conv_pin7_D72.8000_D72.800000.npz`, `T81/conv_pin5_D73.0000_D73.000000.npz`: the chain pilot's input; pin 7 and pin 5 layouts). Minus D 150 (a real row), D 180 (under way) and D 206 (a real row; 187.5 and 196 are not stored states: the walk's degree-2 starts made them). 145 candidates in the stored pool, 143 chain-layout.
`pred_pin3_*` files are predictor states, not used. The states below D 100 are 26 of the chain's files: `I1220-win2/criteria.md` section 1 gives the range as "100.0 to 173.5" (see discrepancies).

**Baselines.** A: the A7 rows plus the four new rows. B: A plus synthetic rows at D 179.5 and D 180 (the two solves under way, at the K 48 value). B is the primary.

| | max abs (K 56 − K 48) on the fine grid | where |
|---|---|---|
| A7 alone | 1.399e-16 | D 75.0 |
| A: A7 + four real rows | 8.393e-17 | D 67.8 |
| B: A + synthetic D 179.5, 180 | 9.230e-17 | D 67.8 |

#### The engine and its checks (rules in Appendix A; the first four in `scripts/step4*.py`)

| check | result | verdict |
|---|---|---|
| C4a: a synthetic row at the K 48 value leaves the K 48 values and Delta_inf unchanged | at most 1.4e-42 | PASS |
| C4b: the formal sigma never rises after adding a row | held on 5 random candidates | PASS |
| C4c: Sherman-Morrison against the full inverse | equal doubles, 5 candidates | PASS |
| C4m: a +1e-17 shift of the synthetic value moves the K 48 value at D_c | by 1.0e-17 (threshold 1e-19) | PASS (fires) |
| C4v: the design estimate against the real rows (below) | ratio real/synthetic 1.19, 1.24, 1.24 (rule: within 3) | PASS; no mutation control |
| C4w: the exhaustive search's Woodbury update against a full solve, 9 random 3-sets (P, Q, M) | at most 3.8e-12 relative (rule 1e-6); with the residual's sign flipped the result changes by at least 18% (rule 1e-3) | PASS (fires) |
| audit: radius of the ball solution of 84 systems at 256 bits (K 48, K 56) | at most 1.7e-43 and 6.5e-40 (rule 1e-30) | PASS |

C4v, largest |K 56 − K 48| on the fine grid after adding the real rows against synthetic rows at the A7 K 48 value (err_sum as sigma): D 150 alone 8.53e-17 against 7.17e-17; D 206, 196, 187.5: 1.284e-16 against 1.034e-16; all four 8.39e-17 against 6.78e-17. The estimate under-states the real maximum by about 20% in these three cases.

#### One added row (baseline B, stored pool; `step4/single_add_all_B_stored.csv`)

J after adding one synthetic row at D (J before 9.230e-17, RMS before 1.918e-17); P, Q, M are the three synthetic values.

| D | state | J, P | J, Q | J, M | RMS, P |
|---|---|---|---|---|---|
| 72.8 | T81 | 3.32e-17 | 1.66e-17 | 2.49e-17 | 9.73e-18 |
| 73.0 | T81 | 3.43e-17 | 1.74e-17 | 2.58e-17 | 9.66e-18 |
| 74.0 | chain | 3.96e-17 | 2.14e-17 | 3.05e-17 | 9.46e-18 |
| 76.0 | chain | 4.91e-17 | 2.98e-17 | 3.94e-17 | 9.75e-18 |
| 78.0 | chain | 5.73e-17 | 3.81e-17 | 4.77e-17 | 1.07e-17 |
| 80.0 | chain | 6.42e-17 | 4.64e-17 | 5.53e-17 | 1.19e-17 |
| 85.0 | chain | 7.80e-17 | 6.62e-17 | 7.21e-17 | 1.51e-17 |
| 90.0 | chain | 8.81e-17 | 8.40e-17 | 8.60e-17 | 1.79e-17 |
| 100.0 | chain | 1.02e-16 | 1.14e-16 | 1.08e-16 | 2.23e-17 |
| 120.0 | chain | 1.19e-16 | 1.48e-16 | 1.34e-16 | 2.84e-17 |
| 140.0 | chain | 1.27e-16 | 1.17e-16 | 1.22e-16 | 3.15e-17 |
| 160.0 | chain | 9.74e-17 | 9.32e-17 | 9.53e-17 | 2.09e-17 |
| 190.0 | chain | 9.34e-17 | 9.25e-17 | 9.29e-17 | 1.95e-17 |
| 215.0 | chain | 9.23e-17 | 9.23e-17 | 9.23e-17 | 1.92e-17 |

The maximum is the spread at D 67.8, the edge of the dd data (the last dd row is D 67.767, sigma 2e-15; no row of the A7 table lies between D 67.77 and D 216.13, so the four new rows are the only ones in that interval). Only a row at D ≤ 92 acts on it. The RMS over the grid behaves the same way (1.9e-17 before, 9.5e-18 at best with one row, D 74).

#### Joint choice of several rows

The greedy choice on J stalls: with D 72.8 and D 133 in, J sits at 1.07e-18 for the next three picks (two peaks of equal height at D 67.8 and D 90; rounds 3 to 5 gain under 2%, `step4/step4_B_stored.out`). A greedy-and-exchange search on the L6 norm
finds different sets for P and Q and is stuck in local optima (`step4/step4b_B_stored_{P,Q}.out`, stopped when superseded). Rows act jointly (the update of K 56 is linear in the residuals at the added rows), so I searched all sets by the Woodbury formula:
the K 56 coefficients after adding rows S are c + N⁻¹W(I + WᵀN⁻¹W)⁻¹r, so J of every set of up to 4 rows is a few small solves (checked against full solves, C4w). Exhaustive over the 145 stored candidates (`scripts/step4d.py`, `step4/step4d_B_stored.out`), sets of 4 take 146 s (17.7 million sets); sets of 5 over a thinned pool of 29 states (118 755 sets).
A P-only exhaustive search of 5-sets over all 145 (5.0e8 sets) was started and stopped as too slow (`step4/step4c_B_stored.out` has the P results to n = 4).

Robust J = the largest J of P, Q, M. Baseline B, pair 1 (K 56 − K 48), `step4/step4d_B_*.out`:

| rows | all stored states (72.8, 73.0 included) | chain states only (D ≥ 74) | chain states D ≥ 100 only |
|---|---|---|---|
| 1 | 72.8: 3.3e-17 | 74: 4.0e-17 | 153: 9.2e-17 (no gain) |
| 2 | 79, 125: 3.3e-18 | 79, 125: 3.3e-18 | 100, 105: 1.9e-17 |
| 3 | 72.8, 76, 85: 1.6e-18 | 74, 77, 87: 2.9e-18 | 100, 107, 134: 9.8e-18 |
| 4 | 72.8, 77, 91, 119: 2.1e-19 | 74, 78, 91, 121: 1.2e-18 | 100, 106, 108, 137: 6.9e-18 |
| 5 (thinned pool) | 72.8, 78, 90, 116, 128: 1.5e-19 | 74, 78, 93, 120, 124: 6.5e-19 | 100, 104, 108, 112, 128: 7.2e-18 |

Under P alone the best sets are far better than robust J says (P-only exhaustive, `step4/step4c_B_stored.out`: 2 rows 96, 110: 2.8e-19; 3 rows 72.8, 79, 114: 1.5e-20; 4 rows 79, 93, 110, 142: 1.4e-20); but a 3-set that is best for P has robust J 7.6e-18 (Q binds), 5 times worse than the robust 3-set. The greedy P/J sequence (72.8, 133, 135, 181) has robust J 7.0e-18.
Reference sets at B, pair 1: evenly spaced 80, 100, 120, 140: 4.4e-17; middle only 100, 120, 140: 4.9e-17.
No set of up to 5 rows (thinned pool for 5) reaches 5e-20 (one err_sum) in robust J. With baseline A the same sets are best and robust J is 1.2 to 1.6 times larger (`step4/step4d_A_stored.out`, `step4e_A_stored.out`).

The optimum is a flat family, not a point: among the 4-sets within 5e-19 of robust J (739 of 17.7 million) D 72.8 is in 68%, 77 in 40%, 73.0 in 32%, 78 in 29%, 76 in 24%, 90 in 17%, 91 in 16%; in the pool of 26 states and both pairs below, the chain-only 4-sets within 3 times of the best (453) contain D 74 in 89%.

#### Is K 56 − K 48 the right spread? The pair K 64 − K 56

Not in the issue, run to test the design's measuring stick (`scripts/k64.py`, `step2/k64.out`; K 64 at 512 and 1024 bits agree to 2.9e-95; K 48 and K 56 at 256 bits). K 64 misses the four rows by more than K 56 does (A7-only: 206, 5.4, 2.2, 0.67 err_sum at D 150, 187.5, 196, 206; LOO-3: 52.7, −1.3, −0.46, −0.16),
so it is not a better formula; but it moves in the gap by more than K 56 did:

| D | K 56 − K 48, A7 | K 64 − K 56, A7 | K 56 − K 48, four rows | K 64 − K 56, four rows |
|---|---|---|---|---|
| 70 | −1.23e-16 | +3.13e-16 | +6.84e-17 | +1.05e-16 |
| 80 | −1.32e-16 | +5.52e-16 | +1.49e-17 | +1.63e-16 |
| 90 | −8.87e-17 | +4.60e-16 | −2.61e-18 | +1.15e-16 |
| 100 | −4.89e-17 | +2.85e-16 | −4.21e-18 | +5.87e-17 |
| 120 | −1.15e-17 | +7.42e-17 | −1.15e-18 | +8.97e-18 |
| 140 | −2.36e-18 | +1.54e-17 | −1.20e-19 | +6.11e-19 |
| 150 | −1.04e-18 | +6.71e-18 | −1.37e-20 | +1.17e-21 |
| 180 | −8.22e-20 | +4.94e-19 | +1.13e-20 | −5.70e-20 |
| 200 | −1.36e-20 | +7.64e-20 | +3.60e-21 | −1.46e-20 |
| 240 | −1.31e-22 | +6.31e-22 | +7.62e-23 | −2.17e-22 |

Above D 150, with the four rows, K 56 − K 48 is under 2e-20 and K 64 − K 56 under 1.1e-19 (2 err_sum). Below D 140 the series has not converged at the 1e-17 to 1e-16 level, and K 56 − K 48 under-states the change of order by 1.5 (D 70) to 44 (D 90) times. So the real error of the formula at D 70 to 140 is probably larger than the spread says, and the design below is for a
formula that has more than one order's worth of freedom there.

The same search with the pair K 64 − K 56 in place of K 56 − K 48 (`scripts/step4d64.py`, `step4/step4d64_B_stored.out`; baseline J0 6.3e-17 at D 80): 1 row D 145: 2.8e-17; 2 rows 76, 132: 5.1e-18; 3 rows 73, 75, 79: 5.1e-19; 4 rows 73, 75, 83, 98: 1.5e-19; 5 rows (thinned) 73, 75, 81, 99, 128: 1.5e-19.
The left end is again two rows at D 73 to 76. Over both pairs and the three values (pool of 26 stored states, 2 600 / 14 950 / 65 780 sets of 3 / 4 / 5; `scripts/step4j.py`, `step4j64.py`, `step4/both_pairs.txt`, `both_pairs_chain_only.txt`):

| rows | all stored states | chain states only | D ≥ 100 only |
|---|---|---|---|
| 3 | 72.8, 76, 86: 1.6e-18 | 74, 77, 86: 2.9e-18 | 101, 110, 135: 1.8e-17 |
| 4 | 72.8, 77, 90, 130: 4.7e-19 | **74, 78, 92, 120: 1.2e-18** | 101, 105, 110, 140: 1.4e-17 |
| 5 | 72.8, 76, 78, 92, 130: 3.8e-19 | **74, 78, 92, 120, 125: 6.7e-19** | 101, 110, 115, 135, 140: 1.3e-17 |

The sets best for one pair are poor for the other (pair 1's best 4-set has pair 2 value 8.9e-19; pair 2's best 4-set has pair 1 value 3.2e-18), the bold sets are the ones recommended. Nested, in the recommended order (`step4/step4e_final_B_*`, Appendix C):

| after adding | pair 1 robust J | pair 2 robust J |
|---|---|---|
| nothing (baseline B) | 9.23e-17 | 6.28e-17 |
| 74 | 3.96e-17 | 3.63e-17 |
| 74, 78 | 1.30e-17 | 1.50e-17 |
| 74, 78, 92 | 3.72e-18 | 1.75e-18 |
| 74, 78, 92, 120 | 1.19e-18 | 6.17e-19 |
| 74, 78, 92, 120, 125 | 6.62e-19 | 6.66e-19 |
| 72.8, 74, 78, 92, 120 (T81 as a fifth) | 2.31e-19 | 7.49e-19 |

#### Formal sigma after the sets (baseline B, under the rows' sigmas; `step4/step4g_B_stored.out`)

Max over the fine grid of the formal sigma of the K 48 / K 56 formula: baseline 5.8e-17 / 9.2e-17 (both at the left end). After D 72.8, 77, 91, 119: 4.9e-19 / 6.6e-19; D 74, 78, 91, 121: 7.1e-19 / 9.3e-19; D 74, 78, 93, 120, 124: 7.0e-19 / 9.3e-19; D 100, 106, 108, 137: 1.9e-17 / 2.6e-17; D 80, 100, 120, 140: 4.6e-18 / 1.1e-17.
At D 100, 150, 200 the K 48 formal sigma after D 74, 78, 91, 121 is 5.2e-20, 1.1e-20, 3.9e-22. It is the sigma the fit would have if its rows' sigmas were right and the model exact; the K 64 table above says the model is not exact below D 140.

### Step 5: the recommendation

The rule written before the run (the first three D of the P greedy order, kept if within the top 5 of Q, M and baseline A) could not be applied as written: the greedy order is unstable (Q and P pick different second rows, 129 and 133, and then stall). It is replaced by the criterion of the table above:
the sets with the smallest J, taking the worse of the pairs K 56 − K 48 and K 64 − K 56 and of the values P, Q, M, on baseline B, with A as a cross-check. The result is in the Recommendation section at the top. What is firm and what is not:

- Firm in the robust searches (both pairs; P, Q and M together; baselines A and B): two rows at the left end (D 72.8 to 79), and no single row at D ≥ 93 lowers the largest spread (D ≥ 100 only: 10 to 30 times worse). The exception is the P-only search (the synthetic value on K 48's own curve), whose best 2-set, D 96 and 110, has J 2.8e-19 with no row at the left end; it is the best only when K 48 is taken to be right: the same pair has robust J 1.3e-17 (Q binds; pair 2: 9.9e-18), against 3.3e-18 for the best robust pair (79, 125), and the P-only best 4-set (79, 93, 110, 142) has robust J 3.1e-17 against 1.2e-18 (`step4e_Pbest_B.stdout`, `step4e64_Pbest_B.stdout`).
- Firm in the pair 1 searches and the chain-only search: a row at D 88 to 93 and one at D 115 to 130 are needed; which D exactly inside these ranges does not matter (the 4-sets in the table are one of 453 within 3 times of the best).
- Soft: the fifth row. D 125 (pair 1 gains 1.8 times, pair 2 none) or D 72.8 (pair 1 gains 5 times, pair 2 loses 1.2 times).
- Not tested: whether any state below D 100 starts a full solve; T81's states; whether the A7 selection of K 48 survives. If the new rows behave as the four known ones, K 56 will again be closer to them than K 48.


## What could not be done, and why

- No solve, no hp build, no write to GitHub or to the raw-data repository (as ordered). Nothing here tests whether a chain start works at D 74 to 99 or from T81's states: no state was loaded, no jump run. The only chain starts that were run are D 206, 216.13125, 228.13125 (the jump and ks gate), D 180 and 150 and 100 (exploratory, `I1220-win2/results.md`), and D 206 and 150 through to a full solve.
- D 180.0 and D 179.5 are under way and have no record yet. In baseline B they are synthetic rows at the K 48 value with sigma 5e-20; their real values will move the picture.
- The `anm_pin3` states were counted by file name, not opened. `I1220-win2/criteria.md` section 1 gives the layout (M 32, nodes 0.3 to 0.7, kt 36, kc 146, kfreeze 3, held 5-13 on the 1/n fit) of D 206.0's state; I did not check that every other file has it. The two T81 states (D 72.8 pin 7, D 73.0 pin 5) are in a different layout (`T81/README.md`: "pin 5 and pin 7 states"); whether `form_s.py jump --states` takes them is not known from the files I read.
- The design compares K 48 and K 56, as the issue asks, and (added) K 56 and K 64; no other pair, no other n_s (fixed at -18.2) and no other basis.
- The checks are not independent of the code under test: C1 reproduces `formula_cut_refit` with itself (bit equality with its stored output), the engine shares its `basis` and `System`, the Woodbury update shares the engine's matrices; the controls (float D reader, sign flips, value shifts, K 56 file) show the comparisons can fail but not that the fit is right. No second implementation (for example in mpmath) of the normal equations was written.
- The K 56 - K 48 spread is a difference of two fits. It is blind to a bias that K 48 and K 56 share, and to the model form (n_s = -18.2 fixed, the Chebyshev basis in zeta). It is not a bound.
- err_sum is read as sigma as the issue says. Its record says `err_xcheck_horizon` and `err_xcheck_machine` are missing for the below-216 rows, so err_sum is not a full error budget for them.

## Discrepancies with the notes and the issues

1. `I1220-win2/criteria.md` section 1 lists the stored states of `T138-win2/chain` as "100.0 to 173.5 in steps of 1 (some half steps), 101 files". The folder has 101 `anm_pin3` files from D 74.0 to 173.5 (all integers 74 to 173, plus 173.5), 26 of them below D 100 (`step4/candidates.txt`). The count is right and the range text is wrong. D 100.0 is the lowest D that anyone has started from.
2. #1206 comment 7444736750 and `I1220-win2/results.md` give "direct - K 56 = -2.49e-19 = -7.4 err_sum" at D 150. Computed from the exact K 48 - K 56 spread (1.041e-18, not the rounded 1.0e-18) it is -2.080e-19 = -6.2 err_sum (`step2/step2.json`, A7-only K 56 miss at D 150).
3. The comment says the D 150 solve lies "beyond the written K 56 - K 48 spread" by a factor 1.25. With the exact spread the K 48 miss is 1.20 times the spread, and the K 56 value is 0.20 of the spread from the solve, on the other side of K 56 from K 48. At D 187.5, 196 and 206 the ratio is 1.10 to 1.11. So at D 150 the "outside" is only 20% (a 10% to 20% overshoot is the usual size at the four D), and what is larger there is the spread itself.
4. The coefficients in `I1206-mac/final/formula_cut_refit_*_a7.json` carry 50 digits and are exact reproductions (C1), but at 256 bits they are only good to about 1e-24 (K 48) and 6e-19 (K 56): the values are good, the coefficients are not (E0). Nothing in the issue's steps reads a coefficient.
5. The table `err` of the four new rows (when exported by `hp/export_delta_all.py`) is rounded to two digits (compare D 216.13125: 5.3e-20 in `delta_all.csv`); this report uses `err_sum` from the `direct_s.jsonl` files in full.
6. `hp/formula_cut_refit.py` `System.solve` takes the midpoint of `arb_mat.solve` without checking the radius, and `certified` flags only a `ZeroDivisionError`. At `--bits 512` the A7 K 48 system returns a wrong fit (max radius 1.15e9, value at D 100 off by 0.40, residual 3.5e24 sigma) with `certified` True, because the default algorithm is `lu` there and `precond` at 256 (`step2/diag_k48_bits.out`, `diag_solve512.out`). A7's runs used 256 and 1024 bits (right: the radius is 1.7e-43 at 256), so no stored result is affected; 384 and 640 bits also give the right K 48 value but 640 bits only to 2.7e-39. A radius check (or `algorithm="precond"`) would close it.
7. #1206 comment 7444272525 says the D 187.5 miss "lies within the fit-choice spread". The K 48 miss is 4.705e-20 and the spread 4.243e-20, so the solve is 11% outside the K 48 to K 56 interval (4.6e-21 beyond K 56). The same holds at D 196 and 206 (10%) and D 150 (20%): in all four the truth lies beyond K 56.

## Appendix A: pass rules, as written into this file before each check ran on real data (C1, E0, C2, C3, C4, R5 in this form; the changes are in Appendix B)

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


## Appendix B: changes to the written rules, and checks added after the first results (all made after seeing a result)

| # | what | why | where |
|---|---|---|---|
| 1 | E0(b): the coefficient part was dropped from the rank-1 against rebuild check; only values and Delta_inf are compared | at cond 1e51 to 1e55 a 256-bit solve fixes the coefficients only to 1e-24 (K 48) and 6e-19 (K 56) (rebuild at 256 against 1024 bits); the values are good to 1e-36. As written the rule FAILED on coefficients (4.4e-25 and 2.0e-19) | `step2/diag2b.out`, results E0 |
| 2 | Step 4: greedy on J replaced by an exhaustive search over sets with the Woodbury update, scored by the worse of three synthetic values (P, Q, M) and, later, of two fit pairs | the greedy stalls on a plateau of two equal peaks and the exchange search lands in local optima | `step4/step4b_*`, `step4c_*`, `step4d_*` |
| 3 | The sensitivity list of five unstored D (68 to 72) in run 1 | to see whether the optimum lies below the lowest stored state; the recommendation uses stored D only | `step4/step4_{A,B}.out` |
| 4 | Candidate set `chain100` (D ≥ 100) and the pair K 56 / K 64 | the tested range of chain starts is D ≥ 100; K 64 shows how far the spread is from an order-to-order change | `step4d64_*`, `step4j*`, `k64.out` |
| 5 | Rules written in the script's docstring before the run, not in this file first: C4w (Woodbury against the full solve at most 1e-6 relative, sign-flip control changes it by more than 1e-3; `step4c.py`), the radius audit (at most 1e-30; `audit_radius.py`), the K 64 precision rule (512 against 1024 bits at most 1e-30; `k64.py`) | added in the course of the work | the scripts |
| 6 | `fitlib.py` got a guard after the runs of steps 2 to 4: a ball solution of radius above 1e-30 is solved again with `algorithm="precond"` | `arb_mat.solve` at 512 bits returned a K 48 fit with radius 1.15e9 and no exception (`step2/diag_solve512.out`: the default picks `lu` at 512 bits and `precond` at 256). `fitlib_v1.py` is the version of steps 2 to 4 (256 bits, where the guard never fires: radius at most 1.7e-43 / 6.5e-40, `step2/audit_radius.out`) | `scripts/fitlib.py` |
| 7 | `step4.py` got the environment options `CANDS` and `OBJ` after run 1 (`step4_v1_all.py` is the first version) | the stored-only and chain-only runs | scripts |
| 8 | K 64 run repeated with K 48 and K 56 at 256 bits | the first run had them at 512 bits, where the K 48 solve is wrong (item 6); the K 64 numbers of the first run are the same as of the second (512 and 1024 bits) | `step2/k64.out` |

Process: at most 2 python processes at a time, all under `nice -n 10`, each run under 20 minutes (the longest: the 4-set exhaustive searches, 146 s each, and the K 64 run, a few minutes). Two runs were killed on purpose: the step 4b exchange searches (superseded) and step 4c's 5-set exhaustive search for P (5.0e8 sets).
Python was always run with `-I`; the raw clone was read only through files named in this report, no code from it was run except `final_a7.py` and `scan_lib.py` (read first; copies `cmp`-identical).

## Appendix C: every number, its file and its command

Shell prefix used below: `E='HP_DIR=$HOME/w1228/hp OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1'`, then `cd ~/out1228/work && env $E nice -n 10 ~/venv/bin/python -I ~/out1228/scripts/<script> <args>`; paths are under `~/out1228`; stdout copies of each run are `~/out1228/<name>.stdout`.
Timestamps of the runs: 2026-12-05 20:47 to 22:20 UTC (`date -u`).

| result in this report | file | command (script and arguments) |
|---|---|---|
| C1 reproduction; Delta_inf, max abs r/sigma, 49 c | `step1/K48.out`, `K48.json`, `compare_C1.txt` | `D_READER=exact final_a7.py --tilted ~/raw1228/I1206-mac/step1/tilted_points_a7.csv --data-commit b540c8c9e --ns -18.2 --K 48 --out ~/out1228/step1/K48.json`; `compare_c1.py step1/K48.out step1/K48.json ~/raw1228/I1206-mac/final/final_K48.out ~/raw1228/I1206-mac/final/formula_cut_refit_ns-18.2_K48_a7.json` |
| C1 controls | `step1/K48_float.out`, `compare_C1a_control.txt`, `compare_C1b_control.txt` | the same with `D_READER=float`; `compare_c1.py` against the K 56 files of `I1206-mac/final` |
| E0, step 2 tables, step 3 misses, `grid.csv` | `step2/step2.out`, `step2.json`, `grid.csv` | `step2.py ~/out1228/step2` (39 s plus 33 s loading) |
| step 3 table with ratios | `step2/step3_table.md` | `~/venv/bin/python -I scripts/step3_table.py step2/step2.json` |
| conditioning, rows moved by the new rows, coefficient noise | `step2/diag2.out`, `diag2b.out` | `diag2.py`, `diag2b.py` |
| rows between D 40 and 700 | `step2/rows_40_700.txt` | `rows_near_gap.py` |
| the solve at 512 bits, radius audit | `step2/diag_k48_bits.out`, `diag_solve512.out`, `audit_radius.out` | `diag_k48_bits.py`, `diag_solve512.py`, `audit_radius.py` |
| K 64 | `step2/k64.out` | `k64.py` |
| candidates | `step4/candidates.txt` | listing of `~/raw1228/T138-win2/{pilot,chain,chain_o}/anm_pin3_D*.npz` and `git -C ~/raw1228 ls-tree -r HEAD T81` |
| run 1 (greedy on J, P/Q/M, A and B, C4a/b/c/m, C4v) | `step4/step4_A.out`, `step4_B.out`, `step4_B_stored.out`, `step4_B_chain.out` (+ `.json`) | `[CANDS=stored\|chain] step4.py ~/out1228/step4 A\|B` |
| one added row (table) | `step4/single_add_all_B_stored.csv`, `single_add_all_A_stored.csv` | `CANDS=stored step4f.py ~/out1228/step4 B\|A` |
| greedy and exchange on L6 | `step4/step4b_B_stored_P.out`, `_Q.out` | `CANDS=stored VARIANTS=P\|Q step4b.py ~/out1228/step4 B` (killed) |
| exhaustive, P (and Q, M as far as it ran) | `step4/step4c_B_stored.out`, `step4c_A_stored.out` | `CANDS=stored step4c.py ~/out1228/step4 B\|A` (killed during the 5-sets of P) |
| robust sets, pair 1 (stored, chain, chain100; A) | `step4/step4d_B_stored.out`, `step4d_B_chain.out`, `step4d_B_chain100.out`, `step4d_A_stored.out` | `CANDS=stored\|chain\|chain100 step4d.py ~/out1228/step4 B` (A: `step4d.py ... A`) |
| robust sets, pair 2 (K 56 / K 64) | `step4/step4d64_B_stored.out` | `CANDS=stored step4d64.py ~/out1228/step4 B` |
| pool of 26 states, both pairs | `step4/step4j_B_stored.json`, `step4j64_B_stored.json`, `both_pairs.txt`, `both_pairs_chain_only.txt` | `SETS_FILE=~/out1228/work/sets_pool.json CANDS=stored step4j.py ~/out1228/step4 B` (and `step4j64.py`); the two `.txt` are the printed analyses of the two JSON files (inline python in the session; the numbers are reproducible from the JSON) |
| named sets, leave-one-out, order inside a set | `~/out1228/step4e_B.stdout`, `step4e_A.stdout` (first set list); `step4e_final_B.stdout`, `step4e64_final_B.stdout` (nested recommended order); `step4e_Pbest_B.stdout`, `step4e64_Pbest_B.stdout` (the P-only best sets); `step4/step4e64_B_stored.out` | `SETS='{...}' CANDS=stored step4e.py ~/out1228/step4 B\|A` (`step4e64.py` for pair 2); the `.out` in `step4/` was overwritten by the second run, the stdout copies keep both |
| best fifth row | `step4/step4h_B_stored.out` | `SETS='{...}' CANDS=stored step4h.py ~/out1228/step4 B` |
| formal sigma after the sets | `step4/step4g_B_stored.out` | `SETS='{...}' CANDS=stored step4g.py ~/out1228/step4 B` |
| issue and the two #1206 comments | `issue.json`, `c_7444272525.json`, `c_7444736750.json` | `curl -s https://api.github.com/repos/nmoinvaz/choptuik-large-d/issues/1228` (and the two `issues/comments/<id>`): 3 API calls |

Inputs: the four rows `~/raw1228/I1177-win2/below216_records/D{150.0,187.5,196.0,206.0}/record/direct_s.jsonl` (`Delta`, `err_sum`; exact decimal strings as D); the A7 table rows `git show b540c8c9e:hp/data/delta_all.csv`, `delta_dd.csv`, `delta_dd_lowD.csv` (loaded by `formula_cut_refit.load_rows`); `~/raw1228/I1206-mac/step1/tilted_points_a7.csv`.
Every D is read as its exact decimal string (`formula_cut_refit.dexact`, 1024-bit midpoint of the string), never `float(D)`; the synthetic and grid D are strings too (`"72.8"`, `"92.0"`).

Controls, how to rerun them: C1a is the C1 command with `D_READER=float` (output `step1/K48_float.*`); C1b is `compare_c1.py` with the K 56 files as reference; E0m is part of `step2.py` (its "checks" lines in `step2/step2.out`); C4a, C4m and C4w (with its sign-flip control) are part of `step4.py`, `step4c.py`, `step4d.py` and print in their "checks" line;
the radius guard of `fitlib.py` is exercised by `diag_solve512.py` (the 512-bit K 48 system). `scripts/fitlib_v1.py` and `scripts/step4_v1_all.py` are the versions the first runs used.
