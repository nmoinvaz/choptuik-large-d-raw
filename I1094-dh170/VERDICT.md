# I1094-dh170 verdict: the sprite's #1094 report against a rerun

Reviewed: `origin/wip/i1094-sprite` af470138 (commit 1 of 3 on origin/main 3b0f778e); report = #1094 comment 7392815205.
The sprite's commits 2 and 3 were not available (the patch is with t5 only), so the reviewer wrote them from the report's
description: branch `wip/i1094-review`, worktree `~/Source/choptuik-1094rev`, now four commits on 3b0f778e (origin/main
did not move, no rebase, no conflict):

| commit | subject |
|---|---|
| af470138 | export_lowD: write gamma on the tau-mapped grid to its own table (#1094) (the sprite's, unchanged) |
| 9f7f28a8 | make_all_values: add gamma on the tau-mapped grid (#1094) (redone) |
| 12acadda | Check the tau-mapped gamma table in the master checks (#1094) (redone) |
| aa2c3e6d | export_lowD: store the tau gamma table with its writer's line endings (new, one difference below) |

Rerun on dh170, 2026-12-03 22:38 to 22:45 UTC, `~/Source/choptuik-large-d/.venv`, `nice -n 10`, raw tree
`~/Source/raw-i1162` (choptuik-large-d-raw at eee28f29; the folders the table reads, I1078-win2, I1078-dh370 and
I1072-dh370, are identical to e095a329). Logs: `logs/NN_*.log` with `.rc`; commands in `logs/commands.txt`.

## Figures

| # | check | report | rerun | verdict |
|---|---|---|---|---|
| 1 | `export_lowD.py --raw RAW` | exit 0; `delta_dd_lowD.csv` byte for byte; `gamma_tau_lowD.csv` the same from two raw mirrors | exit 0; `delta_dd_lowD.csv` byte-identical; `gamma_tau_lowD.csv` equal cell by cell but not byte for byte: af470138 stores LF, the writer writes CRLF (4 of 4 lines differ, md5 of the LF file 40721fd7) | BAD (line endings; D1) |
| 2 | `export_lowD.py --verify` | exit 0, 45 of 45 cells | exit 0, 45 of 45 | OK |
| 3 | `--verify --mutate=tau_gamma` | exit 1, 44 of 45 | exit 1, 44 of 45 (M' 160 gamma 0.1579347411232502 against 0.1579347401232502) | OK |
| 4 | `--mutate=signchanges` | exit 1, "2 sign changes in the first bracket, not 1" | exit 1, same text | OK |
| 5 | `export_lowD_tau_check.py` | exit 0, PASS | exit 0, PASS; matched M' 96 0.15793476925904296 and M' 128 0.1579347405150509 against #1072's unmatched 0.19451970603534682 and 0.19452215190758035 (+3.6585e-02, +3.6587e-02); d ln gamma / d ln(D-3) 0.2900, 0.2992, 0.1282 | OK |
| 6 | its 7 `--mutate` (nosign nopass noF nopivot nogamma link rootcheck) | exit 1 each, each fails on its planted case | exit 1 each; each shows exactly two WRONG lines, the two planted cases of its test and no other | OK |
| 7 | `make_all_values.py` | three rows, err = change from the next lower M', err_kind `dM'` | rebuilt `all_values.csv` equals the committed one byte for byte (CRLF kept; md5 0fa17e20), 2885 rows, 3 added; with gamma(160) + 1e-9 in the table the rebuild differs at the M' 160 row only | OK (redone) |
| 8 | `export_delta_all.py RAW --verify`, branch and main code | 221 DIFFERS each, the same | 221 and 221, the DIFFERS lines identical (diff empty), 2318 of 2539 rows; branch adds "45 of 45 cells of gamma_tau_lowD.csv equal theirs" | OK |
| 9 | `--verify --mutate=tau_gamma` on the master | 44 of 45 | 44 of 45, exit 1, 222 DIFFERS (221 and the control's) | OK |
| 10 | `--lam_screen`, branch and main code | 261 of 262, D 242.5664 off by +2.50e-10, identical | 261 of 262, +2.50e-10 at D 242.5664; the two outputs identical (diff empty) | OK |
| 11 | `check_numbers.py --selftest` | not run in full (no `hpkernel`); subset 2348 of 2348 (2343 and 5) | full run with `hopf_law`: branch exit 0, 2369 of 2369 pass and 2369 of 2369 reject a one-unit shift; main 2364 of 2364 both ways; the difference is the 5 new items | OK (new: the full run) |
| 12 | `gamma_tau_3044` alone | 5 of 5; shifted values 5 of 5 rejected; gamma(160) + 1e-9: 1 of 5 | 5 of 5; shift 5 of 5 rejected (selftest); mutated 1 of 5 (only the M' 96 to 128 change passes) | OK (items written from the report's description) |
| 13 | `update_delta.py RAW` | exit 1 (176 s), only `--lam_screen`; `--verify` 45 of 45; `tau_gamma` control 44 of 45; tau tables unchanged | exit 1, 22:41 to 22:43 UTC; one FAIL line, `--lam_screen`; `--verify` exit 0, 2458 of 2458 rows, 45 of 45; `--mutate=tau_gamma` exit 1, 44 of 45; six kinds skipped for no rows (chain, fits, fits_table, qd_neighbours, one_sided, weak_pivot); `delta_qd`, `delta_dd_lowD`, `gamma_tau_lowD` and `delta_dd` byte-identical afterwards | OK |
| 14 | the other tables `update_delta.py` rewrites (finding 10) | `delta_all`, `delta_fits`, `delta_series`, `delta_published_compare`; `delta_all` 2539 to 2458, 212 gone | the same four; `delta_all` 2539 to 2458 (131 new, 66 changed, 212 gone), `delta_fits` 220 to 207, `delta_series` 170 to 85; diff saved (`logs/update_delta_drift_of_other_tables.diff`, 240 KB), files restored, nothing committed | OK |
| 15 | finding 12: the tau rows count as one | 3 rows counted as 1 | `gamma_tau_lowD.csv: 1 -> 1 rows` | OK |
| 16 | `numbers_diff.py` | not run | exit 0 on branch and on main, identical output: 3472 paper numbers, 0 differ | OK (new) |
| 17 | findings 1, 2, 5: gamma = 1/lambda, one sign change, F link (jq on the raw records, no code shared with `export_lowD.py`) | gamma(M' 160) 0.1579347401232502, M' 128 0.1579347405150509, M' 96 0.15793476925904296 | 1/lambda equals gamma to the last digit at all three; M' 96 and 128 each change sign once on the sorted lambda list (6.331727995619636 to 6.3317279956246395; 6.331729147988891 to 6.331729147993894); M' 160 record n_signchanges 1, `root_check.txt` PASS; the table's lambda is the bracket's upper end, width 5.0e-12, gamma uncertain by 1.2e-13 (about 3000 times below the 3.9e-10 quoted as the error) | OK |
| 18 | findings 3, 7, 8 | gamma blank at D 3.044375 in the tables; none below D 3.5; `hp/mode_matched*.py` not on main (branches 7c6177e1, 2d476f48) | blank on main's `delta_dd_lowD.csv` and no row in `all_values.csv`; first gamma at D 3.5; no `mode_matched` file on main, both branch heads exist | OK |

Added after the criteria were written: rows 16 to 18, and D1 below (found by row 1).

## What differs

| # | item | report | rerun |
|---|---|---|---|
| D1 | line endings of `gamma_tau_lowD.csv` | "unchanged" on a rebuild | the committed file has LF, the writer writes CRLF like every other data table, so a rebuild shows as a 4-line diff though no cell changes. Fixed by a separate commit aa2c3e6d (the 4th, droppable or squashable into af470138); not folded into af470138 so that commit 1 stays the sprite's |
| D2 | commits 2 and 3 | a patch that did not apply | rewritten from the report's description, so rows 7 to 15 test my redo against the report's numbers, not the sprite's patch line by line. The `gamma_tau_3044` items match in count and in outcome, and the row text of `all_values.csv` (params, method, source strings) is mine |
| D3 | `check_numbers.py --selftest` | needs the kernel, run without `hopf_law` | `hpkernel` is built here, so the full run passes (2364 on main, 2369 on the branch) |
| D4 | `update_delta.py` time | 176 s | about 2 min (clock in whole minutes) |

None of D1 to D4 changes a conclusion. Findings 10 and 11 (221 DIFFERS, the D 242.5664 failure) are pre-existing: the same
lines and the same output on unchanged origin/main.

## What this does not show

- No solver was run: the three roots are read from raw, as in the report. Row 17 is a second reading of the same raw
  files, not a second determination of gamma. Only a control at M' 160 on the matched layout and a run at M' 192 can add that
  (the report's step 2).
- The error 3.9e-10 is the ladder's change from M' 128 to 160, from one method (an estimator range, not a bound); the
  M' 96 to 128 change is 73 times larger. Status: numerical evidence.
- No README or paper text was written or edited.

## Recommended

1. Take `wip/i1094-review` (four commits) in place of the sprite's patch; squash aa2c3e6d into af470138 if one commit for
   the table is wanted.
2. File the stale `delta_all.csv` (212 rows gone, `delta_fits` and `delta_series` too) and the `--lam_screen` failure at
   D 242.5664 as separate issues, as the report says; both are confirmed on main.
3. Keep the report's steps 1 to 3 and 5 (merge `wip/mode-horizon-1083` and `wip/i1078-dm` before the README quotes this
   gamma; the M' 160 control and an M' 192 value; #1070's gamma at D 3.15 and 3.425; README text).

## After t5's finishing order (2026-12-03 22:50 UTC)

origin/main had not moved (3b0f778e on GitHub at 22:47 UTC; #1159's all_values.csv change, 2405b32c, is already in it), so
the rebase onto it was a no-op and nothing conflicted. aa2c3e6d was folded into af470138 with `git commit --fixup` and
`GIT_SEQUENCE_EDITOR=: git rebase --autosquash`: `wip/i1094-review` is now three commits, fa79a54a (the sprite's commit 1
with the CRLF table), 3d0a3247, 78cb7cab; its tree equals aa2c3e6d's. Second pass (`run2.sh`, `logs2/`): rebuild leaves
`delta_dd_lowD.csv` and `gamma_tau_lowD.csv` byte-identical to the committed files (D1 closed); `--verify` 45 of 45,
`tau_gamma` 44 of 45; `signchanges` exit 1; `export_lowD_tau_check.py` PASS and its 7 mutations exit 1 with two WRONG
lines each; `all_values.csv` rebuilds byte for byte (md5 0fa17e20); `export_delta_all.py --verify` prints the first pass's
output; `check_numbers.py --selftest` 2369 of 2369. Pushed with `--force-with-lease` on its own branch.

## Correction (2026-12-03 23:31 UTC): the wrong raw tree

I ran the review above on the raw clone's origin/main (eee28f29). The documented tree while #1097 is open is the pinned one
(`bash hp/pinned_raw.sh <raw clone> ../raw-pinned`: raw a4f16c63 plus overlays, here with the three tau folders of
7ef34ee8 of #1165's branch). Rows 8, 9 (the 221), 10, 13 and 14 and recommendation 2 above are artifacts of that choice.

| # | above | on the pinned tree plus the tau overlays (old code of origin/main 6acc54d6, `I1165-dh170/logs/b1b_*`, `b2_*`) |
|---|---|---|
| 8 | `--verify` 221 DIFFERS, 2318 of 2539 rows | 2539 of 2539 rows equal their sources, 0 DIFFERS, 45 of 45 tau cells |
| 10 | `--lam_screen` 261 of 262, D 242.5664 +2.50e-10 | 344 of 344 within the limits; the only listed offender is off the backbone, D 250.2455 (not in the table) |
| 13 | `update_delta.py` exit 1 at `--lam_screen` | exit 0 on the pinned tree (#1165's final tree, 37 ok, 4 skipped for no rows, every table 0 new, 0 changed, 0 gone) |
| 14 | `delta_all` 2539 to 2458, 212 gone; `delta_fits`, `delta_series` shrink | no change: every table 0 new, 0 changed, 0 gone |

What stands: rows 1 to 7 and 11 to 12 and 15 to 18 (they read the three tau folders, which are the same in both trees; the
44 of 45 of the tau_gamma control too), D1 to D4, and the report's tau-table findings. What falls: "pre-existing failures
confirmed on main" (the 221 DIFFERS and the D 242.5664 failure exist only on the unpinned tree) and recommendation 2
(filing them as issues). Recommendation 1 and 3 stand. The sprite's findings 10 and 11 reproduce on the unpinned tree and
on no other.
