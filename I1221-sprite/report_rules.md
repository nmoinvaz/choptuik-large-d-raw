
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
