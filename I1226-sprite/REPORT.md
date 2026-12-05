# #1226: #1221's frozen tail predictions scored against the arrivals (desk)

Sonnet agent on a sprite, for t5. Nothing committed, pushed or posted; `~/w1226` is unchanged (HEAD `583f1b1b`, clean). Outputs are in `~/out1226` only (no credentials; t5 decides what goes to the raw repository).
Run 2026-12-05 20:44–20:54 UTC (times in the table below marked ≈ were not read from a clock; the freeze, the scores and the arrival of D 179.5 were). Raw-data repository: blobless clone `~/raw1226`, text files only, at `8a55e9dc` (origin HEAD when D 179.5 arrived, 20:49:10 UTC).
Two GitHub API calls (the issue and its comments; the issue has no comments).

## Verdicts

1. **All three arrivals pass the registered rule** (|T − T_pred| < 0.1 E, `compare_arrival.py` rc 0 on each):

   | D | T measured | T_pred | miss = T − T_pred | miss/E | miss/(0.1 E) | pass | raw commit |
   |---|---|---|---|---|---|---|---|
   | 187.5 | −1.506340e-16 | −1.506362e-16 | +2.134e-21 | 3.8e-5 | 3.8e-4 | PASS | `7b01b6e5` |
   | 179.5 | −1.627895e-16 | −1.627982e-16 | +8.683e-21 | 7.3e-5 | 7.3e-4 | PASS | `8a55e9dc` |
   | 150.0 (outside the certified range, S3 in §2) | −2.274092e-16 | −2.276492e-16 | +2.400e-19 | 1.1e-4 | 1.1e-3 | PASS | `1c298e85` (rls13 files `598ee733`) |

   The frozen file checked out (sha256 `74a14e64…ba83`, S0 in §2). Both D that #1221 certified (187.5 and 179.5) pass with a margin of 2600× and 1400× on the 0.1 E bar, and miss by 0.0085 u and 0.016 u (u = #1221's planted-calibrated bar), so the "miss above u" clause of #1221 §4 does not trigger.
2. **D 150 is scored outside the certified range** (#1221 §3.1: control (a) has no power at D 150). Its pass is weak evidence: the trivial predictor T = T(D 196) also passes there (0.039 E), and T = 0 fails by only 0.4% (0.1004 E). At 187.5 and 179.5 both trivial predictors fail (T = T(196): 0.20 E at each). The ×1.05 control on T fires at 187.5 only (as stated in §0.4 before the run); the sign-flip control fires at all three. At D 150 the miss is 0.033 u and 0.71 of h (the candidates' half range), and 7.2× the record's `err_sum` (§4, item 3).
3. **The extraction reproduces #1221's training rows.** `extract_tail.py` (unmodified) gives the same 29 non-path columns as `tail_rows.csv` for D 196.0, 206.0 and 216.13125 (3 of 3; all columns, as strings). Its mutation control fires (rc 0 unmutated, rc 1 with +1e-34 on Δ_M32). A second implementation (`t_exact.py`, reads two files, exact decimals) gives the same T as an exact decimal for the 3 training rows and the 3 arrivals.
4. **D1 holds in all three arrivals** (and in 3 training rows re-read): `err_xcheck_M` equals the first pending dDelta of the tail's h13 re-converge, rounded to the 5 significant digits stored (6 of 6 exact), and is not the shift that re-converge produced:

   | D | err_xcheck_M | first pending dDelta (outer 0) | T_M, realized | err_xcheck_M / T_M | err_xcheck_M / err_sum |
   |---|---|---|---|---|---|
   | 187.5 | 4.6592e-20 | +4.65915e-20 | +1.517e-25 | 3.07e5 | 0.9994 |
   | 179.5 | 1.1994e-20 | −1.19935e-20 | +1.351e-25 | 8.88e4 | 0.9968 |
   | 150.0 | 3.3512e-20 | −3.35117e-20 | +1.799e-25 | 1.86e5 | 1.0000 |

   The ratios sit inside #1221's 2.8e3–7.2e5. The first accepted h13 step of the tail moved Δ by 9.8e-22, 9.65e-22 and −2.16e-22, so the pending value is 47, 12 and 155 times that step as well.
5. **Not assessed:** the M 32-only check's own error and its k* stage (as in #1221); no new fit (the frozen predictions are not refitted with the arrivals).

Error bars used: **E** = the ladder fit's estimator, calibrated on planted truths (`hp/i1087/predict.py`, #1221 `E_src`), not a bound; **u** = #1221's `F·max(h, s)` (an estimator: spread over 15 fit choices h and a propagated data error s); **h** = half range of those 15 fits (a spread over fit choices); **err_sum** = the record's own sum of a bound, an estimator and an empirical term, 99.7–100% of it `err_xcheck_M`, a first pending value (§4, item 3). T itself has no error bar: it is the difference of two stored Δ's, and the miss is read against E, u, h and err_sum. No bar here is a rigorous enclosure.

## What I did, in order

| time (UTC) | step | output |
|---|---|---|
| ≈20:44 | read the issue (no comments), AGENTS.md, #1221's REPORT.md and its scripts (`~/out1221`, whose `predictions_1221.json`, `compare_arrival.py`, `extract_tail.py`, `tail_rows.csv`, `REPORT.md`, `xcheckM_check.py` and `real_1221.json` equal the raw repository's `I1221-sprite/` copies byte for byte) | `issue1226.json` |
| ≈20:45 | blobless clone `~/raw1226`; checked out the text files of the three arrivals, D 196.0, 206.0, 216.13125 and `I1221-sprite/` | `provenance.txt` |
| 20:47:02 | pass rules written and hashed, before T of any arrival was computed | `REPORT_rules_v0.md`, `REPORT_rules.sha256` |
| 20:47–20:49 | S0 hash check; S1 extraction (training rows, mutation control, second implementation); S2 selftest and scores of D 187.5 and D 150; controls; S4 | `train.csv`, `arrivals.csv`, `scores/`, `controls/`, `d1_1226.txt` |
| 20:49:10 | D 179.5 arrived on origin (`8a55e9dc`); same steps for it | |
| ≈20:50 | `scripts/run_all.sh` again in a fresh directory (`~/out1226/rerun`): every output identical to the first run except the files that lacked D 179.5 at the time (`d1_1226.*`, `score_table.*`, `controls/controls.txt`), which are copied from the rerun | `rerun.log` |

At most 1 process at a time, all under `nice -n 10`, each under 10 s. No hp build, no solve.

## 1. Inputs and provenance

All files read at origin `8a55e9dc`; the commit is the last one that touched the file (`git log -1 -- file`), blob ids in `provenance.txt`.

| record | folder in the raw repository | files used | last-touch commit |
|---|---|---|---|
| D 187.5 | `I1177-win2/below216/D187.5/` | `record.jsonl`, `grade.txt`, `rls13/{release_ls,direct_s}.jsonl`, `tail/{release_ls,direct_s}.jsonl` | `7b01b6e5` (2026-12-05 19:45:17 UTC) |
| D 179.5 | `I1177-win2/below216/D179.5/` | the same six | `8a55e9dc` (20:49:10 UTC) |
| D 150 | `I1220-win2/D150.0_chain_rls13/` | the same six | `rls13/*`: `598ee733` (19:17:34 UTC); `record.jsonl`, `grade.txt`, `tail/*`: `1c298e85` (20:19:36 UTC) |
| frozen file, scripts | `I1221-sprite/{predictions_1221.json,compare_arrival.py,extract_tail.py,tail_rows.csv,extract_mutation_control.sh,xcheckM_check.py,real_1221.json}` | | `dd006547` |
| training rows | `I1177-win2/below216/D196.0` (`eb3f72f0`), `.../D206.0` (`b7e7f704`), `I1177-mm5/below250/D216.13125` (`748fc0b8`) | | |

Freeze before arrival: #1221's predictions were frozen at 18:29:43 UTC. The accepted Δ_M32 line of D 187.5 is 18:35:45 (outer 4; outer 0 and 1 of the same stage, at 18:24:37 and 18:28:06, were intermediate), the D 187.5 tail ended 19:35:40, D 179.5's tail 20:41:56, D 150's M 32 stage 19:16:59 and its tail 20:17:09 (the `utc` of each `direct_s.jsonl`, the last accepted log line of each stage). No M 48 Δ of any arrival existed at the freeze. The three arrivals carry kernel commit `d40a9c62`, machine NATHAN-PC (win2), form S and kstar 15 in their records, as D 196 and D 206. All three `grade.txt` end `failed: none`; each grade's E (5.5906e-17, 1.1897e-16, 2.2654e-15) equals the frozen file's E to 5 digits.

## 2. Tables

### S0 and S1: the frozen file and the extraction (`scripts/run_all.sh` → `rerun.log`)

| check | result |
|---|---|
| sha256 of `I1221-sprite/predictions_1221.json` at `dd006547` (`git cat-file -p dd006547:... \| sha256sum`) and of the file on disk | `74a14e64fe47e2914a701255b5e8659244c311a465c2521ed4ef02784392ba83`, equal to the issue's, #1221 REPORT.md §4 and its `.sha256` file |
| `extract_tail.py` on D 196.0, 206.0, 216.13125 (`train.csv`) against `tail_rows.csv` | rc 0; 0 of 29 columns differ in 3 of 3 rows (T −1.394174e-16, −1.280586e-16, −1.182009e-16) |
| `extract_mutation_control.sh` (`extract_mutation_control.txt`) | unmutated rc 0, mutated rc 1 |
| `extract_tail.py` on the three arrivals (`arrivals.csv`) | rc 0; parts-versus-string ≤ 3.7e-40 and last-versus-record 0.0 (bar 1e-39) |
| `t_exact.py` (second implementation) against `T_exact` of `extract_tail.py`, 6 records | all 6 equal as exact decimals (45 places; T has no digit beyond them) |

The two implementations share the stored files and the definition of T (§0.1). They share no code.

### S2: scores (`compare_arrival.py predictions_1221.json RECORD_DIR KEY`, `scores/score_*.json`, `score_table.md`)

| D | T measured | T_pred | miss = T − T_pred | miss/E | miss/(0.1 E) | pass | miss/u | miss/err_sum | raw commit |
|---|---|---|---|---|---|---|---|---|---|
| 179.5 | −1.627895e-16 | −1.627982e-16 | +8.683e-21 | 7.298e-5 | 7.298e-4 | PASS | 0.0162 | 0.722 | `8a55e9dc` |
| 187.5 | −1.506340e-16 | −1.506362e-16 | +2.134e-21 | 3.816e-5 | 3.816e-4 | PASS | 0.0085 | 0.0458 | `7b01b6e5` |
| 150.0 (outside the certified range) | −2.274092e-16 | −2.276492e-16 | +2.400e-19 | 1.060e-4 | 1.060e-3 | PASS | 0.0328 | 7.16 | `1c298e85` |

| D | E | 0.1 E | u | err_sum | miss/\|T\| | 0.1 E/\|T\| the check needs | T = 0: miss/E | T = T(196): miss/E | miss/h | T in the 15 candidates' range | T in the data-subset spread |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 179.5 | 1.1897e-16 | 1.190e-17 | 5.349e-19 | 1.203e-20 | 5.33e-5 | 7.31e-2 | 1.3683 (fail) | 0.1965 (fail) | 0.292 | yes | no |
| 187.5 | 5.5906e-17 | 5.591e-18 | 2.504e-19 | 4.662e-20 | 1.42e-5 | 3.71e-2 | 2.6944 (fail) | 0.2006 (fail) | 0.146 | yes | no |
| 150.0 | 2.2654e-15 | 2.265e-16 | 7.312e-18 | 3.351e-20 | 1.06e-3 | 9.96e-1 | 0.1004 (fail) | 0.0388 (pass) | 0.710 | yes | no |

E, u, h come from the frozen file; T(196) = −1.394174e-16 from `tail_rows.csv`. "In the data-subset spread" is `compare_arrival.py`'s flag: the spread is the range of T_pred over fits on rows D ≥ D_c (D_c 196 to 253). Its upper end is the all-rows prediction itself at 179.5 and 150 (so a positive miss is outside by construction), and at 187.5 T lies 6.7e-24 above it. The spread is not a bound (§0.7).

Selftest (`selftest.txt`): rc 0, `selftest PASS`: the true D 196.0 record passes (miss 6.0e-4 of 0.1 E), the ×1.05 copy fails (2.74 of 0.1 E).

### Controls (`controls/controls.txt`; mutated copies of the frozen file in `controls/`, the frozen file untouched)

| control | D 187.5 | D 179.5 | D 150 | as stated in §0.4 before the run |
|---|---|---|---|---|
| unmutated: miss/(0.1 E) | 0.0004 pass | 0.0007 pass | 0.0011 pass | |
| (c1) T × 1.05 (`--scale=1.05`) | 1.35 **fails** | 0.68 passes | 0.049 passes | fires at 187.5 only: confirmed |
| (c1') T_pred × 1.05 (copy of the file) | 1.35 **fails** | 0.68 passes | 0.051 passes | same |
| (c2) sign of T_pred flipped | 53.9 **fails** | 27.4 **fails** | 2.01 **fails** | fires at all three: confirmed |

The 5% control has no power at D 179.5 and D 150 (5% of |T| is 0.68 and 0.049 of the 0.1 E bar there). Only the sign flip tests those two. At D 150 the bar (2.27e-16) is 99.6% of |T|, so any T_pred between −9e-19 and −4.5e-16 passes.

### S3: D 150 outside the certified range

#1221 §3.1: the rule failed at D 150 because control (a) (bar divided by 10, planted coverage 0.95, needs < 0.90) does not fire; conditions 2 and 3 held (bar 0.0032 E, real coverage 31/31). Scored by the same rule, as the issue asks: pass, 0.0011 of the bar. This does not certify D 150. What the arrival adds: the prediction was within 0.71 h and 0.033 u of the measured T 46 below the lowest training row (D 196); the 15 candidate fits contain T.

### S4: discrepancy D1 (`d1_1226.txt`, `scripts/d1_1226.py`)

| D | err_xcheck_M | first pending dDelta | rel dev | holds | T_M | first accepted step's Δ move | err_xcheck_M / T_M | / \|T\| | / err_sum | / the step's move |
|---|---|---|---|---|---|---|---|---|---|---|
| 196.0 (ref) | 5.3103e-20 | +5.31032e-20 | 4.4e-6 | yes | +1.440e-25 | +7.223e-22 | 3.69e5 | 3.81e-4 | 0.9995 | 73.5 |
| 206.0 (ref) | 6.4359e-20 | +6.43589e-20 | 1.0e-6 | yes | +1.354e-25 | +7.221e-22 | 4.75e5 | 5.03e-4 | 0.9987 | 89.1 |
| 216.13125 (ref) | 5.3356e-20 | +5.33555e-20 | 8.7e-6 | yes | +1.269e-25 | +4.553e-22 | 4.20e5 | 4.51e-4 | 0.9983 | 117 |
| 179.5 | 1.1994e-20 | −1.19935e-20 | 4.0e-5 | yes | +1.351e-25 | +9.650e-22 | 8.88e4 | 7.37e-5 | 0.9968 | 12.4 |
| 187.5 | 4.6592e-20 | +4.65915e-20 | 1.0e-5 | yes | +1.517e-25 | +9.819e-22 | 3.07e5 | 3.09e-4 | 0.9994 | 47.5 |
| 150.0 | 3.3512e-20 | −3.35117e-20 | 7.8e-6 | yes | +1.799e-25 | −2.162e-22 | 1.86e5 | 1.47e-4 | 1.0000 | 155 |

Rule (§0.6): holds iff |err_xcheck_M − \|first\|| ≤ 5e-5 \|first\|. Stronger: `float(f"{abs(first):.4e}") == err_xcheck_M` in 6 of 6 (five significant digits). Controls: the same test against T_M fails in 6 of 6; err_xcheck_M × 1.001 fails in 6 of 6; the reference rows reproduce #1221's `xcheckM_check.txt` values (5.3103e-20, 6.4359e-20, 5.3356e-20). D1 therefore holds in the three arrivals as it did in #1221's 16 records. Its effect also holds: err_sum is 99.7–100% of this pending value and exceeds the realized M 32 → M 48 step by 9e4 to 3e5, so it follows the size and sign of one first step and is no error bar on T. miss/err_sum runs from 0.046 to 7.2 while miss/E stays under 1.1e-4.

### Other numbers, for context (post hoc, not registered; `arrivals.csv`, `scores/`)

| D | h15/T | h17 | h19 | h21 | h23 | h25 pending (not taken) | err_tail | err_resid |
|---|---|---|---|---|---|---|---|---|
| 187.5 | 0.99607 | −5.967e-19 | +4.938e-21 | +3.450e-23 | −1.050e-25 | −1.635e-27 | 1.96e-27 | 2.64e-23 |
| 179.5 | 0.99622 | −6.214e-19 | +5.531e-21 | +3.723e-23 | −1.261e-25 | −1.829e-27 | 2.26e-27 | 3.84e-23 |
| 150.0 | 0.99691 | −7.121e-19 | +8.956e-21 | +5.029e-23 | −2.649e-25 | −2.889e-27 | 4.29e-27 | 1.83e-29 |

T includes no h25 step (`per_harmonic.h25.change` is 0.0 in all three; the pending h25 dDelta is 1e-8 to 8e-7 of the miss). h15 is 0.9961–0.9969 of T, continuing #1221's trend (0.9959 at D 196).

If the check had been Δ_M32 + T_pred instead of the full solve, its distance from the ladder fit's C would read 0.1450 E, 0.1233 E, 0.2432 E at D 179.5, 187.5, 150, against the full solves' 0.1449, 0.1232, 0.2431 (C from each `grade.txt`: `direct − C` of −1.7243e-17, −6.8889e-18, −5.5063e-16, five digits).

The three misses are all positive and grow as D leaves the training range: 2.13e-21, 8.68e-21, 2.40e-19 at 8.5, 16.5 and 46 below D 196. A log-log slope of 2.1 between the first two and 3.2 between the last two. Three points, post hoc: no claim beyond "they grow".

## 3. What could not be done

* **No fit with the arrivals.** The task scores the frozen predictions; I did not refit T on 19 rows or test the prediction at D 180 (win2's D 180 walk and chain runs are due 21:55–22:15 UTC, `predicted_times.md`).
* **D 150's M 32 h13 state was chain-started** (`D150.0_chain_rls13`, the walk's seeds being D 255.055, 258.068, 259.8994), unlike the training rows' walks. Its Δ_M32 converged (pending 1.9e-51) and T_M (+1.8e-25) is as the others, so T is defined the same way. I cannot separate a chain effect from a D effect with one point.
* **Not assessed:** the M 32-only check's own error bound, its time and the k* stage (as #1221 §6). The arrivals' stage times are not scored.
* **No independent run of the arrivals**: each stands on its own record and win2's `grade.txt` (`failed: none`); I did not recompute any Δ.
* **Not rerun:** #1221's prediction side (`real.py`, `tailfit.py`, `controls.py`, `predict.py`). Only the arrival side was scored, against the frozen file.
* I tried to remove `clone.log` (mine), `run.log` (there before I started, not mine; that attempt was a mistake) and an empty `view/` from `~/out1226`; the harness refused and nothing was removed. They stay.

## 4. Discrepancies with the notes and the issues

1. **Location (a note, as the issue says).** D 150 lives in `I1220-win2/D150.0_chain_rls13`, not under `I1177-*`. `extract_tail.py` globs only `I1177-*` and `I1087-*`, so it does not see it. I ran the unmodified script on a copy of the six files under a folder named `I1177-I1220win2/D150.0_chain_rls13` (`view_arr/`); the `folder` column of `arrivals.csv` shows that name. #1221's `tail_rows.csv` takes its rows from the same glob, and `xcheckM_check.py` reads its folders from `tail_rows.csv`: adding D 150 to either needs a folder pattern for `I1220-*`.
2. **Time.** The issue expected D 179.5's grade at about 21:00 UTC; it was on origin at 20:49:10 UTC (`8a55e9dc`; the record, with the `grade.txt`, in that one commit). Commit `c909be07` (20:48:17) had only the timing note, with no record.
3. **err_sum against the miss.** #1221 §3.2 found z_σ = miss/err_sum ≤ 0.066 for every stored row and read it as "no stored solve can see the miss at its own error". At D 150 the miss is 7.2 × its record's err_sum (3.35e-20); at D 179.5 it is 0.72 ×. Not a contradiction of any rule (err_sum is not T's error, D1), but #1221's sentence about z_σ is a statement about stored rows D ≥ 196 only.
4. **D 179.5's M 32 stage.** The last `rls13` line is outer 3 with pending −2.33e-26 (not accepted); the Δ_M32 used is outer 2 (accepted, pending 6.1e-26). D 187.5's last pending is 1.6e-28 and D 150's 1.9e-51; all training rows converged below 1e-27. The uncertainty is 2e-9 of 0.1 E and 1e-5 of the miss: not material, noted because the "converged" language of `grade.txt` does not cover it.
5. **Heading of §0.** `REPORT_rules_v0.md` says "written 2026-12-05 20:5x UTC"; the clock at the freeze was 20:47:02 (`rules_frozen_time.txt`). The sha256 stands, so the file is not edited.
6. **No discrepancy** in the frozen numbers: T_pred, E, h, u of `predictions_1221.json` equal the issue's three T_pred; `real_1221.json`, `compare_arrival.py` and `extract_tail.py` in `~/out1221` equal the raw repository's copies.

### 0.9 Changes to the rules after 20:47:02 UTC

No rule was changed. Added after the scores, not registered: the miss/h and "T in the 15 candidates' range" columns; the 5-significant-digit equality in S4; the C-distance of the predicted check; the h15 table; the miss-growth note; (c1') the ×1.05 of T_pred on a copy of the frozen file. D 179.5 was added when it arrived, under rule §0.2.

## 5. Files and commands

All from `~/out1226`; `python3` = `~/venv/bin/python -I`; scripts are copies of #1221's (sha256 in `scripts/SHA256`) and mine (`t_exact.py`, `d1_1226.py`, `score_table.py`, `run_all.sh`). `bash scripts/run_all.sh ~/raw1226 ~/out1226/rerun` reruns every step below.

| number | file | command |
|---|---|---|
| frozen-file hash | `rerun.log` | `sha256sum scripts/predictions_1221.json`; `git -C ~/raw1226 cat-file -p dd006547:I1221-sprite/predictions_1221.json \| sha256sum` |
| T of the training rows, the arrivals | `train.csv`, `arrivals.csv`, `*_split.txt` | `python3 scripts/extract_tail.py view_train train.csv train_split.txt`; `python3 scripts/extract_tail.py view_arr arrivals.csv arrivals_split.txt` |
| extraction mutation control | `extract_mutation_control.txt` | `bash scripts/extract_mutation_control.sh ~/raw1226` |
| second implementation of T | `t_exact_train.json`, `t_exact_arr.json` | `python3 scripts/t_exact.py OUT.json RECORD_DIR...` |
| selftest | `selftest.txt` | `python3 scripts/compare_arrival.py --selftest ~/raw1226` |
| scores, ×1.05 of T | `scores/score_{179.5,187.5,150}[_x105].json` | `python3 scripts/compare_arrival.py scripts/predictions_1221.json RECORD_DIR KEY [--scale=1.05]` |
| controls on the file's copies | `controls/` | `compare_arrival.py controls/predictions_{signflip,x105}.json RECORD_DIR KEY` |
| tables | `score_table.md`, `score_table.json` | `python3 scripts/score_table.py scripts/predictions_1221.json ~/raw1226/I1221-sprite/tail_rows.csv score_table.md SCORE.json:COMMIT ...` |
| D1 | `d1_1226.txt`, `d1_1226.json` | `python3 scripts/d1_1226.py d1_1226.json RECORD_DIR...` |
| raw commits, blobs | `provenance.txt` | `git -C ~/raw1226 log -1 --format=%h -- FILE`; `git rev-parse --short=12 HEAD:FILE` |
| rules as registered | `REPORT_rules_v0.md`, `REPORT_rules.sha256` | `sha256sum REPORT_rules_v0.md` (`5ffebe05…ff6fe`, 20:47:02 UTC) |

```
~/out1226
├── REPORT.md  REPORT_rules_v0.md  REPORT_rules.sha256  rules_frozen_time.txt  provenance.txt
├── scripts/   (#1221's five scripts and files, t_exact.py, d1_1226.py, score_table.py, run_all.sh, SHA256)
├── view_train/  view_arr/   (copies of the six files of each record; view_arr's D 150 sits under a made-up folder name)
├── train.csv  arrivals.csv  t_exact_*.json  selftest.txt  extract_mutation_control.txt
├── scores/  controls/  score_table.{md,json}  d1_1226.{txt,json}
└── rerun/  rerun.log   (the whole pipeline again in a fresh directory)
```

## Appendix: §0, the pass rules as registered (verbatim from `REPORT_rules_v0.md`, 2026-12-05 20:47:02 UTC)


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
