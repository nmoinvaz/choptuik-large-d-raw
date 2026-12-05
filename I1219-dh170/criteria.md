# I1219-dh170 criteria

Written 2026-12-05 17:57 UTC, before any evaluation of the band rows. Code at origin/main c7a55e5f (worktree
`~/Source/choptuik-1219`); ladder records from the raw tree at 3240ef01e (`I1098-mac-a/ladder_records`, 22 records). Only things read so far:
the code of `hp/i1087/predict.py`, `ladder_band.py`, `export_delta_all.py`, the heads of `data/ladder_fit_band.csv` and `delta_all.csv`.
Known before the criteria (not a result of this task): #1206 saw the rows at D 2828.4271247461903 and 5656.854249492381 differ from every
smooth formula by 1.3e-19 and 1.0e-19 (E 8.4e-26 and 6.8e-26), and the direct row at D 2828 fit within 1 sigma.

## Definitions

- `D_s`: the D string of a row of `data/ladder_fit_band.csv`. `D_f = float(D_s)`: the double a reader of the table gets. `D_dec`: the exact
  decimal value of `D_s`. `ulp` is the spacing of doubles at `D_f`.
- `Delta_band`: the file's `Delta` (40 digits). `Delta_L(D)`: the ladder fit's value at `D`, by the code of `predict.py` on the real records
  (rule unchanged, the central candidate), in mpmath/arb at the precision `ladder_fit.py` sets (60 digits).
- `ladder_fit.py` sets `mp.mp.dps = 60` at import, and `predict.py` builds its targets as `mp.mpf(string)` after that import. So, from the code
  alone, the predicted D is `D_dec`, not `D_f`. That is a hypothesis about what ran (H1), not yet a measurement.
- Hypotheses for the D of the stored value: H1 `D_dec`; H2 the exact irrational (`2000*sqrt(2)`, `4000*sqrt(2)`) at 60 digits; H3 another D.

## Scope

All rows of `data/ladder_fit_band.csv` (every use: row, check, open), not the three rows alone: a D parse that moves the value moves every row,
at a size set by the slope there. The three rows are D 400, 2828.4271247461903 and 5656.854249492381. Reported per row: the shift in units of the
row's `E` and of `ulp`.

## Step 1: trace

T1 (reproduction). `Delta_L(D_dec)` reproduces `Delta_band`: `|Delta_L(D_dec) - Delta_band| <= 1e-30` on every row (the stored digits past 1e-38 are
rounding noise of the writer; the slope times one ulp of D is about 3e-19 or more everywhere in the band, so 1e-30 separates one ulp from none by 11 orders).
- H1 is confirmed if T1 holds on all rows. If it fails on a row, test H2 and `D_f` the same way. If no hypothesis reproduces a row to 1e-30, the
  cause is not traced: report the three rows' misfits to each candidate, and stop before any fix.
- Control C1: `Delta_L(D_dec + ulp)` and `Delta_L(D_dec - ulp)` must each fail T1 on every row. If one passes anywhere, the evaluator does not resolve
  a one-ulp shift, and no later number is read.
- The `predict.py` path is rerun on the band's D, with the ladder records read from the raw tree; the 22 records' `D` as the fit uses them
  (`L`) are listed with their `D_str`.

## Step 2: corrected rows

`Delta_c = Delta_L(D_f)`. The change `Delta_c - Delta_band` is reported per row.
- T2 (the three rows): the corrected D 2828.4271247461903 and D 5656.854249492381 each lie within `3 E` of the smooth formula, by the
  three files of #1206 (`hp/data/formula_cut_refit_ns-18.2_{K32,K40_drop650,K48}.json` on `wip/i1206` 8a74707d, evaluated at their
  `n_s_exact`), taking the largest of the three `|r|/E`. The bar 3 is the table's own err in the sense of the issue. It does not include the
  formula's own uncertainty. A row between 3 E and 10 E is reported as a miss, with the number. `E` is the band file's (an estimator error
  `F max(h, s)`, F calibrated on planted truths, not a rigorous enclosure); the formulas' `sigma` of the direct rows is the other `±` in play.
- T2 fails if the corrected value is no closer to the formula than the stored one, and the cause is then said to lie elsewhere, with numbers.
- Control C2: the stored (uncorrected) rows fail T2 (they sit at 1.3e-19 and 1.0e-19, 1.5e6 and 1.5e6 times E). If T2 passes for them, the bar is
  not tight enough to see the effect.
- D 400 (the same group): its corrected value against the same three formulas with the same rule, and its shift in E, reported. It carries no
  pass bar of its own beyond `|Delta_c - Delta_band| <= E` (a shift under E needs no fix).
- Independent check, not a pass rule: the held-bias direct solves at the two D (`delta_replaced.csv`, err 5.1e-10, solved at the double of the D string
  by the solver's own parse) agree with `Delta_band` and with `Delta_c` to within their err. They cannot tell the two apart; this is said in the report.

## Step 3: the ladder points

T3. Every `D_str` of the 22 records is an integer (so a double represents it exactly, and the fit's `L` equals `D`) and `float(D_str)` equals the
`D` the fit used. If T3 fails for a record, `Delta_L` is recomputed with that record's exact D and the move of the fit's value at `x = 0`
(`Delta_inf`) and at the three rows is reported.
- Control C3: moving one record's D by one ulp must change the fit's value at one of the three rows by more than 1e-30 (the evaluator uses `L`).

## Step 4: the check

A check in the band's builder (`i1087/ladder_band.py`) and in `export_delta_all.py --verify`: for every `row` of the band file, the value of
`Delta` equals `Delta_L(float(D))` to 1e-30, with the ladder records read from RAWDIR (`--verify` already takes it). The predictor is fixed to build its
targets from `float(string)`, so that a run writes a value at the double.
- T4: the check passes on the corrected file.
- Control C4 (acceptance): the check fails on the current file, on every row where T1/step 2 found a shift above 1e-30, and the failure lists
  the D of each. A mutation of the corrected file (one row's Delta moved by one ulp of D times the slope, `--mutate=ladder_D`) must fail it.
- Cost: the check runs inside the 20 minute limit on 6 threads; if all 176 rows do not, the rule is a fixed sample (the three rows, the lowest and
  highest D of each use, and every tenth row), said so in the verify output, and the full set is run once here.

## What this changes in the data

- The corrected `Delta` replaces the stored one in `data/ladder_fit_band.csv` and the table rows of kind `ladder_fit` (`delta_all.csv`) by the
  exporter, not by hand. `E`, `F`, `h`, `s` are kept: `predict.py`'s planted calibration is not rerun (about hours), and what a shift of one ulp of D
  does to `h` and `s` (the real path's, recomputed here) is reported; F's change is not measured.
- Numbers in the README or the papers quoted from these rows are listed in the report, not edited (agents do not edit the README or papers).
- The branch is from main (c7a55e5f), named `wip/i1219`, pushed with `git push -f origin HEAD:refs/heads/wip/i1219`. Not merged here.

## Amendments

(none yet; each carries a `date -u` reading)

### Amendment 1: the check rows as the discriminating test (2026-12-05 18:00 UTC, after T1, C1, the shift table and T2)

Known when this was written: T1 holds on all 175 rows at `D_dec` (largest difference 4e-40), C1 fails on every row at +-1 ulp, H2 (exact
irrational) is rejected (3e6 E), and `Delta_L(D_f)` differs from the stored value by more than 1e-30 on 158 of 175 rows, by up to 59 E on the
D 245-260 rows. T2 as written: D 2828.4271247461903: 6.575 E (K32), 0.0059 E (K40_drop650), 6.536 E (K48); D 5656.854249492381: 0.968, 0.058, 6.851 E.
By the rule (largest of the three, bar 3) T2 FAILS at both rows; the three formulas also differ from each other by up to 6.6 E there, which the bar did not
count. C2 holds: the stored rows sit at 1.5e6 E from every formula. D 400 is unmoved (400.0 is a double; shift 2e-40).

Added test (post hoc, the choice of rows is by what the shift table showed): the 12 `check` rows of the band file are D where a direct solve exists, run at the
double of its D string. For each: `Delta_direct` (the table's direct row), `err_d` its err, and the two predictions `Delta_L(D_dec)` (stored) and
`Delta_L(D_f)`. Read: `q_dec = |Delta_L(D_dec) - Delta_direct| / sqrt(err_d^2 + E^2)`, `q_f` the same at `D_f`. The value at `D_f` is the right
one if, on rows where the shift exceeds 3 sqrt(err_d^2 + E^2), `q_f < q_dec` on every such row. A row where the shift is under that bar cannot tell
the two apart and is listed as such. Control: the same with the direct Delta moved by +10 sqrt(err_d^2 + E^2) must put both q above 5 on every row.

### Amendment 2: the check's convention (decimal, not double) and what it replaces (2026-12-05 18:07 UTC, after the check rows, T3/C3, the tilted rows and the branch)

Amendment 1's test came out against the issue's lead. At the 12 check rows the direct solves agree with the prediction at `D_dec` (q_dec <= 0.0042 on all 12)
and disagree with the prediction at `D_f` on every row whose shift exceeds 3 s (q_f 3.8 to 53.5 on the 6; q_f < q_dec on none). The direct solves, like the band, are
made at the decimal of the D string. So the stored rows are consistent with the table's direct rows, and the 1.3e-19 and 1.0e-19 gaps come from comparing
a value at `D_dec` with a formula at `D_f` (#1206's `load_rows` reads D with `float()`).

T4 and C4 as written ("every predicted row's Delta evaluated at the double in its D column"; "the current rows must fail it") would move 158 of 175 rows away from the direct
solves at their D strings (above 1 E on 145 of the 175, up to 59 E apart from the two irrational rows). They are replaced by: the check re-evaluates at the decimal; it passes on the current file; its controls are
`--mutate=ladder_D` (the same rows at the double, must exit 1) and a band with one Delta moved by 1e-18 (must exit 1). The issue's wording is not implemented; t5 decides
whether the table's convention should change.

Defect in Amendment 1's control, reported: with the direct value moved by +10 s the q_dec is 10.0 on all 12 rows, but q_f is 2.09 on D 245.6366 (the +7.9 s shift cancels
most of the move), so "both q above 5 on every row" holds for q_dec (12/12) and for q_f on 11/12 only. The reading rests on q_dec <= 0.0042 against q_f up to 53.5 and
on q_dec = 10 under the control, not on q_f under the control.
