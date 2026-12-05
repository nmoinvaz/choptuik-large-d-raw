# #1226: #1221's frozen tail predictions scored against the arrivals (desk)

Sonnet agent on a sprite, for t5. Nothing committed, pushed or posted; `~/w1226` is unchanged (HEAD `583f1b1b`, clean). Outputs are in `~/out1226` only (no credentials; t5 decides what goes to the raw repository).
Run 2026-12-05 20:44–20:55 UTC (clock readings from `date -u`). Raw-data repository: blobless clone `~/raw1226`, text files only, at `8a55e9dc` (origin HEAD when D 179.5 arrived, 20:49:10 UTC).
Two GitHub API calls (the issue and its comments; the issue has no comments).

## Verdicts

1. **All three arrivals pass the registered rule** (|T − T_pred| < 0.1 E, `compare_arrival.py` rc 0 on each):

   | D | T measured | T_pred | miss = T − T_pred | miss/E | miss/(0.1 E) | pass | raw commit |
   |---|---|---|---|---|---|---|---|
   | 187.5 | −1.506340e-16 | −1.506362e-16 | +2.134e-21 | 3.8e-5 | 3.8e-4 | PASS | `7b01b6e5` |
   | 179.5 | −1.627895e-16 | −1.627982e-16 | +8.683e-21 | 7.3e-5 | 7.3e-4 | PASS | `8a55e9dc` |
   | 150.0 (outside the certified range, §3) | −2.274092e-16 | −2.276492e-16 | +2.400e-19 | 1.1e-4 | 1.1e-3 | PASS | `1c298e85` (rls13 files `598ee733`) |

   The frozen file checked out (sha256 `74a14e64…ba83`, §2). Both D that #1221 certified (187.5 and 179.5) pass with a margin of 2600× and 1400× on the 0.1 E bar, and miss by 0.0085 u and 0.016 u (u = #1221's planted-calibrated bar), so the "miss above u" clause of #1221 §4 does not trigger.
2. **D 150 is scored outside the certified range** (#1221 §3.1: control (a) has no power at D 150). Its pass is weak evidence: the trivial predictor T = T(D 196) also passes there (0.039 E), and T = 0 fails by only 0.4% (0.1004 E). At 187.5 and 179.5 both trivial predictors fail (T = T(196): 0.20 E at each). The ×1.05 control on T fires at 187.5 only (as stated in §0.4 before the run); the sign-flip control fires at all three. At D 150 the miss is 0.033 u and 0.71 of h (the candidates' half range), and 7.2× the record's `err_sum` (§4.3).
3. **The extraction reproduces #1221's training rows.** `extract_tail.py` (unmodified) gives the same 29 non-path columns as `tail_rows.csv` for D 196.0, 206.0 and 216.13125 (3 of 3; all columns, as strings). Its mutation control fires (rc 0 unmutated, rc 1 with +1e-34 on Δ_M32). A second implementation (`t_exact.py`, reads two files, exact decimals) gives the same T as an exact decimal for the 3 training rows and the 3 arrivals.
4. **D1 holds in all three arrivals** (and in 3 training rows re-read): `err_xcheck_M` equals the first pending dDelta of the tail's h13 re-converge, rounded to the 5 significant digits stored (6 of 6 exact), and is not the shift that re-converge produced:

   | D | err_xcheck_M | first pending dDelta (outer 0) | T_M, realized | err_xcheck_M / T_M | err_xcheck_M / err_sum |
   |---|---|---|---|---|---|
   | 187.5 | 4.6592e-20 | +4.65915e-20 | +1.517e-25 | 3.07e5 | 0.9994 |
   | 179.5 | 1.1994e-20 | −1.19935e-20 | +1.351e-25 | 8.88e4 | 0.9968 |
   | 150.0 | 3.3512e-20 | −3.35117e-20 | +1.799e-25 | 1.86e5 | 1.0000 |

   The ratios sit inside #1221's 2.8e3–7.2e5. The first accepted h13 step of the tail moved Δ by 9.8e-22, 9.65e-22 and −2.16e-22, so the pending value is 47, 12 and 155 times that step as well.
5. **Not assessed:** the M 32-only check's own error and its k* stage (as in #1221); no new fit (the frozen predictions are not refitted with the arrivals).

Error bars used: **E** = the ladder fit's estimator, calibrated on planted truths (`hp/i1087/predict.py`, #1221 `E_src`), not a bound; **u** = #1221's `F·max(h, s)` (an estimator: spread over 15 fit choices h and a propagated data error s); **h** = half range of those 15 fits (a spread over fit choices); **err_sum** = the record's own sum of a bound, an estimator and an empirical term, 99.7–100% of it `err_xcheck_M`, a first pending value (§4.3). T itself has no error bar: it is the difference of two stored Δ's, and the miss is read against E, u, h and err_sum. No bar here is a rigorous enclosure.

