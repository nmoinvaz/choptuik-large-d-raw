# #1206 rerun with D read exactly (Amendment 6)

Written 5 Dec 2026 on dh170. Code: branch `wip/i1206-exactd` 7b830844 (on wip/i1206 8a74707d). The rule, rows, sigma, floors, K and n_s lists, plants, H sets,
Delta_inf(ladder) and E are as registered (criteria.md Amendments 1-4). Amendment 5 is not run. Only the reader changed: every row's D is the exact
decimal of its table string (criteria.md Amendment 6).

## Verdict

The registered rule passes. The selected K is 40 at all six n_s: it passes at K 40 and at the next scan K, 48. The first run selected no K at any n_s.

| n_s | K | max z over H_t (at D) | max z over H_d (at D) | dDelta_inf / E | W |
|---|---|---|---|---|---|
| -18.2 | 40 | 0.696 (3.031) | 2.33 (432) | +0.115 | 0.665 |
| -18.2 | 48 | 0.133 (3.035) | 0.595 (432) | -0.245 | 0.245 |
| -18 | 40 | 0.631 | 2.30 | +0.105 | 0.656 |
| -18.5 | 40 | 0.795 | 2.35 | +0.128 | 0.671 |
| -19 | 40 | 0.978 | 2.31 | +0.144 | 0.661 |
| -19.3 | 40 | 1.11 | 2.25 | +0.147 | 0.642 |
| -20 | 40 | 1.49 (3.031) | 1.93 (432) | +0.127 | 0.552 |

K 36 fails rule (a) only, at every n_s: z over H_t 6.6 to 13 at D 3.031 (7.21 at n_s -18.2). Rules (b), (c) and (d) hold at K 36, 40 and 48 at every n_s. The first run's
smallest W at n_s -18.2 was 36, at K 32. The scan still cannot select n_s: W at K 40 is 0.55 to 0.67. The full table is `table_exactD.out`.

What the numbers are: z = r / (sigma sqrt(1 + v)), r the held-out residual and v the fit's predictive variance (Amendment 3), so z is N(0,1) under the stated sigma
if the model is right. dDelta_inf / E is the Delta_inf of the fit that holds H_t and H_d out, minus the ladder's, in units of E = 7.817e-25, the ladder's quoted
error. The final fit (all rows but the seven exclusions) has formal sigma(Delta_inf) 2.5e-25 (0.32 E) at K 40: a fit statistic, not an enclosure.

## Direct rows below D 650: their column of z (n_s -18.2)

Letters: R registered held-out z (H_d), L leave-one-out z (a fit row left out in turn), P the final fit's prediction of an excluded row. K 32 and 36 are in
`rows_below650.out`. The float-D columns are the first run: its leave-one-out ran at K 40 and 48, and its K 40 final fit was the drop650 one, so its excluded rows
have no K 40 entry.

| D | role | float D, K 40 | float D, K 48 | exact D, K 40 | exact D, K 48 |
|---|---|---|---|---|---|
| 245.6366 | fit | 85.5 L | 92 L | 0.14 L | -0.0116 L |
| 250 | excluded | - | 50.9 P | 4 P | -0.104 P |
| 253.0682 | excluded | - | 66.9 P | 1.3 P | -0.0871 P |
| 255.055 | excluded | - | -49.7 P | 0.126 P | -0.0131 P |
| 256.5686 | excluded | - | 2.76e+03 P | 2.93 P | -0.118 P |
| 258.068 | excluded | - | -16.1 P | 0.159 P | -0.0176 P |
| 259 | excluded | - | 18.6 P | 0.441 P | -0.0468 P |
| 259.8994 | excluded | - | 51 P | 0.19 P | -0.0216 P |
| 259.903 | fit | -478 L | -476 L | 0.19 L | -0.0222 L |
| 263 | H_d | 79 R | 83.1 R | 0.0796 R | 0.0201 R |
| 265.08 | fit | 251 L | 255 L | 0.0844 L | -0.0106 L |
| 267 | fit | 0.131 L | 1.22 L | 0.0274 L | -0.00354 L |
| 300 | H_d | 231 R | 197 R | -0.755 R | 0.425 R |
| 330 | fit | -0.00286 L | -0.0219 L | -0.000558 L | 0.000111 L |
| 360 | fit | -62.1 L | -139 L | -4.38 L | 0.562 L |
| 432 | H_d | -191 R | -84.2 R | 2.33 R | -0.595 R |
| 519 | fit | -26.7 L | -71.9 L | -3.58 L | 0.632 L |
| 622 | fit | 15.3 L | 52.7 L | 2.54 L | -0.58 L |

Largest |z| over these rows, float D to exact D: K 32 1.04e4 to 57.4, K 36 221 to 15.4, K 40 478 to 4.38, K 48 2.76e3 to 0.632.

At K 40 four leave-one-out z exceed 3.5 (`diag_real_loo.out`, 39 rows left out in turn): D 300 (3.98), 360 (-4.38), 432 (4.15) and 519 (-3.58). They are a diagnostic, not
part of the rule, whose own H_d maximum is 2.33. At K 48 the largest of the 39 is 0.632.

## Variants (Amendment 4; reported, not rules)

Selected K at each of the six n_s, first run to exact D:

| variant | selected K |
|---|---|
| primary | none to 40, all six |
| tilted sigma x 1/3 | none to 40, all six |
| tilted sigma x 3 | none to 40, all six |
| direct-row floor 1e-23 | none to none, all six |
| direct-row floor 1e-21 | none to none, all six |
| the seven excluded rows in | none to none at -18.2, -18, -18.5; none to 40 at -19, -19.3, -20 |

- Floor 1e-23: K 40 fails (c) at every n_s (dDelta_inf 2.3 to 8.2 E; 3.06 E at -18.2). K 48 passes (a)-(d) at -18.2, -18 and -18.5 and has no next K to confirm it; it fails (c) at
  -19, -19.3 and -20 (1.5 to 2.4 E). The formal sigma(Delta_inf) is 1.48e-23 (19 E) at K 40, n_s -18.2.
- Floor 1e-21: (c) fails at K 40 and 48 at every n_s (K 40 -95.7 E, K 48 -249 E at -18.2).
- Excluded rows in: K 40 fails (b) at -18.2, -18, -18.5 (z 4.49, 4.74, 4.09 at D 300) and passes at -19, -19.3, -20 (z 3.36, 2.92, 1.94 at D 300). K 48 passes (a)-(d) at every n_s.

## Checks and controls

| check | result |
|---|---|
| `reader_check.py` | PASS on 1282 rows: reader error 0 ulp in all three groups; 1437 dd and lowD strings, 0 not the repr of their double (`reader_check.out`) |
| its control, `D_READER=float` | FAIL, exit 1 (`reader_check_float.out`): largest shift 0.500 ulp (dd), 0.461 (direct), 0.440 (tilted) |
| mutation: `D_READER=float` on `scan_real.py`, primary | scan JSON equal to the first run's `real/scan_primary.json` (every field, after dropping the reader label); the log differs only in the setup and run times and the output path |
| mutation: `D_READER=float` on `plants.py` | `plants_float.out` equals the first run's `plants/plants.out` except one line (the output path) |
| plants with exact D | selected K 28 and 5 of 5 seeds pass, in all four closed forms; mutants and the misspecified cut fire as before; 8 K 40 and K 48 lines of the noise-free plants differ from the first run, each at rounding level (W at most 5.1e-18) with the same a-d flags |
| step 1 (`step1/`) | `tilted_points.csv` and `tilted_table.csv` byte-equal to the first run's; check (4) fails as before (max 38.4 sigma, the stored n_s -9 formula on the tilted rows), its control fires (38.2); `step1.out` differs only in the raw commit hash |
| `eval_check.py` (mpmath, independent of the flint fit), K 32, 40, 48 | exit 0. K 40: direct D >= 650 max 1.1 sigma at D 50000, tilted 0.633 at D 3.031, within the producer's 1.51. Controls fire: decimal n_s gives 5.08e6 sigma at D 747; float D moves the tilted rows by 1.17e-5 sigma and the direct D >= 650 rows by 0 |
| `final_report.py` mutation, K 40 | c_1 + 10 sigma_j fires a, b, c; c_20 + 10 sigma_j fires a, b, c; c_40 + 10 sigma_j fires b, c |

The `eval_check` evaluation shares with the flint fit the coefficient file, the tables and the reader convention, and nothing of the arithmetic.

## The reader is the whole change

The mutation above reproduces the first run exactly, so the verdict flips because of the reader alone. With the exact reader the final fit (K 40, all rows but the seven exclusions) has:

- Delta_inf minus the ladder's: +0.404 E at K 40, -0.074 E at K 48, +4.52 E at K 32.
- Gap check over the other tables' rows, max |formula - Delta| / err (K 40; first run at K 48 in brackets):

| table | rows | K 40 | first run |
|---|---|---|---|
| ladder_fit | 162, D 246.3 to 5657 | 0.472 at D 5656.854 (K 48 0.202) | 1.51e6 at D 2828.427 |
| chain_fit | 189 | 0.294 at D 78 | 3.25 at D 74 |
| pinned | 835 | 43.7 at D 73.121 | 44.1 at D 73.121 |
| qd | 56 | 3.4e7 at D 68.150 | 1.62e8 at D 70.115 |

  The pinned and qd rows still miss, with the stored n_s -9 formula missing them too (pinned 44.2, qd 9.7e7). The reader does not touch them: they are another
  region of D and not fit rows.
- The ladder_fit rows of #1219: formula minus Delta at the decimal is -1.324e-27 at D 2828.43 and +3.212e-26 at D 5656.85 (err 8.4e-26 and 6.8e-26). At the double they
  are +1.267e-19 and -1.016e-19, which is a shift of D of -0.215 and +0.345 ulp (`final/ladder_row_shift_K40.out`).
- The seven excluded direct rows are predicted by the K 48 final fit within |z| 0.118. The first run's K 48 misses were up to 2.76e3.
- How far the formula's value moves between the two readings (`row_shift.out`, K 40 coefficients, all 1282 fit-table rows): dd rows at most 0.0817 sigma (D 8.059; 170 of
  1236 above 0.01 sigma), direct rows up to 1.08e4 sigma (at the excluded D 256.5686; 8 of 36 above 0.01 sigma), tilted rows 1.17e-5 sigma.

The coefficient files are `hp/data/formula_cut_refit_ns-18.2_K{32,40,48}_exactD.json` on the branch, with copies in `coef/`. The first run's files are unchanged.

## Discrepancies

1. My expectation E1 in Amendment 6 (written before the rerun: the rule still fails at every n_s) was wrong. I read #1219's finding that the integer-D rows miss the drop650 formula
   by 2e2 to 4.7e6 sigma as evidence that those rows are inconsistent with the rest. With D exact they are not: at K 48 every leave-one-out z is below 0.64, at K 40 the largest is
   4.38. I did not test why the drop650 formula missed them.
2. Rule (b) passes at K 40 (2.33), but four K 40 leave-one-out z are 3.6 to 4.4. K 48 passes the rule at every n_s and has none above 0.64. The rule selects the smaller K; which K
   to use is t5's choice.
3. Whether the dd and tilted solves were made at the double or at the decimal is not recorded here (unverified). The formula's shift between the two readings is at most 0.082 sigma
   on dd rows and 1.2e-5 sigma on tilted rows, so it cannot decide the rule. The direct rows' solves are at the decimal (#1219).
4. Step 1's check (4) still exits 1, as in the first run: the stored n_s -9 formula misses the tilted rows. The pinned and qd gap checks still fail (above).
5. The scan's dDelta_inf (held-out fit, K 40: +0.115 E) and the final fit's (all rows: +0.404 E) are different fits; both are inside E.

## Numbers elsewhere that this changes

No README, note or paper quotes #1206 (grep of `README.md` and `notes/`): none. In this folder, `result.md`, `real/`, `final/`, `coef/`, `diag/` and the verdict of comment 7442581204
(rule FAILS; drop650 K 40 passes post hoc) are the float-D reader's. They are kept for comparison.

## Files (all under `exactD/`)

| file | content |
|---|---|
| `reader_check.out`, `reader_check_float.out` | the reader and its control |
| `real/scan_*.json`, `real_primary.out`, `table_exactD.out` | the primary scan, five variants, summary |
| `real_primary_float.out`, `real_float/`, `plants_float.out`, `plants_float/` | the float-reader mutations |
| `plants.out`, `plants/` | the plants with exact D |
| `diag_real_loo.out`, `diag_real_loo_K32_36.out`, `diag_heldout_S1.out` | leave-one-out at K 32, 36, 40, 48; the held-out plant diagnostic |
| `coef/`, `final/` | coefficient logs, final reports, gap by D, ladder rows, `eval_check_K*.out` |
| `rows_below650.out`, `row_shift.out`, `step1/` | the z column, the readers' shift, step 1 |
| `orig_scripts/` | the scripts before this edit |
