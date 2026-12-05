# I1177-dh370-audit: float64 audit tables rebuilt on win2's wip/i1177-fit216 (ab71d62d) with the band's eighth predict run

Machine: dh370 (dh370-fedora, i7-8700, 6 cores / 12 threads, Fedora 45). Issues:
https://github.com/nmoinvaz/choptuik-large-d/issues/1177 and https://github.com/nmoinvaz/choptuik-large-d/issues/1185
(order from t5, 2026-12-05). Branch `wip/i1177-fit216-audit`: win2's 5 commits of `wip/i1177-fit216` (`ab71d62d`) and
`e1d9559c` (the two audit CSVs rebuilt). Win2's eighth `predict.py` run (36 targets, D 216.13125 to 245.1366177558899,
`--shift_record=250`; its raw is `I1177-win2/step3/item8`, 420114bab) was not under the audit, so `ladder_fit_band` had 83 audit rows
for 101 items. The pinned raw tree is `bash hp/pinned_raw.sh <raw clone> <dest>` at raw origin/main `65491a9b8` (a4f16c63 with 16 overlays).

| folder | what |
|---|---|
| `runs/` | the audit runs behind the tables: the runs of I1177r-dh370 with six rerun at the branch head; `specs.txt` has every spec line, `runs.txt` the reruns (second batch), `runs_first_batch.txt` the first batch (below), `rerun_log.txt` is the `rerun.txt` of the earlier orders (renamed: `RERUN.txt` is win2's, and the raw repository takes no two names that differ only by case), `runs_1177r.txt` the reruns of the earlier order |
| `replaced/` | the old files of the runs of I1177r-dh370 that this order replaced: `raw_ladder_band`, `raw_export_delta_all`, `track_c_real`, `track_c_fold_run`, `chain_front_fits` |
| `replaced_wrongD/` | a first run of `raw_ladder_predict8`, `raw_ladder_band`, `raw_export_delta_all` and `chain_front_fits` whose targets were the rounded `D` column of win2's `d216_246.csv` (239.0257812 for 239.02578125, ten rows); `raw_ladder_band.csv` of it differed from the committed `hp/data/ladder_fit_band.csv` in 10 rows, so the four runs were redone with the `D_str` column. `track_c_real` and `track_c_fold_run` of the first batch do not read the targets and stay in `runs/` |
| `pilot/` | `check_numbers.py` under the audit at `ab71d62d` (215 s; 2596 of 2608, the 10 README and paper lines and the 2 audit-freshness lines fail) |
| `rebuild/rb1/` | `items.json` (2604 items of 118 checks) and the two rebuilt CSVs as committed |
| `checks/` | the gates, each with its exit and seconds (below) |
| `scripts/` | `run_all.sh` (first batch), `run_redo.sh` (the four redone), `run_prod2.sh` (a spec line under float64_audit.py), `run_pilot.sh`, `rebuild2.sh` (items and build), `run_checks.sh` (gates) |
| `readme_fit216.diff` | win2's README and paper diff (`I1177-win2/step3/readme_fit216.diff`), applied on a scratch worktree for the gates |

Table at `e1d9559c`: 2604 rows (2586 before), verdict OK / TRANSCRIPTION / NOT RUN 2276 / 294 / 34, 0 BAD, 0 WATCH. Moved besides the 18 new
`ladder_fit_band` rows (101 items): the `runs` and `calls_audited` of 79 `ladder_fit_band` rows (the eighth run joins them), the margin and quoted
of 2 `full_solves` and 2 `ladder_fit_band` rows, and the seconds of `chain_front_fits`, `raw_export_delta_all`, `track_c_real`, `track_c_fold_run`
in the runs table. The eighth run: exit 0 after 95 s under the audit, 11 sites, 2763 calls audited, worst err 3.99e-16 at cond 1.0
(`hp/ladder_fit.py:real_recs`), as runs 1 to 7. Its output `raw_ladder_band.csv` equals the committed `hp/data/ladder_fit_band.csv` byte for byte.

Gates (`checks/`), on a scratch worktree at `e1d9559c` with win2's README and paper diff applied:

| gate | result |
|---|---|
| `check_numbers.py` | 2608 of 2608, exit 0 (101 s) |
| `check_numbers.py --full` | 2637 of 2637, exit 0 (604 s) |
| `check_numbers.py --selftest` | exit 0, 18 of 18 input mutations rejected (180 s) |
| `float64_audit_table.py --selftest` | PASS |
| `export_delta_all.py <raw> --verify` | 2541 of 2541 rows equal their sources |
| `check_numbers_branch_alone.log` | the branch without the diff: 2598 of 2608, the 10 failures are README and paper text lines; `float64_audit_fresh` 4 of 4 |
