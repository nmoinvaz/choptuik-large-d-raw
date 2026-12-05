dh370, `wip/i1185-stages` at `aba8acbc` (2 commits on main `0f24c713`). Order from t5: run the 11 stage entries that saw no calls with their stored work removed, then move `ladder_fit_band` from `--full` into CHECKS. Raw: `I1185d-dh370` of choptuik-large-d-raw, 693576b4d.

### 1. The 11 stage entries (`dc6cd559`)

The 11 runs (plants K19-22, real K20-22, recomplete K19-22) ran under the audit in a scratch copy with their stored work removed (K19 plants with all 51 plant records dropped). All exit 0, 2378 s in total (priced 1952 s; K19 plants alone took 1013 s). Each run's calls equal the registry's.

| prediction, written before the runs (`predictions.md`) | measured |
|---|---|
| none of the 11 makes a float64 fit call | held: 0 fit calls. plants and real make 552 / 36, 39, 42 `scipy.optimize.minimize` calls at `entire_cert.py:179` (tolerance site), recomplete 22 audited `np.sqrt` calls at `planted_post.py:78` |
| no verdict moves | held: verdict, verdict_result, status and tol_verdict counts identical (OK 2086, TRANSCRIPTION 294, NOT RUN 123) |
| 740 rows become complete, when the stage list is their only gap | 705 of 740. The 35 `k19_converge_nodes` rows stay partial (`amp_flint_par.py` has no run). The coverage simulated from the builder before the runs equals the rebuild on all 2503 rows |
| some "audited, no float64 call" rows become "audited" | missed: 0 status moves. All 740 rows were already "audited" from other stages' calls |

| | before | after |
|---|---|---|
| coverage complete / partial | 1248 / 845 | 1953 / 140 |
| rows with `stages_no_calls` | 740 | 0 |
| rows whose err / cond / func / where moved | | 189 (all `k22_stages`) |
| rows whose `calls_audited` rose | | 740 |

- The 189 rows: worst call `np.log10` at `planted_k22.py:stage_project` (err 7.39e-17, cond 0.25) becomes `np.sqrt` at `planted_post.py:refit_scan` (err 7.45e-17, cond 0.5). The smallest margin among the 740 rows goes 1.35e6 to 1.34e6.
- `calls_audited` rose in `k19_converge_nodes` (35 rows), `k19_real` (31), `k19_stages` (107) from 116 to 138; in `k20_stages`, `k21_stages`, `k22_stages` (166, 180, 189 rows) from 48 to 70; in `selection_range` (32) from 260 to 348.
- No row had a stage left to run but the 35 `k19_converge_nodes` rows, whose other producer `amp_flint_par.py` has no run.
- A rebuild at `0f24c713` with no change differs from main's tables on 3 lines: two `delta_table_size` labels (byte counts of two Delta tables) and `full_solves` quoted 26 to 32. Main's own edits since its tables were built did that, not the stage runs. `dc6cd559` carries them.

### 2. `ladder_fit_band` in CHECKS (`aba8acbc`)

`@check` added, the `--full` group `full_ladder_band` removed, the MUTATIONS entry kept. Inventory entry: kind S, producers `hp/i1087/predict.py`, `hp/i1087/ladder_band.py`, `hp/export_delta_all.py` (win2's note, section 5). Producer runs under the audit (specs timeout 3600 / 1800): `predict.py` on the 143 targets, 148 s (205 s unaudited), then `ladder_band.py`, 0 s. Both outputs equal `hp/data/ladder_fit_band.csv` byte for byte, so the runs are valid.

| | value |
|---|---|
| items, checks in `check_numbers.py` | 2507 to 2536, all pass (56 s) |
| `--selftest` | 2536 of 2536 shifts rejected, 18 of 18 input mutations rejected (17 before) |
| rows in the table | 2503 to 2532 |
| the 29 new rows | audited, verdict OK, coverage partial |
| worst err (by `err`) | 4.0e-16 at cond 1, `@` at `hp/ladder_fit.py:real_recs` |
| smallest margin | 1.2e13 (`direct - fit at D 259.899`) |
| largest `err_result` in the two runs | 2.35e-13 at cond 6.35e3, `@` at `predict.py:121` (`planted`); at that err the smallest margin is 2.1e10 |
| other rows | the 2503 rows are identical to `dc6cd559`'s |

- The builder ranks a check's sites by `err`, so the rows quote 4.0e-16 with its own `err_result` 4.0e-16. The 2.35e-13 site is not the row's worst by that ranking; even at that error the margin is far above the bar (10).
- Coverage is partial because `hp/export_delta_all.py` has no valid run (the Windows run stopped at `FileNotFoundError` on a raw folder; the registry says a full raw checkout does not fit on the disk). dh370 has 1.9 TB free, so a full checkout of the raw-data repository there would give it a run, which would make the 29 rows complete. Not done.
- `float64_audit_fresh` fails while the table lacks the 29 rows (computed -29, quoted 0), as intended; it passes in `aba8acbc`.

### Checks

`check_numbers.py` 2536 of 2536; `--selftest` as above; `float64_audit_table.py --selftest` PASS and its nine mutations (`margin`, `exclude`, `pool`, `notrun`, `transcription`, `resolved`, `stages`, `inventory`, `anchors`) each FAIL as they must; `float64_audit_anchors.py --selftest` PASS; `check_la_sites.py` 0 left. A second rebuild with a fresh pilot reproduces both CSVs byte for byte (`rebuild/rb6b.log`).
