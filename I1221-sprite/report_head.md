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

