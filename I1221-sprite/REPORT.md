# #1221: can the M 48 tail's shift of Δ be predicted across D? (desk)

Sonnet agent on a sprite, for t5. Nothing committed, pushed or posted; `~/w1221` is unchanged. Run 2026-12-05 18:15–18:40 UTC (times marked ≈ were not read from a clock).
Code repo `0bdd0044`; raw-data repo files from `b20593ee` (no change to the folders used up to `59bcc6b7`, 18:29 UTC; ladder records from origin `b111c543`).

## Verdicts

1. **Premise holds.** All 16 distinct stored full solves (D 196 to 330) carry the stage logs that split the shift. T(D) = Δ_full − Δ_M32(h13) runs
   from −1.394e-16 (D 196) to −6.32e-17 (D 330). h15 is 99.48–99.59% of it. The M 32 → M 48 step at h13 is 5.9e-26 to 1.4e-25. The tail is 3594 of
   5343 s (67.3%) of the D 216.13 solve (`I1177-mm5/below250/timing_below250.txt`).
2. **Registered verdict (rules of §0, fixed at 18:25 UTC): the tail is predictable to < 0.1 E down to D 179.5**, the lowest D that passes with every higher
   tested D passing. D 187.5 and D 179.5 both have bar u = 0.0045 E (u = 2.5e-19 and 5.3e-19; E = 5.59e-17 and 1.19e-16). The prediction needs
   0.17% and 0.33% of |T| against the 3.7% and 7.3% that 0.1 E allows.
3. **D 150 is not certified by the registered rule: control (a) does not fire there.** With the bar divided by 10 the planted coverage is still 0.95 (needs
   < 0.90). The bar is wide enough that the check has no power at D 150, so the rule fails it. Conditions 2 and 3 hold there (bar 0.0032 E, real coverage 31/31).
   At D 150 |T| = 0.100 E, so T = 0 would miss by 0.1005 E and a prediction with a relative error under 99.5% passes (§3.4).
4. **Planted truth is recovered** (P1–P3, 34 scenarios each, coverage ≥ 0.90 in all 102 at both noise levels), and controls (b) `sign` (40/40), `mutate`
   (z_u 6.8e-5 → 115.7) and the extraction's mutation (rc 1) fire. Only control (a) at D 150 fails.
5. **Real rows.** Leave-one-out misses are ≤ 4.0e-4 E at every D from 196 to 267. The extrapolation matrix (fit on D ≥ D_c, predict the rows below, gaps 7.4 to
   57.1 in D) has misses ≤ 1.4e-4 E in 15 of 15 cells. Every miss is below the held-out record's err_sum (z_σ ≤ 0.066). The registered bar was exceeded
   in 0 of 31 cells (z_u ≤ 0.012). **One failure:** LOO at D 330 misses by 1.38 E (3.0e-22 against E = 2.2e-22), above the use range.
6. **The registered bar is at least 86 times the real misses** (z_u ≤ 0.012), because the planted noise σ = err_sum is 340× or more the real scatter of T (the replicate pair D 259.8994
   / 259.903 on two machines differs from the smooth fit by ≤ 1.8e-23, against err_sum 6.3e-21). err_sum is 70–99.95% `err_xcheck_M`, a first pending value (§7, D1).
   The verdict holds under both readings: bar 0.0045 E, or real misses ≤ 1.4e-4 E.
7. **Predictions for D 187.5 and 179.5 are frozen** (`predictions_1221.json`, sha256 `74a14e64…ba83`, 2026-12-05 18:29:43 UTC). No full-solve record of either was
   on origin then or at 18:33 UTC. T_pred(187.5) = −1.50636e-16, T_pred(179.5) = −1.62798e-16, T_pred(150) = −2.27649e-16. A pass on arrival is |T − T_pred| < 0.1 E
   (5.6e-18 and 1.19e-17), via `compare_arrival.py` (selftest passes and its ×1.05 control fails).
8. **The 3× is the tail alone.** The k* stage (549 s, M 48) is also skipped by an M 32-only check: 4143 of 5343 s, 4.4×. The check then has no err_resid at
   k* = 15, which this desk test does not assess.
9. **Discrepancy (D1):** `err_xcheck_M` in all 16 records equals the first pending dDelta of the tail's h13 re-converge, not the shift it produced
   (2.8e3 to 7.2e5 times the realized 1e-25). It is the larger part of err_sum.

Error bars used: **h** = half range of the 15 candidate fits (a spread over fit choices); **s** = the central fit's propagated error for σ_i = err_sum (an
estimator, not a bound); **u = F·max(h, s)** with F ≥ 1 from planted truths (an estimator calibrated on planted truths); **miss** = a difference between
a prediction and a stored value (the stored value's own error is err_sum, an empirical sum, not a bound); **E** = the ladder fit's estimator, calibrated on planted
truths (`predict.py`); the 0.1 E bar is the issue's.

```
check at D* below 216                                     what the desk test says
┌──────────────────────────────────────────────┐
│ jump (M 32, held)                            │ ── run
│ h5–h11 (M 32)                                │ ── run
│ h13 (M 32)         → Δ_M32(D*)               │ ── run
├──────────────────────────────────────────────┤
│ resample to M 48, re-converge h13  (1e-25)   │
│ h15, h17, h19, h21, h23 at M 48    (T_h)     │ ── replaced by T_pred(D*), bar 0.0045 E (D* 187.5, 179.5)
├──────────────────────────────────────────────┤
│ k* stage (M 48, err_resid at h15)  549 s     │ ── also skipped; its bound is not assessed here
└──────────────────────────────────────────────┘
```

## What I did, in order

| time (UTC) | step | output |
|---|---|---|
| ≈18:17 | read the issue (no comments), `AGENTS.md`, `hp/ladder_record.py`, `notes/LADDER_BAND.md`, `hp/i1087/predict.py` | |
| ≈18:19 | blobless clone of the raw repo in `~/raw1221`, checked out only text files (`.jsonl .json .md .txt .csv`) of `I1177-*`, `I1087-*`, `I1098-mac-a/ladder_records` | `want*.txt` |
| ≈18:23 | `extract_tail.py`: T per D from record + stage logs, exact decimals | `tail_rows.csv`, `extract_split.txt` |
| 18:25 | pass rules written into REPORT.md (§0), sha256 of the file stored | `REPORT_rules_v0.md`, `REPORT_rules.sha256` |
| ≈18:26 | `predict.py` for E at D 206, 196, 187.5, 179.5, 150 (20 s) | `predict_E.csv/json/log` |
| ≈18:27 | `tailfit.py planted` (2 noise levels × 4 truths × 34 scenarios × 40 seeds, 14 s) | `planted_1221.json` |
| 18:28 | `real.py`: LOO, extrapolation matrix, targets | `real_1221.json` |
| ≈18:29 | `controls.py`: mutate, sign, tight sweep, data subsets, exact Lagrange | `controls_1221.json` |
| 18:29:43 | predictions frozen | `predictions_1221.json`, `.sha256` |
| ≈18:30–18:38 | `compare_arrival.py` and its selftest, `xcheckM_check.py`, `extract_mutation_control.sh`, `run_all.sh` (every command again in a fresh directory: all seven outputs identical) | |

Processes: at most 2 at once, all under `nice -n 10`, each run under 30 s. No hp build, no solve.

### Data (step 1)

The issue names `below250_records`, `below216`, `pilot_records`, `check256_records`, `rerun` and `I1087-mm5`. Which carry the split:

| folder | record | stage logs (`jump`, `rls`, `rls13`, `tail`) |
|---|---|---|
| `I1177-win2/below216` D196.0, D206.0 | yes | yes |
| `I1177-win2/rerun` D259.0, D259.903 | yes | yes |
| `I1177-win2/pilot253` D253.068 (not named in the issue) | yes | yes |
| `I1087-mm5` D263, D265.08, D267 | yes | yes |
| `I1177-win2/below250_records`, `pilot_records`, `check256_records`, `check330_records` | copy of `direct_s.jsonl` only | **no**: the logs sit in the source folders `I1177-mm5/below250`, `I1177-mm5/D*`, `I1177-dh170/check256`, `I1177-dh170/check330` |
| `I1177-dh170/check330/record.jsonl` (folder level) | duplicate of `check330/D330.0` | no, dropped |

So 17 `record.jsonl` files give 16 rows; none lacks the split once the source folders are read. T is also rebuilt from each record's `per_harmonic` (h15–h23, f64 changes):
agreement ≤ 1.2e-32, which is 1e-16 of T (f64 rounding of the stored changes). Checks inside `extract_tail.py`: M 32 Δ from the string against the sum of the f64 parts of `rls13/direct_s.jsonl`
(≤ 4.9e-40, bar 1e-39), and the tail's last accepted Δ against the record's (0.0).

Machines (the `machine` field of each tail record): mac.lan (mm5) 9 rows, NATHAN-PC (win2) 5, dh170-fedora 2; all kernel commit `d40a9c62`.
E at the rows: D ≥ 216.13 from `hp/data/ladder_fit_band.csv` (exact D match); D 196 and 206 from `predict.py` run on the 22 ladder records, which equals the `B1` line of `I1177-win2/below216/D*/grade.txt`
(2.5411e-17, 1.0188e-17); D 187.5, 179.5, 150 from the same run (5.59e-17, 1.19e-16, 2.27e-15; the issue's 1.2e-16 and 2e-15 agree).


## 0. Pass rules, written 2026-12-05 18:25 UTC, before any fit touched the real data

Status of the data when these were written: the extraction (`extract_tail.py`, step 1) had run and its table of T(D)
(`tail_rows.csv`, `extract_split.txt`) had been read, and the records' `per_harmonic` fields had been printed. No fit
(polynomial, power law, smoother, least squares of any kind) had been run on T. The rules below are fixed; any change
after this point goes in section 0.9 with the reason and the time.

### 0.1 Quantities

* **T(D)** = Δ_full(D) − Δ_M32(D). Δ_full is the `Delta` of the full solve's `record.jsonl` (M 48, h23, 40 digits).
  Δ_M32 is the `Delta` of the last accepted step of `rls13/release_ls.jsonl` (M 32, h13). This is the M 32 → M 48 step at
  h13 plus h15–h23 at M 48. A row exists only where the record has `rls13/release_ls.jsonl`, `rls13/direct_s.jsonl`
  and `tail/release_ls.jsonl`. D and every Δ are parsed as exact decimals.
* **E(D)**: the ladder fit's E. D ≥ 216.13: `hp/data/ladder_fit_band.csv`, the row at the exact D. D 196 and 206:
  the `B1` line of `I1177-win2/below216/D*/grade.txt`. D 187.5, 179.5, 150: `hp/i1087/predict.py` on the 22 ladder
  records (the rule that made the CSV), or the issue's 1.2e-16 (D 180) and 2e-15 (D 150) if that run does not finish.
* **miss** = T_pred − T_stored. **m = |miss| / E(D)**. The issue's bar is m < 0.1.

### 0.2 Fits (fixed before use)

Candidates, each by unweighted least squares on the rows with D ≥ D_c, in mpmath at 60 digits on a centered and scaled
variable (so no float64 fit enters). Needs at least 2 more rows than parameters:

* poly: T as a polynomial of degree K ∈ {3, 4, 5, 6} in x = 1/(D−c), c ∈ {0, 1, 2}. 12 candidates.
* logpow: ln(−T) as a polynomial of degree K ∈ {2, 3, 4} in ln D. 3 candidates.

Value = the lower middle of the candidates sorted by their value at the target (the rule of `ladder_fit.py`).
h = half the range of the candidates. s = the central candidate's propagated data error with σ_i = the rows' err_sum.
Bar u = F·max(h, s), with F ≥ 1 calibrated on planted truths (0.3). Error-bar kinds: h is a spread over fit choices, s is
a propagated estimator (it is not a bound; err_sum is the sum of a bound, an estimator and an empirical term), F·max(h,s)
is an estimator calibrated on planted truths.

### 0.3 Planted truth (acceptance 1)

Same code, same D grid as the real rows (all 16), noise Gaussian with σ_i = the rows' err_sum (the issue's setting),
seeds 1–40. Truths, chosen by hand to look like the table and not fitted to it:

| name | form | in the candidates? |
|---|---|---|
| P1 | −A (D−2)^−1.5, A set so that T(216) = −1.18e-16 | logpow exactly; poly only as a series |
| P2 | −x (1.1e-14 + 3.1e-12 x + 5e-11 x²), x = 1/D | poly exactly (c = 0, K ≥ 3) |
| P3 | −B exp(−D/160), B set so that T(216) = −1.18e-16 | neither (smooth, out of family) |
| P4 (reported only) | P1 plus a Gaussian bump of 2e-3 |T| at D 257, width 3 | neither; not calibrated, not required |

Also run at σ_i = 1e-25 (the size of the M 32 → M 48 step, T_M) as a sensitivity. F = max over seeds 1–20 of
|pred − truth| / max(h, s) at the target, floored at 1. Validation on seeds 21–40.

**Planted truth is recovered if**, for P1, P2 and P3 at each target (the three D below and each cell of 0.4), the coverage
|pred − truth| ≤ F max(h, s) on seeds 21–40 is ≥ 90%, and the central value's mean error over seeds 1–40 is below its
bar. **Controls, each must fire:** (a) `tight`: the bar divided by 10 must bring coverage below 90% for at least one of
P1–P3 at every target; (b) `sign`: P2 with the sign of one row's T flipped must make that row's leave-one-out
miss/(F max(h, s)) exceed 1.

### 0.4 Real rows

* **Leave-one-out (LOO)**: for each row, the fit on all the others. Reported: miss, m = |miss|/E, z_u = |miss|/u (u the
  bar of 0.2, with the F of the planted run at that D), z_σ = |miss|/err_sum of the held-out record. z_σ uses a stated
  error of the held-out solve's Δ, which is not an error of T (T_M is 1e-25 while err_sum is 1e-21 to 6e-20); it is
  reported as the issue asks and read with that caveat.
* **Extrapolation matrix**: for D_c in {206, 216.13, 228.13, 245.64, 253.07}, fit on the rows with D ≥ D_c and predict each
  row below D_c. This is the use case (the check lies below every stored row). Reported with the gap D_c − D_target.
  The gap to D 187.5 is 8.5, to D 179.5 16.5, to D 150 46 (from the lowest row, D 196).
* **Coverage rule (acceptance 2)**: in the extrapolation matrix and in the LOO, at least 90% of the cells have z_u ≤ 1. If
  fewer do, the stated bar is not calibrated on the real rows and the verdict uses the empirical bar u_emp = the largest
  |miss| among cells with gap ≥ 0.5 × the target's gap.
* **Control `mutate`**: the real table with the row D 245.64 moved by +5% of its T must be flagged: its LOO z_u > 1.

### 0.5 Verdict rule (acceptance 3)

At a target D*, "the tail is predictable to < 0.1 E at D*" holds iff all of:

1. planted truth recovered (0.3, both controls fire);
2. the real coverage rule of 0.4 holds;
3. the bar at D* (u of 0.2, or u_emp when 0.4 replaced it) is < 0.1 E(D*).

It fails otherwise. "Down to D" is then the lowest of the tested D* (187.5, 179.5, 150) that passes with every higher D*
passing too, and the lowest cell D of the matrix that passes. Also quoted for every D: |T|, E, and the relative
precision 0.1 E/|T| the check needs from the prediction. If |T| < 0.1 E at some D, the prediction is not needed there
(a tail of zero passes), and that is said.

### 0.6 Predictions for D 187.5 and 179.5 (win2's solves, due tonight)

Written to `predictions_1221.json` (with its sha256 in section 4) before either solve's stored record is read. Both
inputs are the rows with D ≥ 196 (all 16 stored rows). The comparison is `compare_arrival.py`. Whether the origin
already holds either record at the time of writing is stated in section 4.

### 0.7 Independence of the predicted check from the ladder fit (to record)

What the predicted check shares with the ladder fit, and what it does not, in section 6.

### 0.8 Reading order of the output

Verdicts, then what I did, then tables with the command for each number, then what could not be done, then discrepancies.

### 0.9 Changes to these rules after 2026-12-05 18:25 UTC

No rule was changed. Added after the fits, not registered (post hoc): the sweep of the bar's divisor in control (a) (table F); the data-subset table and the exact-rational Lagrange
cross-check (table D); table G; the reading of the matrix cells by their real misses next to their bars (§3.2); the extraction's mutation control; the premise check of the 67%.
The text of 0.1–0.8 is the registered file's (`REPORT_rules_v0.md`, sha256 in `REPORT_rules.sha256`); only this 0.9 differs. (0.7 says "section 6": the independence record is §5 here.)

## 2. Tables (generated by `tables.py`, copied verbatim from `tables_1221.md`)

#### A. The 16 rows (extract_tail.py: `python3 -I extract_tail.py ~/raw1221 tail_rows.csv`)

| D | machine | T (1e-16) | T_M (M 32→48 step, h13) | h15 / T | err_sum | E at D |
|---|---|---|---|---|---|---|
| 196.0 | NATHAN-PC | -1.394174 | +1.44e-25 | 0.9959 | 5.31e-20 | 2.541e-17 |
| 206.0 | NATHAN-PC | -1.280586 | +1.35e-25 | 0.9958 | 6.44e-20 | 1.019e-17 |
| 216.13125 | mac.lan | -1.182009 | +1.27e-25 | 0.9957 | 5.34e-20 | 4.074e-18 |
| 228.13125 | mac.lan | -1.082521 | +7.74e-26 | 0.9955 | 5.58e-20 | 1.379e-18 |
| 245.6366177558899 | mac.lan | -0.963507 | +1.05e-25 | 0.9953 | 2.56e-20 | 2.779e-19 |
| 253.06821491606533 | NATHAN-PC | -0.920458 | +9.95e-26 | 0.9953 | 1.49e-21 | 1.379e-19 |
| 255.05502977642467 | mac.lan | -0.909593 | +9.82e-26 | 0.9953 | 1.36e-20 | 1.139e-19 |
| 256.5686101485725 | dh170-fedora | -0.901487 | +9.72e-26 | 0.9953 | 3.64e-22 | 9.838e-20 |
| 258.06797467813294 | mac.lan | -0.893599 | +9.63e-26 | 0.9952 | 8.73e-21 | 8.498e-20 |
| 259.0 | NATHAN-PC | -0.888766 | +9.57e-26 | 0.9952 | 2.85e-21 | 7.754e-20 |
| 259.89943950473935 | mac.lan | -0.884151 | +9.51e-26 | 0.9952 | 6.29e-21 | 7.095e-20 |
| 259.903 | NATHAN-PC | -0.884133 | +9.51e-26 | 0.9952 | 6.27e-21 | 7.092e-20 |
| 263.0 | mac.lan | -0.868609 | +9.32e-26 | 0.9952 | 1.15e-20 | 5.202e-20 |
| 265.08 | mac.lan | -0.858489 | +9.19e-26 | 0.9952 | 9.18e-21 | 4.208e-20 |
| 267.0 | mac.lan | -0.849358 | +9.07e-26 | 0.9952 | 2.44e-20 | 3.449e-20 |
| 330.0 | dh170-fedora | -0.631969 | +5.94e-26 | 0.9948 | 1.88e-20 | 2.181e-22 |

#### B. Leave-one-out (real_1221.json: `python3 -I real.py ~/w1221 predict_E.csv planted_1221.json real_1221.json`)

| D | miss = pred − T | E | m = miss/E | bar u | z_u = miss/u | z_σ = miss/err_sum | central |
|---|---|---|---|---|---|---|---|
| 196.0 | -1.53e-21 | 2.54e-17 | 6.03e-05 | 2.82e-19 | 0.00543 | 0.0289 | poly c2 K4 |
| 206.0 | +3.78e-22 | 1.02e-17 | 3.71e-05 | 6.32e-20 | 0.00598 | 0.00587 | poly c2 K4 |
| 216.13125 | +1.05e-24 | 4.07e-18 | 2.57e-07 | 2.23e-19 | 4.69e-06 | 1.96e-05 | poly c0 K6 |
| 228.13125 | -2.41e-22 | 1.38e-18 | 1.75e-04 | 5.73e-20 | 0.00421 | 0.00432 | poly c1 K4 |
| 245.6366177558899 | -2.83e-24 | 2.78e-19 | 1.02e-05 | 4.17e-20 | 6.8e-05 | 0.000111 | poly c0 K5 |
| 253.06821491606533 | +1.17e-25 | 1.38e-19 | 8.47e-07 | 2.03e-20 | 5.74e-06 | 7.85e-05 | poly c0 K6 |
| 255.05502977642467 | +3.92e-26 | 1.14e-19 | 3.44e-07 | 1.09e-20 | 3.61e-06 | 2.89e-06 | poly c0 K6 |
| 256.5686101485725 | +8.46e-25 | 9.84e-20 | 8.60e-06 | 1.28e-20 | 6.59e-05 | 0.00232 | poly c0 K5 |
| 258.06797467813294 | +1.04e-24 | 8.50e-20 | 1.22e-05 | 8.61e-21 | 0.00012 | 0.000119 | poly c2 K5 |
| 259.0 | +3.10e-23 | 7.75e-20 | 4.00e-04 | 8.09e-21 | 0.00383 | 0.0109 | poly c2 K4 |
| 259.89943950473935 | +1.84e-23 | 7.09e-20 | 2.59e-04 | 9.10e-21 | 0.00202 | 0.00293 | poly c1 K4 |
| 259.903 | +1.84e-23 | 7.09e-20 | 2.59e-04 | 8.49e-21 | 0.00216 | 0.00293 | poly c1 K4 |
| 263.0 | +4.74e-26 | 5.20e-20 | 9.11e-07 | 1.37e-20 | 3.46e-06 | 4.11e-06 | poly c0 K5 |
| 265.08 | +1.37e-26 | 4.21e-20 | 3.27e-07 | 2.92e-20 | 4.71e-07 | 1.5e-06 | poly c2 K6 |
| 267.0 | +3.42e-25 | 3.45e-20 | 9.92e-06 | 3.14e-20 | 1.09e-05 | 1.4e-05 | poly c2 K6 |
| 330.0 | -3.01e-22 | 2.18e-22 | 1.38e+00 | 2.83e-17 | 1.06e-05 | 0.016 | poly c2 K6 |

#### C. Extrapolation matrix: fit on rows with D ≥ D_c, predict each row below D_c

| D_c | target D | gap D_c(lowest used)−D | n fit | miss | E | m = miss/E | bar u | u/E | z_u | z_σ |
|---|---|---|---|---|---|---|---|---|---|---|
| 206 | 196.0 | 10.0 | 15 | -1.53e-21 | 2.54e-17 | 6.03e-05 | 2.82e-19 | 0.0111 | 0.00543 | 0.0289 |
| 216.13125 | 196.0 | 20.1 | 14 | -3.52e-21 | 2.54e-17 | 1.39e-04 | 3.02e-19 | 0.0119 | 0.0116 | 0.0663 |
| 216.13125 | 206.0 | 10.1 | 14 | -5.93e-22 | 1.02e-17 | 5.82e-05 | 1.33e-19 | 0.0131 | 0.00444 | 0.0092 |
| 228.13125 | 196.0 | 32.1 | 13 | -3.14e-21 | 2.54e-17 | 1.23e-04 | 6.42e-19 | 0.0253 | 0.00489 | 0.0591 |
| 228.13125 | 206.0 | 22.1 | 13 | -4.03e-22 | 1.02e-17 | 3.96e-05 | 3.39e-19 | 0.0333 | 0.00119 | 0.00626 |
| 228.13125 | 216.13125 | 12.0 | 13 | +6.77e-24 | 4.07e-18 | 1.66e-06 | 2.28e-18 | 0.561 | 2.97e-06 | 0.000127 |
| 245.6366177558899 | 196.0 | 49.6 | 12 | +2.41e-22 | 2.54e-17 | 9.49e-06 | 4.74e-16 | 18.7 | 5.09e-07 | 0.00454 |
| 245.6366177558899 | 206.0 | 39.6 | 12 | +5.47e-23 | 1.02e-17 | 5.37e-06 | 1.63e-16 | 16 | 3.35e-07 | 0.000849 |
| 245.6366177558899 | 216.13125 | 29.5 | 12 | +8.95e-24 | 4.07e-18 | 2.20e-06 | 4.66e-17 | 11.4 | 1.92e-07 | 0.000167 |
| 245.6366177558899 | 228.13125 | 17.5 | 12 | -3.21e-25 | 1.38e-18 | 2.32e-07 | 7.01e-18 | 5.08 | 4.58e-08 | 5.75e-06 |
| 253.06821491606533 | 196.0 | 57.1 | 11 | +2.21e-22 | 2.54e-17 | 8.69e-06 | 2.05e-15 | 80.7 | 1.08e-07 | 0.00416 |
| 253.06821491606533 | 206.0 | 47.1 | 11 | +4.58e-23 | 1.02e-17 | 4.49e-06 | 7.44e-16 | 73 | 6.16e-08 | 0.000711 |
| 253.06821491606533 | 216.13125 | 36.9 | 11 | -3.28e-24 | 4.07e-18 | 8.04e-07 | 2.29e-16 | 56.1 | 1.43e-08 | 6.13e-05 |
| 253.06821491606533 | 228.13125 | 24.9 | 11 | -2.59e-24 | 1.38e-18 | 1.88e-06 | 4.15e-17 | 30.1 | 6.25e-08 | 4.65e-05 |
| 253.06821491606533 | 245.6366177558899 | 7.4 | 11 | -4.39e-26 | 2.78e-19 | 1.58e-07 | 7.20e-19 | 2.59 | 6.1e-08 | 1.72e-06 |

#### D. The targets, fit on all 16 rows

| D* | T_pred | h (spread over candidates) | s (propagated, σ = err_sum) | F | bar u = F·max(h,s) | E | u/E | \|T_pred\|/E | 0.1E/\|T_pred\| |
|---|---|---|---|---|---|---|---|---|---|
| 187.5 | -1.50636e-16 | 1.46e-20 | 1.95e-19 | 1.28 | 2.50e-19 | 5.591e-17 | 0.0045 | 2.694 | 0.0371 |
| 179.5 | -1.62798e-16 | 2.97e-20 | 5.35e-19 | 1.00 | 5.35e-19 | 1.190e-16 | 0.0045 | 1.368 | 0.0731 |
| 150 | -2.27649e-16 | 3.38e-19 | 7.31e-18 | 1.00 | 7.31e-18 | 2.265e-15 | 0.0032 | 0.100 | 0.9951 |

Spread over data subsets (T_pred in 1e-16, rows with D ≥ D_c; `controls.py`):

| D_c | n rows | 187.5 | 179.5 | 150 |
|---|---|---|---|---|
| 196 | 16 | -1.50636 | -1.62798 | -2.27649 |
| 206 | 15 | -1.50640 | -1.62808 | -2.27747 |
| 216.13125 | 14 | -1.50645 | -1.62817 | -2.27825 |
| 228.13125 | 13 | -1.50644 | -1.62816 | -2.27821 |
| 245.6366177558899 | 12 | -1.50638 | -1.62807 | -2.27785 |
| 253.06821491606533 | 11 | -1.50634 | -1.62800 | -2.27761 |

Exact-rational Lagrange through the lowest m rows (second implementation; T in 1e-16):

| variable, m | 187.5 | 179.5 | 150 |
|---|---|---|---|
| c0 m3 | -1.50618 | -1.62724 | -2.26340 |
| c0 m4 | -1.50635 | -1.62795 | -2.27638 |
| c0 m5 | -1.50634 | -1.62791 | -2.27490 |
| c0 m6 | -1.50634 | -1.62789 | -2.27381 |
| c0 m7 | -1.50634 | -1.62790 | -2.27410 |
| c2 m3 | -1.50619 | -1.62731 | -2.26465 |
| c2 m4 | -1.50635 | -1.62796 | -2.27656 |
| c2 m5 | -1.50634 | -1.62791 | -2.27487 |
| c2 m6 | -1.50634 | -1.62789 | -2.27378 |
| c2 m7 | -1.50634 | -1.62790 | -2.27411 |

#### E. Planted truth at the targets (seeds 1–40; F from seeds 1–20, coverage on 21–40; σ = err_sum)

| truth | D* | F | coverage at F | coverage at F/10 | rms error | median bar max(h,s) | rms error / E |
|---|---|---|---|---|---|---|---|
| P1 | 187.5 | 1.28 | 1.00 | 0.35 | 1.66e-19 | 3.91e-19 | 0.0030 |
| P1 | 179.5 | 1.00 | 1.00 | 0.60 | 4.29e-19 | 1.92e-18 | 0.0036 |
| P1 | 150 | 1.00 | 1.00 | 0.95 | 5.58e-18 | 1.09e-16 | 0.0025 |
| P2 | 187.5 | 1.14 | 1.00 | 0.35 | 1.66e-19 | 3.88e-19 | 0.0030 |
| P2 | 179.5 | 1.00 | 1.00 | 0.60 | 4.30e-19 | 1.93e-18 | 0.0036 |
| P2 | 150 | 1.00 | 1.00 | 0.95 | 5.60e-18 | 1.09e-16 | 0.0025 |
| P3 | 187.5 | 1.00 | 1.00 | 0.35 | 1.71e-19 | 5.77e-19 | 0.0031 |
| P3 | 179.5 | 1.00 | 1.00 | 0.45 | 4.49e-19 | 2.19e-18 | 0.0038 |
| P3 | 150 | 1.00 | 1.00 | 0.95 | 5.50e-18 | 1.12e-16 | 0.0024 |
| P4 | 187.5 | 1.00 | 1.00 | 0.80 | 1.86e-19 | 1.57e-18 | 0.0033 |
| P4 | 179.5 | 1.00 | 1.00 | 1.00 | 4.92e-19 | 8.74e-18 | 0.0041 |
| P4 | 150 | 1.00 | 1.00 | 1.00 | 6.21e-18 | 5.52e-16 | 0.0027 |

Same, σ = 1e-25:

| truth | D* | F | coverage at F | coverage at F/10 | rms error | rms error / E |
|---|---|---|---|---|---|---|
| P1 | 187.5 | 1.00 | 1.00 | 1.00 | 5.91e-23 | 1.06e-06 |
| P1 | 179.5 | 1.00 | 1.00 | 1.00 | 3.17e-22 | 2.67e-06 |
| P1 | 150 | 1.00 | 1.00 | 1.00 | 6.00e-21 | 2.65e-06 |
| P2 | 187.5 | 1.00 | 1.00 | 1.00 | 6.49e-25 | 1.16e-08 |
| P2 | 179.5 | 1.00 | 1.00 | 1.00 | 2.52e-24 | 2.12e-08 |
| P2 | 150 | 1.00 | 1.00 | 1.00 | 7.19e-23 | 3.17e-08 |
| P3 | 187.5 | 1.00 | 1.00 | 1.00 | 5.73e-22 | 1.02e-05 |
| P3 | 179.5 | 1.00 | 1.00 | 1.00 | 2.12e-21 | 1.79e-05 |
| P3 | 150 | 1.00 | 1.00 | 1.00 | 4.42e-20 | 1.95e-05 |
| P4 | 187.5 | 1.00 | 1.00 | 1.00 | 3.99e-20 | 7.13e-04 |
| P4 | 179.5 | 1.00 | 1.00 | 1.00 | 1.26e-19 | 1.06e-03 |
| P4 | 150 | 1.00 | 1.00 | 1.00 | 1.43e-18 | 6.31e-04 |

Scenarios (P1–P3, 34 each, σ = err_sum) with coverage below 90%: 0. Same at σ = 1e-25: 0.

#### F. Controls (`controls.py`)

| control | result |
|---|---|
| mutate: D 245.6366177558899 moved by -4.818e-18 | LOO z_u 6.80e-05 → 115.7; fires True |
| sign: planted P2, row 245.6366177558899 flipped, 40 seeds | LOO z_u min 2159, median 4641; fires in 40/40 |

Tight sweep (post hoc): coverage on seeds 21–40 of P1, P2, P3 with the bar divided by d:

| D* | d=1 | d=10 | d=30 | d=100 | d=300 |
|---|---|---|---|---|---|
| 187.5 | 1.00/1.00/1.00 | 0.35/0.35/0.35 | 0.20/0.15/0.20 | 0.10/0.10/0.10 | 0.00/0.00/0.00 |
| 179.5 | 1.00/1.00/1.00 | 0.60/0.60/0.45 | 0.30/0.25/0.25 | 0.15/0.10/0.10 | 0.05/0.05/0.05 |
| 150 | 1.00/1.00/1.00 | 0.95/0.95/0.95 | 0.80/0.80/0.75 | 0.55/0.55/0.40 | 0.30/0.20/0.05 |

#### G. The precision the 0.1 E bar needs (0.1 E/|T|) against the leave-one-out miss/|T| (rows with E)

| D | \|T\| (1e-16) | E | needed 0.1 E/\|T\| | LOO miss/\|T\| | LOO miss/(0.1 E) |
|---|---|---|---|---|---|
| 196.0 | 1.39417 | 2.541e-17 | 1.823e-02 | 1.10e-05 | 6.03e-04 |
| 206.0 | 1.28059 | 1.019e-17 | 7.956e-03 | 2.95e-06 | 3.71e-04 |
| 216.13125 | 1.18201 | 4.074e-18 | 3.446e-03 | 8.85e-09 | 2.57e-06 |
| 228.13125 | 1.08252 | 1.379e-18 | 1.274e-03 | 2.23e-06 | 1.75e-03 |
| 245.6366177558899 | 0.96351 | 2.779e-19 | 2.885e-04 | 2.94e-08 | 1.02e-04 |
| 253.06821491606533 | 0.92046 | 1.379e-19 | 1.498e-04 | 1.27e-09 | 8.47e-06 |
| 255.05502977642467 | 0.90959 | 1.139e-19 | 1.252e-04 | 4.31e-10 | 3.44e-06 |
| 256.5686101485725 | 0.90149 | 9.838e-20 | 1.091e-04 | 9.39e-09 | 8.60e-05 |
| 258.06797467813294 | 0.89360 | 8.498e-20 | 9.510e-05 | 1.16e-08 | 1.22e-04 |
| 259.0 | 0.88877 | 7.754e-20 | 8.725e-05 | 3.49e-07 | 4.00e-03 |
| 259.89943950473935 | 0.88415 | 7.095e-20 | 8.024e-05 | 2.08e-07 | 2.59e-03 |
| 259.903 | 0.88413 | 7.092e-20 | 8.022e-05 | 2.08e-07 | 2.59e-03 |
| 263.0 | 0.86861 | 5.202e-20 | 5.989e-05 | 5.45e-10 | 9.11e-06 |
| 265.08 | 0.85849 | 4.208e-20 | 4.902e-05 | 1.60e-10 | 3.27e-06 |
| 267.0 | 0.84936 | 3.449e-20 | 4.061e-05 | 4.03e-09 | 9.92e-05 |
| 330.0 | 0.63197 | 2.181e-22 | 3.451e-07 | 4.76e-06 | 1.38e+01 |

## 3. Reading of the tables

### 3.1 The registered rule at each target (§0.5)

| D* | planted coverage P1/P2/P3 (≥ 0.90) | control (a) coverage at bar/10 (must be < 0.90 for one truth) | control (b) sign | real coverage LOO, cells | u/E (< 0.1) | registered verdict |
|---|---|---|---|---|---|---|
| 187.5 | 1.00 / 1.00 / 1.00 | 0.35 / 0.35 / 0.35: fires | fires 40/40 | 16/16, 15/15 | 0.0045 | **PASS** |
| 179.5 | 1.00 / 1.00 / 1.00 | 0.60 / 0.60 / 0.45: fires | fires 40/40 | 16/16, 15/15 | 0.0045 | **PASS** |
| 150 | 1.00 / 1.00 / 1.00 | 0.95 / 0.95 / 0.95: **does not fire** | fires 40/40 | 16/16, 15/15 | 0.0032 | **FAIL** (control a) |

(Table E and F above; the coverage and F are per scenario in `planted_1221.json` key `err_sum.cal`.) At σ = 1e-25 control (a) fires at no D; the registered noise
is σ = err_sum, so that run is a sensitivity only (planted errors there are 1e-8 to 2e-5 E, P4's bump 6e-4 to 1e-3 E).

### 3.2 What the real rows say

* LOO (table B): D 196 to 267, largest m = 4.0e-4 (D 259.0); 15 of 16 rows have m < 0.1. D 330 has m = 1.38. At D 330 E (2.2e-22) is the fit's tight anchor, and T needs 3.5e-7 of itself (table G); the stored rows reach 4.8e-6.
* Extrapolation matrix (table C): 15 cells, gaps 7.4 to 57.1 (gap = lowest row in the fit minus the target). Largest m = 1.4e-4 (D_c 216.13 → 196, gap 20.1). The largest gap, D_c 253.07 → 196, misses by 2.2e-22 = 8.7e-6 E. D 150 lies 46 below the lowest row, inside the tested gaps.
* The matrix's bars u (σ = err_sum) are not below 0.1 E in 10 of 15 cells (u/E up to 81, table C): fits on D ≥ 245 only, extrapolated far, amplify σ = err_sum by 10⁴ to 10⁵. Those cells are not the geometry of the check (16 rows down to D 196). They pass by their real misses, not by their bars.
* z_σ = miss/err_sum of the held-out record is ≤ 0.066 in every cell: no stored solve can see the miss at its own stated error.
* Replicate pair: D 259.8994 (mac.lan) and D 259.903 (NATHAN-PC) differ in T by 1.82e-21, and the smooth fit predicts each from the other rows to 1.84e-23. That is an upper bound on the machine-to-machine scatter of T, 340 times below their err_sum (6.3e-21).

### 3.3 Spread over fit choices and a second implementation

* h (candidate range, 15 candidates): 1.5e-20 (187.5), 3.0e-20 (179.5), 3.4e-19 (150), that is 2.6e-4, 2.5e-4 and 1.5e-4 E.
* Data subsets D ≥ D_c (table D, second part): T_pred moves by 1.1e-20 (187.5), 1.9e-20 (179.5), 1.8e-19 (150) from D_c = 196 to 253.
* Exact-rational Lagrange through the lowest 4 to 7 rows in 1/D or 1/(D−2) (no least squares, no candidate rule, no mpmath): 187.5 −1.50634 to −1.50635e-16, 179.5 −1.62789 to −1.62796e-16,
  150 −2.27378 to −2.27656e-16, against the central −1.50636, −1.62798, −2.27649e-16: 1e-21 to 9e-21 at 187.5 and 179.5, up to 2.7e-19 at 150 (1.2e-4 E). Even three points (m = 3) are within 3e-4 to 6e-4 E (1.8e-20, 7.4e-20, 1.3e-18).
  The two share the stored rows, the extraction, and the assumption that T is smooth in 1/D.

### 3.4 T against E (table G, table D)

| D* | \|T_pred\| / E | needed relative precision 0.1 E/\|T\| | bar u/\|T\| |
|---|---|---|---|
| 187.5 | 2.69 | 3.7% | 0.17% |
| 179.5 | 1.37 | 7.3% | 0.33% |
| 150 | 0.100 | 99.5% | 3.2% |
| 216.13 (stored row) | 29 | 0.34% | LOO miss 8.9e-9 of T |
| 245.64 (stored row) | 347 | 0.029% | LOO miss 2.9e-8 of T |

The tail matters (|T| > 0.1 E) at every D from 330 down to D 150. At D 150 it is 0.100 E: T = 0 misses by 0.1005 E, a prediction with a relative error below 99.5% passes. Between D 216 and 267 E is so small that
the check needs T to 3.4e-3 (D 216) down to 4e-5 (D 267) of itself, and the LOO misses of the stored rows are 1.6e-10 to 2.2e-6 of T there (table G).

## 4. Frozen predictions (before any D 187.5 or D 179.5 record was read)

`predictions_1221.json`, frozen 2026-12-05 18:29:43 UTC, sha256 `74a14e64fe47e2914a701255b5e8659244c311a465c2521ed4ef02784392ba83` (`predictions_1221.sha256`). Raw origin at `59bcc6b7`: no full-solve
record of D 187.5 or 179.5 (the matches of `grep D187.5` are chain states `anm_pin3_D187.5246.npz` of T129/T130, a different object); rechecked at `0984aba4`, 18:33:17 UTC, and at `d8ca2d11`, 18:37:41 UTC: none.

| D* | T_pred | h | s | u = F·max(h,s) | E | 0.1 E | spread over data subsets |
|---|---|---|---|---|---|---|---|
| 187.5 | −1.50636e-16 | 1.5e-20 | 1.95e-19 | 2.50e-19 | 5.59e-17 | 5.59e-18 | −1.50634 to −1.50645e-16 |
| 179.5 | −1.62798e-16 | 3.0e-20 | 5.35e-19 | 5.35e-19 | 1.19e-16 | 1.19e-17 | −1.62798 to −1.62817e-16 |
| 150 | −2.27649e-16 | 3.4e-19 | 7.31e-18 | 7.31e-18 | 2.27e-15 | 2.27e-16 | −2.27649 to −2.27825e-16 |

On arrival: `python3 -I compare_arrival.py predictions_1221.json RECORD_DIR 187.5` (rc 0 iff |T − T_pred| < 0.1 E). It prints the miss over 0.1 E, over u, over the record's err_sum, and whether T lies in the
subset spread. win2 runs these two with `KMAX 25` (`below216/predicted_times.md`): a tail through h25 adds c25, about 6e-28 by r = 0.0072 from `kmax_rule.txt` at D 196, 2e-9 of u. T is taken the same way.
If either arrives with a miss above u, the likeliest cause is a non-smooth feature of T below D 196 that no stored row can show; the report's verdict at that D* then fails.

## 5. What the predicted check shares with the ladder fit

The predicted check at D* is Δ_M32(D*) (a new M 32 solve) plus T_pred(D*), compared with the ladder fit's value C(D*) and its E.

| | shared? |
|---|---|
| data points | **no.** The fit's 22 records are D 250, 300, 360, …, 20000; the 16 T rows are D 196 to 267 and 330; no D is common (checked). Eleven T rows (D 253.07 to 330) and five below 250 have been checked against the fit (14 in `notes/LADDER_BAND.md`, D 196 and 206 in their `grade.txt` B1) and are never its data. |
| kernel and code | **yes for the T rows' own stages:** all 16 are `d40a9c62`, form S, `ladder_new.sh`, `ladder_record.py`. The M 32 stage of the check is the same code as the M 32 stage inside each T row, so a defect common to the M 32 stages cancels in T and does not cancel in the comparison with C. The ladder records carry no `commit` field; one start state is named `fastmul5`, so some of the fit's data came from an older arithmetic, which I could not confirm. |
| smoothness hypothesis | **yes.** The fit takes Δ analytic in 1/n (central candidate 1/D, level 0, K 13). The predictor takes T analytic in D (central 1/(D−2), K 4). A non-analytic feature of Δ between D 196 and 250 breaks the fit and is what the check tests. A non-analytic feature of T below D 196 breaks the predictor and not the fit. |
| the yardstick | **yes.** 0.1 E is the fit's own estimator, so a pass says the check can resolve the fit's error, not that the fit is right. |
| not in this test | the M 32-only check's own error (err_resid at kfree 13, no k* stage, no err_tail from h15 on). |

## 6. What could not be done

* D 187.5 and 179.5: not on origin at 18:33 UTC. The comparison waits for them (`compare_arrival.py`).
* Nothing below D 196: a feature of T there is untestable by any stored row. The matrix tests gaps up to 57 below a fit's lowest row, which covers D 150's 46, not what lies at D 150.
* The M 32-only check's own error bound and its time were not assessed (no solve, no hp build). The 3× and the 4.4× are shares of stored stage times at D 216.13 only (`timing_below250.txt`); win2's D 196 and 206 times were not read.
* σ for T: no independent noise measurement beyond one replicate pair. The planted noise is the issue's (err_sum), an overestimate (D1).
* No plot. No SVG (I am not on the coordinator's machine).
* `I1087-dh370` and `I1087-mac` hold no `record.jsonl`; `I1088-*` folders were not read (not named).

## 7. Discrepancies

* **D1. `err_xcheck_M` is not the M 32 → M 48 shift.** The basis string says "the h13 re-converge at M 48 ... moved Delta by this, the M 32 to 48 shift at kfree 13 as measured". In all 16 records
  `err_xcheck_M` equals |first pending dDelta of the tail's h13 re-converge| (`xcheckM_check.txt`: the values agree to the printed digits, e.g. D 216.13: 5.3356e-20, `tail/release_ls.jsonl` h13 outer 0 `dDelta_full`). The Δ moved
  +4.55e-22, −4.55e-22, −4.8e-25 in the three accepted steps and ended 1.27e-25 above the M 32 value (D 216.13; Δ strings in `I1177-mm5/below250/D216.13125/{rls13,tail}/release_ls.jsonl`). The pending value is 2.8e3 to 7.2e5 times the realized shift (T_M) and
  70–99.95% of err_sum in every row; its sign flips from row to row (e.g. +5.31e-20 at D 196, −1.11e-20 at D 263). The source is the record maker: `hp/i1087/make_records.sh` (copy `I1177-mm5/tools/make_records.sh`, lines 4–6 and 24–34) takes `abs(a[0]['dDelta_full'])` of the first h13 line of the tail log and writes it as `--xcheck "M|…|… moved Delta by this, the M 32 to 48 shift at kfree 13 as measured"`,
  its comment reading the first record's dDelta_full as "the M 32 to 48 shift". `ladder_record.py` stores what it is given. I did not check whether the first-order value was meant as an estimator of the shift (its basis says "as measured"). Effect: err_sum overstates the M dependence by that factor, the `B2d` gate (err_xcheck_M / err_sum ≥ 0.5) tests a pending estimate, and the planted noise of §0.3 is far above the real scatter. Nothing was changed.
* **D2 (none in the numbers).** The issue's shifts −8.9, −9.1, −1.08, −1.18e-16 (D 258, 255, 228, 216) are T (−8.936, −9.096, −10.825, −11.820e-17). Its E at D 180 and 150 (1.2e-16, 2e-15) agree with `predict.py` at D 179.5 and 150 (1.19e-16, 2.27e-15).
* **D3 (layout).** The issue's win2 folders `below250_records`, `pilot_records`, `check256_records` hold a copy of the record (`direct_s.jsonl`), not the stage logs (§ Data).

## 8. Files and commands

All from `~/out1221` unless noted (a raw checkout `~/raw1221`, worktree `~/w1221`; `python3` = `~/venv/bin/python`). `bash run_all.sh ~/raw1221 ~/w1221 ~/out1221` reruns every step in a fresh directory and compares: all seven outputs identical (18:3x UTC).

| number | file | command |
|---|---|---|
| T per D, T_M, T_h, checks | `tail_rows.csv`, `extract_split.txt` | `python3 -I extract_tail.py ~/raw1221 tail_rows.csv extract_split.txt` |
| extraction control (rc 1 on a 1e-34 change of Δ_M32; rc 0 unmutated) | | `bash extract_mutation_control.sh ~/raw1221` |
| E at D 206 … 150 | `predict_E.csv/json/log` | `cd ~/w1221/hp && python3 i1087/predict.py ~/raw1221/I1098-mac-a/ladder_records --targets=206,196,187.5,179.5,150 --seeds=40 --out=$HOME/out1221/predict_E` (exit 0; checks pass; tight and shift controls fire) |
| planted truth, F, coverage | `planted_1221.json` | `python3 -I tailfit.py planted planted_1221.json --seeds=40` |
| LOO, matrix, targets | `real_1221.json` | `python3 -I real.py ~/w1221 predict_E.csv planted_1221.json real_1221.json` |
| controls, subsets, Lagrange | `controls_1221.json` | `python3 -I controls.py ~/w1221 planted_1221.json controls_1221.json` |
| every table above | `tables_1221.md` | `python3 -I tables.py > tables_1221.md` |
| the frozen prediction | `predictions_1221.json` | built from `real_1221.json` and `controls_1221.json` at 18:29:43 UTC (the builder was inline; its output is the file and its sha256) |
| arrival comparison | | `python3 -I compare_arrival.py --selftest ~/raw1221` (PASS, ×1.05 control fails) |
| D1 | `xcheckM_check.txt` | `python3 -I xcheckM_check.py ~/raw1221 tail_rows.csv` |
| rules as registered | `REPORT_rules_v0.md`, `REPORT_rules.sha256` | `sha256sum REPORT_rules_v0.md` |
| tail share of time, kstar | `I1177-mm5/below250/timing_below250.txt` (raw) | tail 3594 s, k* 549 s, total 5343 s at D 216.13 |
| E of the band rows | `hp/data/ladder_fit_band.csv` (code repo) | |

```
~/out1221
├── REPORT.md  REPORT_rules_v0.md  REPORT_rules.sha256
├── extract_tail.py  tailfit.py  real.py  controls.py  tables.py  compare_arrival.py  xcheckM_check.py
├── run_all.sh  extract_mutation_control.sh
├── tail_rows.csv  extract_split.txt  predict_E.{csv,json,log}
├── planted_1221.json  real_1221.json  controls_1221.json  tables_1221.md
├── predictions_1221.json  predictions_1221.sha256
└── xcheckM_check.txt
```
