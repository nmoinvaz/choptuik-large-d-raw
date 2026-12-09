# I1201-mm5: results

Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1201. Code: branch `wip/i1201`, `solver/lowd_law/`. Times UTC.
Environment: `~/venv-md680` (numpy, scipy, multidouble 6.x through `solver/proof/la.py`), Mac mini M5 Pro, nice 19.

## 1. Blind check (stored files only)

The report's prediction is in raw commit **37f3fb7e0** (2026-12-05 16:50:44 UTC, "I1200-sprite: ..."); issue comment 7441652028
(16:51:24 UTC) quotes it. That commit is the only dated record of the prediction. The sprite's own run ended about 16:02 UTC and its
working directory is not dated, so the prediction is known to exist from 16:50 UTC on, not before.

Every row below D 3.031 entered the raw repository after that commit (first-push times of the solve files):

| D | file | first push (UTC) |
|---|---|---|
| 3.026, 3.028 (M 320) | I1153-dh610/march/mq_D3.0260_M320.json, mq_D3.0280_M320.json (ff85db2da) | 2026-12-06 00:16 |
| 3.022, 3.024 (M 320) | mq_D3.0220_M320.json, mqr_D3.0240_M320.json (2ef3c9514) | 2026-12-06 22:18 |
| 3.028 (M 384) | I1153-macm3/rn/rn384_D3.0280_M384.json (c3acdb97a) | 2026-12-08 20:54 |
| 3.024 (M 384) | rn384_D3.0240_M384.json (ed93ed4c3) | 2026-12-08 23:17 |
| 3.020 (M 320) | mqfr_D3.0200_M320.json (6bcb1aee8) | 2026-12-08 23:06 |

Push time bounds a solve's end, not its start: the files store no start time. Their `Delta_start` is the M 512 series continuation
(3.022, 3.026, 3.028) or an earlier iterate of the same solve (3.020, 3.024), never the report's fit, so the report's prediction did
not enter the measurement. D 3.030 and 3.032 were pushed 2026-12-05 19:43 and 19:02 UTC (also after the commit) but were not in the report's table.

The report states predictions at D 3.02, 3.01 and 3 only. **It states none at 3.022 to 3.028**; those rows are evaluated here from the
report's stored coefficients (`I1200-sprite/results/p2/real_*.json`, never refit) and are marked post hoc.

F (finite limit), window 0.05, model C, against the measured Delta. "spread" = max minus min of F's prediction over R, C, S x windows 0.05,
0.1 (a spread over fit choices, not a bound). Sigma of the row: R (resolution change, floor 1e-10), C (primary), S (series difference).

| D | M | | measured | F pred | pred - meas | spread | diff / spread | diff / sigma_C | diff / sigma_S | diff / sigma_R |
|---|---|---|---|---|---|---|---|---|---|---|
| 3.02 | 320 | stated | 2.2033045 | 2.2032975 | -7.04e-06 | 8.1e-06 | -0.87 | -17.5 | -0.17 | -7.0e+04 |
| 3.022 | 320 | post hoc | 2.2271230 | 2.2271202 | -2.73e-06 | 4.2e-06 | -0.64 | -14.0 | -0.14 | -2.7e+04 |
| 3.024 | 384 | post hoc | 2.2499424 | 2.2499415 | -9.47e-07 | 2.2e-06 | -0.44 | -10.5 | -0.11 | -6.9e+01 |
| 3.026 | 320 | post hoc | 2.2718555 | 2.2718552 | -2.91e-07 | 1.1e-06 | -0.27 | -7.5 | -0.08 | -2.9e+03 |
| 3.028 | 384 | post hoc | 2.2929412 | 2.2929411 | -6.55e-08 | 4.9e-07 | -0.13 | -4.2 | -0.04 | -1.6e+01 |
| 3.030 | 320 | post hoc | 2.3132677 | 2.3132677 | -1.01e-08 | 2.0e-07 | -0.05 | -1.8 | -0.02 | -1.0e+02 |

- At D 3.02 the report's number 2.20330 agrees with the measurement to 7.0e-6, 0.87 of its spread. The measurement is above the top of F's
  spread (2.2033009) by 0.45 spread. Against the planted selection bias of F at D 3.02 (-1.9e-5) the difference is 0.37 of it, against the
  estimator sd (1.6e-7) it is -44. The sign agrees with the bias (the refit sits below).
- Against the row's sigma it is outside under C (17.5 sigma) and R, inside under S (0.17 sigma). sigma_C at 3.02 is 4.0e-7, which is 1 % of
  the series difference; the row has no M 384 yet (D 3.020 at M 384 is still being solved), so sigma_R = 1e-10 is the floor, not a measured
  resolution change (the measured M 384 - M 320 change is 1.4e-8 at 3.024 and 4.0e-9 at 3.028).
- P and Q: pred - meas -1.5e-5 and -1.5e-5 at 3.02, twice F's difference; the measurement is outside their spreads too (P 2.2030307 to 2.2032949,
  Q 2.2032186 to 2.2033002).
- F, P and Q all agree with the measurement to 1.5e-5 (L: +2.9e-4). Delta(3.02) therefore does not discriminate the laws; the report said so (§4.5).
- Controls: `--mutate shift` (+1e-4 on every measured value) raises the largest |diff/sigma_C| from 710 to 1.8e4.

## 2. Rerun, rules unchanged

Rows: the report's 45 plus 7 new below rows (D 3.020, 3.022, 3.024, 3.026, 3.028, 3.030, 3.032), 52 rows, 17 of them below D_c = 3.0431;
M 384 where stored (3.024, 3.028, 3.032, 3.033, 3.036, 3.038, 3.0425, 3.043 of the below rows). sigma by kind: R from the M change, floor
1e-10; C and S use the M 512 series (k <= 8, D0 3.0475; control: five stored sums to 1e-12; the new table reproduces the report's
`Delta_series` column to 1e-11 at its ten below rows). The sensitivity table `current` (current best rows everywhere) gives the same verdict, K, spans
and eps* (`results/current/summary.md`).

Controls (bar written before the run, README): the report's table is rebuilt byte for byte; part2 on it reproduces the report's real_C
windows 0.05 and 0.1: verdict, K, F, P, L predictions to every digit, Q's theta search to 4e-8, and the LOO scores to 1.7e-6
relative (F, window 0.05), 8e-5 (P) and 1e-4 (Q) (the cause is not isolated: la.py or multidouble differ from the sprite's build, or the numpy theta search does; the verdict, K and eps* are unchanged).
The README's "1e-9" for predictions was too tight for Q's theta (4e-8) and is recorded here. `--mutate swap` raises the finite LOO by 3e14 (bar 10);
`--mutate noerr` leaves the verdict "finite" (3.2e-5 / 0.12 at window 0.05): the control as written ("must become undecided") fails,
as it did in the report (the finite / power ratio moves from 1.3e-2 to 2.6e-4; both are "finite").

`summary.md` has the numbers. The rule's result:

| | report (#1200), rows to D 3.031 | rerun (#1201), rows to D 3.020 |
|---|---|---|
| cells with verdict "finite" | 15 of 15 | 15 of 15 |
| planted identification, window 0.05 (F / P / Q) | 65 / 24 / 79 % (bar 90 %, missed) | 100 / 93 / 100 % (met) |
| planted identification, windows 0.1 to 0.7 | 100 % each | 100 % each |
| **verdict word** | undecided | **finite** (by the rule) |
| primary cell (C, 0.05): n, LOO finite / power | 18, 6.58 / 913 | 25, 20.2 / 1560 |
| Delta(3), F, primary cell | 1.848 | 1.887 |
| Delta(3) span, F (R, C, S x windows 0.05, 0.1; fit choices) | 1.847 to 1.873 | 1.862 to 1.919 |
| Delta(3) span, Q | 1.816 to 1.841 | 1.816 to 1.852 |
| Delta(3.02), Delta(3.01) F, primary cell | 2.20330, 2.06419 | 2.20330, 2.06450 |
| planted selection bias of F at D 3.02, 3.01, 3 (window 0.05) | -1.9e-5, -4.7e-4, -0.029 | -1.8e-5, -6.8e-4, -0.066 |
| estimator sd, same | 1.6e-7, 2.1e-6, 6.4e-5 | 9.1e-8, 1.3e-6, 3.9e-5 |
| next D that decides (one extra point of error 1e-6, all of F, P, Q >= 90 %, window 0.05) | 3.010 | **3.0125** (3.018 passes, but P falls to 0.72 at eps 0.015 and 0.64 at 0.014, 300 draws) |
| the rule's eps* (F vs P differ by 1e-5), C 0.05 | 0.0196 (D 3.0196) | 0.0190 (D 3.0190); windows 0.1 and S: at the data's edge (0.020) |
| planted check at eps*, z >= 10 in F plants / P plants | 1 % / 32 % | 0 % / 100 % (fails again) |

Facts the table does not carry:
- The P family's fit rides its lower bound p = 0.02 (window 0.05, C: 0.0200); the rule compares the best of a family bounded to p in (0.02, 1.2).
  chi2 of the power law eps^p(a0 + ... + a6 eps^6): at p = 0.02, 373 on 25 rows (C), 0.06 (S), 1.3e7 (R); at p = 0.15, 2.0e6 (C), 1457 (S), 8.4e9 (R).
  The report had 16.9 and 5.6e4 (C, 18 rows). F's best chi2 is 11.4 (C). The published curve 3.878 eps^0.15 lies 0.0467 below Delta(3.02) (0.0201 at 3.031).
- The move of F's Delta(3) from 1.848 to 1.887 is +0.039, outside the old span's top (1.873) and of the sign and the size of the old planted bias
  (-0.029: 1.848 + 0.029 = 1.877). The new planted bias is -0.066. The span is a spread over fit choices; the bias is a simulation; neither is a bound.
- The verdict word "finite" says which family the LOO prefers when the rule's two conditions hold. It is not a measurement of Delta(3).
- D 3.020 is M 320 only. When its M 384 lands, sigma_R there changes from the floor to a measured value, and sigma_C, sigma_S are unchanged.

## 3. Which fits use la.py

| step | backend | where |
|---|---|---|
| every quoted real-data fit (F, L: linear; P, Q: theta at the profile's optimum) and every exact LOO | `la.lstsq(..., cov=True, rtol=1e-3, noise="mark")`, double-double rounded once | `fitlib._solve` backend "dd" |
| theta scan (33-point grid) and bounded Brent search of P, Q | numpy: `np.linalg.qr`, `np.linalg.solve`, `np.linalg.inv`, `np.linalg.cond` on the column-scaled design (refuses cond > 1e9) | `fitlib._chi2` backend "f64" |
| the planted runs (planted, extra, withpoint, plantedP) | the same numpy path, 100 draws per cell | `analyze(..., "f64")` |

`fit_audit.py` instruments numpy.linalg.lstsq, np.polyfit and numpy.linalg.solve. The pipeline calls only `numpy.linalg.solve` of those, on the
triangular R of the QR (fitlib.py:48). `np.linalg.qr` is not instrumented, so the audit does not see the factorization.
- `audit/audit_real_0.05_C.log`: `part2.py real --windows 0.05 --errmodel C` under fit_audit: 7679 solves, worst float64 against double-double
  2.3e-15 (cond 5.0e7, the 1-norm of R); `audit/audit_planted_0.05_C.log`: `planted --window 0.05 --nreal 3`: 6628 solves, worst 2.5e-15, cond up to 1.4e8.
- Because that covers only the triangular solve, `solver/lowd_law/backend_diff.py` compares the whole f64 fit with the dd fit on every (family, K, j) of
  the 15 cells (720 fits; `audit/backend_diff.json`): 89 are refused by the f64 backend (cond > 1e9; they are dropped from the planted runs), the
  631 compared agree on the coefficients to a median 3.7e-13, 95th percentile 9.6e-10, max 1.5e-8 (cond up to 9e8); chi2 to a median 1.4e-11, max 2.3e-5;
  the LOO to a median 3.2e-10, 95th percentile 1.5e-5, **max 5.8e-2** relative. The planted identification rates inherit the f64 LOO, which is exact only up to that.
- Not moved to la.py: the theta search and the planted bulk ; the report's choice, unchanged, and not timed here.
