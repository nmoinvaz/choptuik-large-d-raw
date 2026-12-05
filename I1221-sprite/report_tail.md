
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
