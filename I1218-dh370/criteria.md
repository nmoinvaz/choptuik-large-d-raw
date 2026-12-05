# I1218-dh370: criteria for why seven direct rows at D 250-259.9 misfit the 1/D series

Machine dh370 (dh370-fedora, i7-8700). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1218 (order from t5,
2026-12-05, after #1205). Written before any fit of this task. Code: `hp/delta_rows.py` on branch `wip/i1218-rows` (from
`wip/i1205-delta-end` fd9d2c5c, which holds `hp/delta_end.py`). Data pinned at main 0ba3e99b, `hp/data/delta_all.csv` blob
`90aeee3b71a52b64724783c2dee923ff2906d3ea`. Run records read from the raw repository at origin/main 420114bab
(`git archive`, folders I1098-mac-a/ladder_records/D250, I1177-win2/{pilot253,pilot_records,check256_records,rerun},
I1087-mm5). Set A of #1205 (the 37 `direct` rows) is the data. Python-flint 384 bits, as #1205.

## 0. What was looked at before this file (no fit)

* The 11 `direct_s.jsonl` records of D 250, 253.07, 255.06, 256.57, 258.07, 259, 259.899, 259.903, 263, 265.08, 267.
* `hp/data/ladder_fit_band.csv`: its ten `check` rows (D 253.07 to 267) differ from the ladder fit's central
  (1/(D-1), 12 terms, built from the 20 rows of I1098-mac-a) by -1.2e-22 to -2.0e-22.
* The `meta` of each row's state file: its `D_str` is the decimal the solver ran at. For D 253.07, 255.06, 256.57, 258.07,
  259.899, 259.903 and 265.08 it differs from the float64 of the same string by 4e-16 to 2.5e-14 (zero for 250, 259, 263, 267).
  `delta_end.py` reads the column as a float64.
* #1205's `diag/worst_rows.txt`: z against the D_min 300 fit's extrapolation, without the prediction variance.

## 1. Hypotheses, each with the observation that rejects it

* **H_D (abscissa).** The offsets are `Delta'(D) * (D_float - D_dec)`: the solves ran at the decimal D, and the fit was
  given float64(D). At slope 1.5e-4 a float64 rounding of 2.5e-14 is 3.8e-18. Rejected if, with D read as the decimal
  string, any of the rows 253.07 to 259.899 still has |z| > 4 against the fit that excludes it (section 3).
* **H_s (error understated).** The quoted err of a row is too small, by a factor f = |offset| / err.
  Rejected for a row whose decimal-D |z| <= 4.
* **H_M (M 32 row).** D 250 is a lone M 32 row at the bottom with err 2.1e-25 and no `err_xcheck_M`. Rejected if its
  decimal-D |z| <= 4.
* **H_model (series).** No row is wrong and a degree-K polynomial in 1/(D-2) cannot carry the rows. Rejected if some
  subset of the rows that leaves out at most the rows of H_s or H_M passes (section 3, 1b).

## 2. Definitions

* Fit: weighted least squares of a Chebyshev series in eps = 1/(D-2) of degree K on rows with weight 1/err, at 384 bits,
  Chebyshev interval from the rows' D range. The fitted function is the same as #1205's; chi^2 is formed as the sum of the
  squares of the residuals (the cancellation form of #1205 loses digits at K >= 20).
* Accepted at K: chi^2 <= the 0.99 quantile of chi^2 with n-K-1 degrees and max |residual| / err <= 4 (as #1205).
* A row set **passes** when it is accepted at 5 or more of the 9 degrees K = 11..19 (the band in which #1205's 30-row set
  was accepted).
* z_loo(i, K) = r_i / (err_i * sqrt(1 - h_i)), r_i the weighted residual of the fit with row i, h_i its leverage: the
  deviation of row i from the fit that leaves it out, in units of that deviation's sd when the rest are right. A row with
  1 - h_i < 1e-20 is fixed by itself and gets score 0. The score of a row is the median of |z_loo| over K = 11..19.
* The base fit: the 27 rows D >= 267, K = 11..19. If it does not pass, stop and amend this file.
* The prediction z of a row i at the base fit: z = (y_i - P(D_i)) / sqrt(err_i^2 + t_i^T N^-1 t_i), P the base polynomial,
  t_i its Chebyshev vector at D_i, N the normal matrix. Reported for the ten rows below 267 and both D readings; the
  statistic is the median over the K of the base fit, and f_i = |y_i - P(D_i)| / err_i.
* D readings: **F** = float64 of the CSV string (what #1205 used); **S** = the CSV string as an exact decimal (the
  `D_str` of the state; checked in section 3, step 0).

## 3. Steps and pass rules

0. **Identity** (`delta_rows.py ident`). For the 11 rows 250..267: CSV D string = `D_str` of the state meta = D_str of
   the record; CSV Delta = the record's Delta to 40 digits; CSV err = err_sum to 2 significant digits. Pass: no mismatch.
   Control `--mutate digit`: the last digit of one D string of the CSV copy is changed, and the check names that row.
1. **Rows that carry the chi^2** (`delta_rows.py fits`), each in reading F and in reading S:
   * 1a Deletion rounds on the 37 rows: score every row, stop when the set passes, otherwise remove the row with the
     largest score; at most 12 rounds. Report order, scores, and the chi^2/dof per K at the end.
   * 1b All 128 subsets of the seven rows (D 250, 253.07, 255.06, 256.57, 258.07, 259, 259.899) left out of the 37.
     Report which pass and the minimal removed sets.
   * 1c Base-fit prediction z and f for the ten rows below 267, readings F and S.
2. **Run records** (`delta_rows.py records`): for the 11 rows and the comparators (D 263, 265.08, 267, 259.903): M,
   kfreeze, k*, changes beyond k*, err_resid, err_tail, err_xcheck_M, err_sum, F_final, ks, taylor steps, the note's
   origin (machine, seeds, resampled stages), state blob, and the build and commit of the run (the note, `job.log`).
   Descriptive. A field **separates** the flagged rows when it is constant in each group and differs between the groups.
3. **Near-D pair** (`delta_rows.py pair`): D 259.89943950473935 and 259.903. z_pair = ((y2 - y1) - (P(D2) - P(D1))) /
   sqrt(err1^2 + err2^2 + (t2-t1)^T N^-1 (t2-t1)) at the base fit, readings F and S. Pass for the pair: |z_pair| <= 4 in S.
   Control: D 259.903 replaced by 259.9031 must fail.

Verdict for each of the ten rows below 267 (the base fit, reading S, K = 11..19, the median |z|):

* **consistent**: |z_F| <= 4 (nothing to explain).
* **abscissa**: |z_F| > 4 and |z_S| <= 4. The row's Delta is right; the offset is Delta'(D) * (D_float - D_dec), and its
  predicted value is quoted next to the observed offset. Rejected as an account of the row when the predicted and the
  observed offset differ by more than 4 sd of the observed.
* **understated by f**: |z_S| > 4. f = |y - P(D)| / err, the shift is y - P(D) with its prediction sd. Whether Delta is
  shifted or the err is short is told by the records of step 2 and by the pair of step 3, and said in words.
* **unresolved**: the prediction sd exceeds 4 err of the row, so that no z can exceed 4.

## 4. Planted check (before the real rows are read)

Truth: the base polynomial P (K = 14) evaluated at the decimal D of all 37 rows; y = P(D) + err * N(0,1), seeds 1..20.

* P1 shift and understate: row D 263 gets +30 err, row D 622 gets noise of 100 err (quoted err kept). Reading S, step 1a
  removes exactly {263, 622} in at least 18 of the 20 seeds.
* P2 null: no defect. Step 1a removes nothing in at least 18 of the 20 seeds.
* P3 abscissa: y generated at decimal D, read with float D (reading F). The rows with |P'(D) (D_dec - D_float)| / err >= 8
  are named by step 1a in at least 18 of the 20 seeds, and the rows with that ratio < 2 are named in at most 2; read at
  decimal D (reading S), nothing is removed in at least 18 of the 20 seeds.
* M1 below the noise: the shifts of P1 scaled to +0.3 err and noise 1 err. At most 2 of the 20 seeds remove either row.
* M2 digit: in P2's data, one last decimal digit of D 300's string is raised; reading S names D 300 in at least 18 of 20.

A failed planted check stops the work until the cause is known; no threshold is changed to pass it.

## 5. Deliverables

Per-row verdicts (consistent / abscissa / understated by f / unresolved) with the observed offset, its prediction sd, f and
the abscissa prediction; the answer to H_D, H_s, H_M, H_model; one message to t5. A change of a row goes to a CSV on a
branch for t5 (`hp/update_delta.py`), not into main. A change of how the rows are read is code on `wip/i1218-rows`.
Out of scope: set B's failure at D_min <= 150.

## 6. Amendment A1 (2026-12-05, after the base fit and a 2-seed trial of the plants, before any fit of the real rows' y)

The 2-seed trial of section 4 (seeds 1-2) removed {263} in P1, not {263, 622}, and its M2 matched D 300 by the float
300.0 while the mutated string is 300.0000000000001. Causes:

* **P1's noisy row.** The leverage 1 - h of D 622 in the 37-row fit is 0.37 (K 11), 0.017 (K 14), 5.6e-6 (K 19): its
  leave-one-out sd is 1.6 to 420 err, so a noise of 100 err cannot be named by any leave-one-out rule. The choice of
  622 was mine and carried no leverage check. Rows whose smallest 1 - h over K 11..19 is below 1e-3 cannot be tested by
  step 1a at an offset below 130 err: D 250 (4.9e-11), 300 (1.5e-12), 360 (1.7e-11), 432 (7.3e-10), 519 (3.0e-8), 622 (5.6e-6),
  747 (5.2e-5). For D 250 only step 1c can give a verdict. The rows' y were not used for this table.
* **M2's match** was a code error (a float equality against the mutated string); the check matches |D - 300| < 1e-9.

Changes, no threshold touched:

* The noisy row of P1 and M1 is **D 4628**: the row with err < 1e-20 outside the window D 250-267 and outside the seven,
  with the largest smallest 1 - h over K 11..19 (0.905; the next, D 3214, 0.835). P1 reads: removes exactly {263, 4628}
  in at least 18 of 20 seeds.
* **P4 (step 1c's path, the one that gives the verdicts).** In P2's data, reading S, the base fit (D >= 267, K 11..19)
  predicts each of the ten rows below 267, median over the accepted K. Null: for every row, |median z| <= 4 in at least
  18 of 20 seeds. Shift: y of one row at a time raised by 30 err (the base fit does not contain these rows): the rows
  whose median sd of the shift is below 7.5 err ("resolvable at 30 err") get median z > 4 in at least 18 of 20 seeds;
  D 263 and D 265.08 must be resolvable, else the check cannot test the path. The other rows are printed with their
  smallest shift that reaches 4 sd (4 sd / err), and their verdict can only be consistent or unresolved.

## 7. Amendment A2 (2026-12-05, after the 20-seed planted run under A1 failed, before any fit of the real rows' y)

The run under A1 (`plants/plants_1-20_A1_FAIL.log`) passed P1 (19 of 20), P2 (19), P3 (20, 0, 19), M1 (0), M2 (20) and the P4
null for all ten rows, and **failed P4's shift rules**: D 263 is not resolvable at 30 err (the base fit's prediction sd
there is 8.8 err) and D 265.08 (5.3 err) is named in 15 of 20 seeds. Cause: the verdict statistic of section 3 was the
base-fit prediction z, and I wrote that before knowing its sd. Extrapolated from D >= 267 the sd of the prediction at the
seven rows is 40 to 8.4e6 err (D 250: 8.4e6, 253.07: 691, 255.06: 51, 256.57: 1470, 258.07: 44, 259: 108, 259.899: 40,
259.903: 40; 4 sd is 160 err and more), so step 1c cannot name an offset of the size H_D predicts (23 to 1e4 err; for
four of the seven below 4 sd) and its verdict would read "unresolved" for most rows whatever the data. The rows are
resolved only in the 37-row fit, where D 250 and the err 1e-25 rows at D >= 300 pin the polynomial from both sides, and
that is the statistic of step 1a, which has its own planted checks (P1, P3, M1, M2: all pass). The P4 failure is not
cured by a larger shift or a looser z: no threshold is changed.

Changes:

* **Verdict statistic** (replaces the base-fit z of section 3, in the same words otherwise). For each of the ten rows
  below 267: z = median over K 11..19 of |z_loo| in the fit of the 37 rows, reading F and reading S (1a's z_loo);
  f = median of |z_loo| / sqrt(1 - h) = the leave-one-out deviation in err; the signed observed offset y - P_(-i)(D) with its sd
  err / sqrt(1 - h). **unresolved** when the median 1 - h is below 1.1e-3 (the 4 sd of the offset is then 120 err or more):
  of the ten that is D 250 only. Verdicts by z_F and z_S as in section 3 (consistent, abscissa, understated by f).
* **The abscissa account** is tested with the clean fit (the 30 rows without the seven, K 11..19): the predicted offset of
  a row in reading F is P_clean(D_dec) - P_clean(D_float); it holds when it differs from the observed offset in reading F
  by at most 4 sd of the observed offset.
* **D 250 and H_M**: its leave-one-out z is blind (1 - h about 1e-10). H_M is rejected if a passing subset of 1b, reading S,
  contains D 250, and accepted for D 250 as understated when every passing subset leaves it out.
* **P4 stays as a null calibration of step 1c** (|median z| <= 4 for the ten rows in at least 18 of 20 seeds; passed) and
  its resolution table is part of the report. Its shift rules are dropped: step 1c no longer gives verdicts.
* **P5, a planted check of the new verdict table (step 1d)**, written before it is run. Truth as section 4 (the base
  polynomial K = 14 at the decimal D, y = P + err N(0,1)), seeds 1..20; per row below 267 whose median 1 - h in reading S
  is at least 1.1e-3:
  * P5-null (P2's data): verdict "consistent" in at least 18 of 20 seeds.
  * P5-abscissa (P3's data: y at the decimal, the table reads F and S): rows with |P(D_dec) - P(D_float)| / err >= 8
    get "abscissa" with the account holding (observed offset in F within 4 sd of the clean fit's predicted offset) in at
    least 18 of 20 seeds; rows with that ratio < 2 get "consistent" in at least 18 of 20.
  * P5-shift (P1's data, D 263 +30 err, D 4628 noise x100): D 263 gets "understated" with its observed offset (reading S)
    within 4 sd of +30 err in at least 18 of 20 seeds.
* Step 1b also reports how many passing subsets keep D 250.

## 8. Amendment A3 (2026-12-05, after the 20-seed run under A2 failed in P5, before any fit of the real rows' y)

The run under A2 (`plants/plants_1-20_A2_FAIL.log`) passed P1-P4, M1, M2 and P5-null (20 of 20 for every row) and P5-shift
(D 263: understated, offset within 4 sd of +30 err, sd 1 err), and **failed P5-abscissa**: 0 of 20 for every row, also for
rows with ratio 0. The per-seed table (`plants_1-20_A2_FAIL.json`) shows reading S behaving (observed offset N(0, sd)) and
every row labeled "abscissa" in reading F. Cause: in reading F the biased rows (ratio >= 8) contaminate the 37-row fit,
so the one-shot leave-one-out z_F of a clean row (D 259.0, 263) also exceeds 4, and the offset against that fit
differs from the clean fit's predicted one. The sequential deletion of 1a does not have this (P3: it names exactly the
rows with ratio >= 8 and none with ratio < 2, 20 of 20). The `account` test of A2 compared with a polynomial of the
contaminated fit and is dropped. No threshold is changed.

Changes:

* **Verdict** per row below 267, reading S for the size and the deletion of 1a for reading F:
  **unresolved** if the median 1 - h in S is below 1.1e-3; else **understated by f** if z_S > 4 (f and the signed offset
  with its sd from the S reading); else **abscissa** if the deletion rounds of 1a in reading F name the row; else
  **consistent**. The clean fit's predicted abscissa offset P_clean(D_dec) - P_clean(D_float) is reported beside the
  row, in err and in sd of the S reading's offset (its separation); it is not a test.
* **P5-abscissa** reads: rows with ratio >= 8 get "abscissa" and rows with ratio < 2 get "consistent", each in at least
  18 of 20 seeds; P5-null and P5-shift as in A2.
