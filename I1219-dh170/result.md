# I1219-dh170: result (#1219)

Verdict: the three rows are not evaluated at the wrong D. Each ladder_fit row's Delta is the fit's value at the exact decimal of its D string, the point the
direct solves of the table are made at. The 1.3e-19 and 1.0e-19 gaps compare that value with a formula at the double `float(D)`. Nothing in the table's
numbers changes. What the branch adds is a check of that convention. The pass rules are in `criteria.md` (Amendments 1 and 2 record what changed after the data).

Machine dh170, band file and code at c7a55e5f (main), ladder records `I1098-mac-a/ladder_records` of the pinned raw tree, python-flint with ladder_fit.py's 60 digits.
E is an estimator error (F max(h, s), F calibrated on planted truths), not an enclosure. The direct err is the table's `ladder err_sum`.

## Step 1: the D the prediction used (T1, C1, H2)

| evaluation point | rows (of 175) that differ from the band by more than 1e-30 |
|---|---|
| exact decimal of the string (60 digits) | 0 (largest difference 4.9e-40) |
| the double `float(D)` | 158 |
| decimal + 1 ulp (control C1) | 175 |
| decimal - 1 ulp (control C1) | 175 |
| exact 2000 sqrt 2 and 4000 sqrt 2 (H2), the two rows | 2 of 2, by 2.6e-19 (3.1e6 E and 3.8e6 E) |

H1 (the decimal of the string) holds on every row; H2 is rejected. The two rows' strings are 17 digits, 0.215 ulp above and 0.345 ulp below their doubles
(`(D_dec - D_f)/ulp` +0.215 and -0.345), and the shifts are +1.267e-19 and -1.016e-19, the issue's 1.3e-19 and 1.0e-19. D 400 is a double: shift 2e-40.

Wider than the issue says: the shift from the decimal to the double is above 1 E on 138 of the 162 `row` rows (median 6.4 E, above 3 E on 108) and on 7 of the 12 `check` rows.
All 143 of them lie at D 245.6 to 265.08, where the rows' D strings have 15 or more digits (ulp 5.7e-14) and E is about 1e-19; the largest is 59 E at D 259.71 (`trace/shift_table.out`, `shift_by_row.csv`).
The two irrational rows stand out in E (1.5e6) only because their E is 1e-25.

## Step 2: against the formulas and against the direct solves

The corrected rows (at `D_f`) against the three #1206 formulas at n_s_exact, |gap|/E (T2, bar 3; C2 the stored rows):

| D | K32 | K40_drop650 | K48 | stored rows (C2) |
|---|---|---|---|---|
| 2828.4271247461903 | 6.575 | 0.0059 | 6.536 | 1.5e6 (K32, K40_drop650, K48 alike) |
| 5656.854249492381 | 0.968 | 0.058 | 6.851 | 1.48e6 (all three) |
| 400.0 (a double, unchanged) | 0.343 | 1383 | 4.152 | same |

By the pre-registered rule T2 fails, and only because of D 400 (K40_drop650 1383 E, K48 4.15 E; no shift there). On the two rows alone K40_drop650 passes (0.006 and 0.058 E),
K32 and K48 do not (6.6 and 6.9 E at most), and the formulas differ from one another by up to 6.8 E there. K40_drop650 is the one that misses D 400 (as #1206 found for D 245-650). C2 fires. With the formula and the band at the same decimal D, the gaps are the same
numbers (`trace/same_point_gap.out`): the 1.3e-19 is only the mismatch.

Which point is right (Amendment 1): at the 12 `check` D, the direct solves of the table against the prediction, s = sqrt(err_d^2 + E^2):

| | at the decimal | at the double |
|---|---|---|
| q = |prediction - direct| / s, largest of 12 | 0.0042 | 53.5 |
| rows with |shift| > 3 s | 6 | 6: q_f 3.8 to 53.5, q_dec at most 0.0042 on each |

The direct solves are at the decimal, to 0.004 s. (`trace/check_rows.out`. Its control, direct moved by +10 s: q_dec is 10.0 on 12 of 12, q_f is 2.09 on D 245.6366,
where the shift cancels the move; recorded in Amendment 2.)

## Step 3: the ladder points (T3, C3)

The 22 records' D strings are 250.0 ... 20000.0, integers, equal to the D the fit used: no ladder point was solved at an irrational D, nothing moves. Control C3: the
record at D 250 moved by one ulp moves D 400's value by +6.9e-23 (7.6 E); the record at D 1549 or D 20000 moved by one ulp makes the rule quote nothing.

## Step 4: the check (branch wip/i1219, 04f27ffc on main c7a55e5f)

`hp/i1087/band_check.py` re-evaluates band rows at the decimal (`--at=double` for the control). `export_delta_all.py --verify` runs it on the 12 check D and the three held-bias rows
(15 rows), `--mutate=ladder_D` runs it at the double, `update_delta.py` lists the control. On a fresh `hp/pinned_raw.sh` tree of the raw repository's origin/main d3e2ffe6f (base a4f16c636, folder `raw-pinned-1219`, not pushed):

| run | result |
|---|---|
| `--verify`, unchanged c7a55e5f | 2538 of 2541 rows equal; 3 DIFFERS (D 216.13125 and 228.13125 "has a ladder record and the row is chain_fit, not direct"; delta_replaced.csv 169 rows against 171) |
| `--verify`, branch | the same 2538 of 2541 and the same 3; band_check 15 rows, 0 differ |
| `--verify --mutate=ladder_D` | exit 1, 10 more DIFFERS (8 check rows and the 2 irrational rows; the 5 other rows are doubles) |
| `band_check.py` on a band with D 2828.43's Delta + 1e-18 | exit 1 (1.2e7 E) |
| `err_classes.py check` and `controls` | 0 problems, exit 0 (an earlier edit moved cited lines; reverted to keep them) |

Not run: the whole `update_delta.py` (it rewrites tables), `check_numbers.py --selftest` (no README, paper or table number changed).

## Effects on other work (reported, not edited)

- #1206: `formula_cut_refit.load_rows` reads D with `float()` (lines 63 and 65), so eight direct rows (D 245.6 to 265.08, shift up to 0.46 ulp) are read at the
  double. This does not explain the D 245-650 inconsistency for #1218: at the decimal the K40_drop650 residuals of those eight rows are still 44 to 2230 sigma (`trace/direct_rows_K40_drop650.out`), and the integer-D rows (D 250, 300, 360, 432, 519, 622, shift 0) miss by 2e2 to 4.7e6 sigma (K48: up to 5.7e5 sigma at D 250).
  The ten tilted rows move by at most 1.2e-5 sigma (`trace/tilted_dec_vs_f.out`).
- Readers of `delta_all.csv` that parse D with `float()` see up to 59 E of apparent disagreement on the ladder_fit and check rows of D 245.6 to 265.08 (a shift of up to 0.5 ulp), and 1.5e6 E on the two irrational rows. The convention should be
  stated in the table's documentation; the branch states it in predict.py's, ladder_band.py's and the verify's comments.
- For t5 to decide: keep the convention (Delta at the decimal of the D string) and make readers parse D exactly, or move the table to the double and re-solve the direct rows.
