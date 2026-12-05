## 0. Pass rules, written 2026-12-05 20:5x UTC, before T of any arrival was computed

Status when written. Read: the issue (no comments), AGENTS.md, #1221's REPORT.md, `compare_arrival.py`, `extract_tail.py`,
`xcheckM_check.py`, `extract_mutation_control.sh`, `predictions_1221.json`. Displayed before this file (so seen): the
`grade.txt` of D 187.5 and D 150 (B1 against the ladder fit C, not T), `record.jsonl` keys, and the `tail/release_ls.jsonl`
lines (with their Delta strings) of D 187.5 and D 150 and `rls13/release_ls.jsonl` of D 150. T, T_M, miss and the
D1 ratios of the arrivals had not been computed. No score has been run.

### 0.1 Quantities (as #1221 §0.1)

* T(D) = Delta_full − Delta_M32. Delta_full = `Delta` of the last line of `record.jsonl` (M 48, h23). Delta_M32 = `Delta` of
  the last line of `rls13/release_ls.jsonl` with `accepted` true, `harm` 13 and a `Delta` (M 32, h13). D and every Delta
  are exact decimals (`Fraction(Decimal(s))`).
* T_M = (Delta after the tail's last accepted h13 line) − Delta_M32. T_h = Delta_full − (Delta after that h13 line).
* T_pred, E, u (bar_u), the data-subset spread: the keys of `predictions_1221.json` (`T_pred`, `E`, `bar_u`,
  `spread_over_data_subsets`). E is the ladder fit's estimator (`hp/i1087/predict.py`), u the planted-calibrated bar.

### 0.2 Inputs (S0)

* sha256 of `I1221-sprite/predictions_1221.json` at the raw commit must equal
  `74a14e64fe47e2914a701255b5e8659244c311a465c2521ed4ef02784392ba83` (issue, #1221 REPORT.md §4, its `.sha256` file).
  A mismatch stops the scoring.
* `compare_arrival.py` and `extract_tail.py` are the raw repository's `I1221-sprite/` copies, unmodified (sha256 recorded;
  the copies in `~/out1221` must be byte-identical, which is only a cross-check).
* A record is scored only if it has `record.jsonl`, `rls13/release_ls.jsonl`, `rls13/direct_s.jsonl` and
  `tail/release_ls.jsonl` at one raw commit, and its `grade.txt` says `failed: none`. D 179.5 is scored only if both exist on
  origin when I finish; otherwise it is reported as not arrived.

### 0.3 Step 1: the extraction reproduces a training row (S1)

Run `extract_tail.py` unmodified on a view that holds D 196.0 of `I1177-win2/below216` (a #1221 training row).
PASS iff rc 0 and every column of its row except `folder` equals, as a string, the D_str 196.0 row of
`I1221-sprite/tail_rows.csv`. Control: `extract_mutation_control.sh` prints rc 0 for the unmutated copy and rc 1 for the copy
with +1e-34 on Delta_M32. Any further training rows I run (D 206.0, D 216.13125) are reported under the same rule.
Second implementation (`t_exact.py`, written here, reads only `record.jsonl` and `rls13/release_ls.jsonl`): its T, as an
exact decimal, equals `extract_tail.py`'s `T_exact` for every row, arrivals included. They share the stored files.
The arrivals' extraction must also have rc 0 (parts-versus-string and last-versus-record checks of the script, bar 1e-39).

### 0.4 Step 2: scoring (S2)

* `python3 -I compare_arrival.py --selftest RAW` (copy of the script and `real_1221.json` in `~/out1226/scripts`, the
  script's own dir): rc 0 and the line `selftest PASS`, so the true D 196 record passes and its ×1.05 copy fails.
* For each arrival: `compare_arrival.py predictions_1221.json RECORD_DIR KEY` with KEY 187.5, 179.5, 150.
  **PASS iff rc 0, that is miss = |T − T_pred| < 0.1 E.** This is the issue's rule and the only pass criterion.
* Reported with it (not criteria): miss/E, miss/(0.1 E), miss/u, miss/err_sum of the record, and whether T lies in the
  stored data-subset spread. #1221 §4 says a miss above u makes the "predictable to < 0.1 E at that D" verdict fail
  at that D (a non-smooth feature of T below D 196 is then the likeliest cause); if miss > u I say so and do not
  call the pass clean.
* Controls on each arrival, on a copy of the frozen file kept in my output folder (the frozen file is not touched):
  (c1) `--scale=1.05` (T × 1.05); (c2) the sign of T_pred flipped. Each must make the arrival fail where the unmutated
  score passes. Stated now from the frozen numbers: at D 187.5 and D 179.5, 5% of |T_pred| (7.5e-18, 8.1e-18) is above
  0.1 E (5.59e-18, 1.19e-17) only at 187.5, so (c1) is expected to fire at 187.5 and not at 179.5 or 150 (1.1e-17 against
  2.27e-16); (c2) fires at all three. A control that does not fire where this paragraph says it should is reported as such.
* Reference predictors, computed and reported for context at every D (not criteria): T = 0, and T = T(D 196.0) from
  #1221's table (−1.394174e-16, the nearest stored row, no extrapolation). Their misses over 0.1 E use the same E.
  From #1221's published numbers alone (arrivals not used): T = 0 misses 2.69 E at 187.5, 1.37 E at 179.5, 0.1005 E at
  150 (fails everywhere, at 150 by 0.5%). T = T(196) misses 0.20 E at 187.5, 0.20 E at 179.5 (both fail) and 0.039 E at 150
  (passes).

### 0.5 Step 3: D 150 (S3)

#1221 §3.1 did not certify D 150 (control (a): planted coverage 0.95 at the bar/10, needs < 0.90), so the 0.1 E bar has no
power there. D 150 is scored by 0.4 and labeled "outside the certified range" in every table. Its pass or miss
does not change #1221's verdict. The reading rule: a D 150 pass is evidence of nothing beyond "T_pred is within 0.1 E"
while the reference predictors above also pass; it counts as a sharper result only through miss/|T| and miss/u.

### 0.6 Step 4: discrepancy D1 (S4)

For each arrival and for D 196.0 (reference): first = `dDelta_full` of the first `harm` 13 line of `tail/release_ls.jsonl`
(outer 0). **D1 holds in a record iff |err_xcheck_M − |first|| ≤ 5e-5·|first|** (the record stores err_xcheck_M to five
significant digits). Reported: err_xcheck_M/T_M (T_M of 0.1), err_xcheck_M/|T|, err_xcheck_M/err_sum, and the Delta move of
the first accepted h13 step of the tail (`Delta` of outer 0 minus Delta_M32). Controls: D 196.0 must hold (#1221's table has
5.3103e-20 for both); the same test with T_M in place of |first| must fail in every record; err_xcheck_M × 1.001 must fail.

### 0.7 Error bars (what each ± is)

E: the ladder fit's estimator (planted-calibrated), not a bound. u: #1221's estimator `F·max(h, s)` (spread over fit
choices h and a propagated data error s). err_sum: the record's sum of a bound, an estimator and an empirical term (and D1
says most of it is a first pending value). T itself has no error bar here: it is the difference of two stored Deltas
whose own errors are err_sum-sized, and the miss is read against E, u and err_sum, never as a rigorous enclosure.

### 0.8 Changes after this point

Section 0.9 of the report, with the reason and the time.
