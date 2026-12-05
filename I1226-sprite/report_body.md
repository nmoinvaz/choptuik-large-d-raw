## What I did, in order

| time (UTC) | step | output |
|---|---|---|
| 20:44 | read the issue (no comments), AGENTS.md, #1221's REPORT.md and its scripts (`~/out1221`, which the raw repository's `I1221-sprite/` copies equal byte for byte for the five files compared) | `issue1226.json` |
| 20:45 | blobless clone `~/raw1226`; checked out the text files of the three arrivals, D 196.0, 206.0, 216.13125 and `I1221-sprite/` | `provenance.txt` |
| 20:47:02 | pass rules written and hashed, before T of any arrival was computed | `REPORT_rules_v0.md`, `REPORT_rules.sha256` |
| 20:47–20:49 | S0 hash check; S1 extraction (training rows, mutation control, second implementation); S2 selftest and scores of D 187.5 and D 150; controls; S4 | `train.csv`, `arrivals.csv`, `scores/`, `controls/`, `d1_1226.txt` |
| 20:49:10 | D 179.5 arrived on origin (`8a55e9dc`); same steps for it | |
| 20:50 | `scripts/run_all.sh` again in a fresh directory (`~/out1226/rerun`): every output identical to the first run except the files that lacked D 179.5 at the time (`d1_1226.*`, `score_table.*`, `controls/controls.txt`), which are copied from the rerun | `rerun.log` |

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

Freeze before arrival: #1221's predictions were frozen at 18:29:43 UTC. The accepted Δ_M32 line of D 187.5 is 18:35:45 (outer 4; outer 0 and 1 of the same stage, at 18:24:37 and 18:28:06, were intermediate), the D 187.5 tail ended 19:35:40, D 179.5's tail 20:41:56, D 150's M 32 stage 19:16:59 and its tail 20:17:09 (the `utc` of each `direct_s.jsonl`, the last accepted log line of each stage). No M 48 Δ of any arrival existed at the freeze. All six records are kernel commit `d40a9c62`, machine NATHAN-PC, form S, kstar 15, as the training rows of win2. All three `grade.txt` end `failed: none`; each grade's E (5.5906e-17, 1.1897e-16, 2.2654e-15) equals the frozen file's E to 5 digits.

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

The 5% control has no power at D 179.5 and D 150 (5% of |T| is 0.68 and 0.049 of the 0.1 E bar there). Only the sign flip tests those two. At D 150 the bar (2.27e-16) is 100% of |T|, so any prediction within 0.1 E of −2.27e-16 passes: from 0 to −4.5e-16.

### S3: D 150 outside the certified range

#1221 §3.1: the rule failed at D 150 because control (a) (bar divided by 10, planted coverage 0.95, needs < 0.90) does not fire; conditions 2 and 3 held (bar 0.0032 E, real coverage 31/31). Scored by the same rule, as the issue asks: pass, 0.0011 of the bar. This does not certify D 150. What the arrival adds: the prediction was within 0.71 h and 0.033 u of the stored T 46 below the lowest training row (D 196); the 15 candidate fits contain T.

### S4: discrepancy D1 (`d1_1226.txt`, `scripts/d1_1226.py`)

| D | err_xcheck_M | first pending dDelta | rel dev | holds | T_M | first accepted step's Δ move | err_xcheck_M / T_M | / \|T\| | / err_sum | / the step's move |
|---|---|---|---|---|---|---|---|---|---|---|
| 196.0 (ref) | 5.3103e-20 | +5.31032e-20 | 4.4e-6 | yes | +1.440e-25 | +7.223e-22 | 3.69e5 | 3.81e-4 | 0.9995 | 73.5 |
| 206.0 (ref) | 6.4359e-20 | +6.43589e-20 | 1.0e-6 | yes | +1.354e-25 | +7.221e-22 | 4.75e5 | 5.03e-4 | 0.9987 | 89.1 |
| 216.13125 (ref) | 5.3356e-20 | +5.33555e-20 | 8.7e-6 | yes | +1.269e-25 | +4.553e-22 | 4.20e5 | 4.51e-4 | 0.9983 | 117 |
| 179.5 | 1.1994e-20 | −1.19935e-20 | 4.0e-5 | yes | +1.351e-25 | +9.650e-22 | 8.88e4 | 7.37e-5 | 0.9968 | 12.4 |
| 187.5 | 4.6592e-20 | +4.65915e-20 | 1.0e-5 | yes | +1.517e-25 | +9.819e-22 | 3.07e5 | 3.09e-4 | 0.9994 | 47.5 |
| 150.0 | 3.3512e-20 | −3.35117e-20 | 7.8e-6 | yes | +1.799e-25 | −2.162e-22 | 1.86e5 | 1.47e-4 | 1.0000 | 155 |

Rule (§0.6): holds iff |err_xcheck_M − \|first\|| ≤ 5e-5 \|first\|. Stronger: `float(f"{abs(first):.4e}") == err_xcheck_M` in 6 of 6 (five significant digits). Controls: the same test against T_M fails in 6 of 6; err_xcheck_M × 1.001 fails in 6 of 6; the reference rows reproduce #1221's `xcheckM_check.txt` values (5.3103e-20, 6.4359e-20, 5.3356e-20). D1 therefore holds in the three arrivals as it did in #1221's 16 records. Its effect also holds: err_sum is 99.7–100% of this pending value, so it overstates the M-dependence by 9e4 to 3e5 and is no error bar on T (hence miss/err_sum = 7.2 at D 150 and 0.046 at D 187.5, both with a miss that is a small part of the bar).

### Other numbers, for context (post hoc, not registered; `arrivals.csv`, `scores/`)

| D | h15/T | h17 | h19 | h21 | h23 | h25 pending (not taken) | err_tail | err_resid |
|---|---|---|---|---|---|---|---|---|
| 187.5 | 0.99607 | −5.967e-19 | +4.938e-21 | +3.450e-23 | −1.050e-25 | −1.635e-27 | 1.96e-27 | 2.64e-23 |
| 179.5 | 0.99622 | −6.214e-19 | +5.531e-21 | +3.723e-23 | −1.261e-25 | −1.829e-27 | 2.26e-27 | 3.84e-23 |
| 150.0 | 0.99691 | −7.121e-19 | +8.956e-21 | +5.029e-23 | −2.649e-25 | −2.889e-27 | 4.29e-27 | 1.83e-29 |

T includes no h25 step (`per_harmonic.h25.change` is 0.0 in all three; the pending h25 dDelta is 1e-6 to 1e-8 of the miss). h15 is 0.9961–0.9969 of T, continuing #1221's trend (0.9959 at D 196).

If the check had been Δ_M32 + T_pred instead of the full solve, its distance from the ladder fit's C would read 0.1450 E, 0.1233 E, 0.2432 E at D 179.5, 187.5, 150, against the full solves' 0.1449, 0.1232, 0.2431 (C from each `grade.txt`: `direct − C` of −1.7243e-17, −6.8889e-18, −5.5063e-16, five digits).

The three misses are all positive and grow as D leaves the training range: 2.13e-21, 8.68e-21, 2.40e-19 at 8.5, 16.5 and 46 below D 196. A log-log slope of 2.1 between the first two and 3.2 between the last two. Three points, post hoc: no claim beyond "they grow".

## 3. What could not be done

* **No fit with the arrivals.** The task scores the frozen predictions; I did not refit T on 19 rows or test the prediction at D 180 (win2's D 180 walk and chain runs are due 21:55–22:15 UTC, `predicted_times.md`).
* **D 150's M 32 h13 state was chain-started** (`D150.0_chain_rls13`, the walk's seeds being D 255.055, 258.068, 259.8994), unlike the training rows' walks. Its Δ_M32 converged (pending 1.9e-51) and T_M (+1.8e-25) is as the others, so T is defined the same way. I cannot separate a chain effect from a D effect with one point.
* **Not assessed:** the M 32-only check's own error bound, its time and the k* stage (as #1221 §6). The arrivals' stage times are not scored.
* **No independent run of the arrivals**: each stands on its own record and win2's `grade.txt` (`failed: none`); I did not recompute any Δ.
* **Not run:** `real.py`, `tailfit.py` and the rest of #1221's pipeline, which need `~/w1221`, `hp/i1087/predict.py` and 3 more raw folders; the arrivals need none of them.
* `rm` of two stray files in `~/out1226` was refused by the harness; they stay (`clone.log`, `run.log`, an empty `view/`).

## 4. Discrepancies with the notes and the issues

1. **Location.** The issue and #1221 treat D 150 as one of "the solves in `I1177-win2/below216`"; it lives in `I1220-win2/D150.0_chain_rls13`. `extract_tail.py` globs only `I1177-*` and `I1087-*`, so it does not see it. I ran the unmodified script on a copy of the six files under a folder named `I1177-I1220win2/D150.0_chain_rls13` (`view_arr/`); the `folder` column of `arrivals.csv` shows that name. #1221's `tail_rows.csv` and `xcheckM_check.py` take their rows from the same glob: an update of either needs a folder pattern for `I1220-*`.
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

## 0. Pass rules as registered (verbatim from `REPORT_rules_v0.md`, 2026-12-05 20:47:02 UTC)

