# I1094-dh170: review of the sprite's #1094 patch (gamma on the tau-mapped grid), commits 2-3 redone

Machine: dh170 (Fedora 45, i7-7700, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1094
Reviewed: `origin/wip/i1094-sprite` af470138 (commit 1 of 3, on origin/main 3b0f778e); report = #1094 comment 7392815205.
Redone by the reviewer on top of it: commit 2 (`make_all_values.py`, `all_values.csv`, 9f7f28a8) and commit 3 (`export_delta_all.py`
`verify_tau` call and `--mutate=tau_gamma`, `update_delta.py`, `check_numbers.py` `gamma_tau_3044`, 12acadda): branch
`wip/i1094-review`, worktree `~/Source/choptuik-1094rev`. The sprite's patch for commits 2-3 was not available, so these are
written from the report's description, not copied; differences in detail (row text, check items) are listed in VERDICT.md.
Raw tree for the runs: this repository's origin/main at eee28f29; the tau folders (I1078-win2, I1078-dh370, I1072-dh370)
are identical to e095a329, the report's commit.

## Criteria, written before the run

| # | check | pass |
|---|---|---|
| 1 | `export_lowD.py --raw RAW` | exit 0; `delta_dd_lowD.csv` and `gamma_tau_lowD.csv` byte-identical to the committed files |
| 2 | `export_lowD.py --raw RAW --verify` | exit 0, 45 of 45 cells |
| 3 | `--verify --mutate=tau_gamma`; `--mutate=signchanges` | exit 1, 44 of 45 cells; exit 1 with "2 sign changes" |
| 4 | `export_lowD_tau_check.py --raw RAW` and its 7 `--mutate` (nosign nopass noF nopivot nogamma link rootcheck) | exit 0; exit 1 each, by its planted case |
| 5 | `make_all_values.py` | exit 0; the rebuilt file equals the committed `all_values.csv` byte for byte (CRLF kept); 3 rows added at D 3.044375 |
| 6 | `export_delta_all.py RAW --verify` on the branch and on origin/main code | the same DIFFERS lines (the report: 221, pre-existing) and, on the branch, "45 of 45 cells"; with `--mutate=tau_gamma`, "44 of 45" |
| 7 | `export_delta_all.py RAW --lam_screen` on the branch and on origin/main | identical output (the report: 261 of 262, D 242.5664 off by +2.50e-10) |
| 8 | `check_numbers.py --selftest` on the branch and on origin/main | exit 0, branch count = main's + 5, every shifted value rejected |
| 9 | `gamma_tau_3044` on a CSV with gamma(160) + 1e-9 | exit non-zero (the report: 1 of 5 pass) |
| 10 | `update_delta.py RAW` | exit 1 only at `--lam_screen` (as on main); `--verify` 45 of 45 and `--mutate=tau_gamma` 44 of 45 shown in its lines; the tau table counted |

Any difference from the report is listed in VERDICT.md, not explained away. Logs: `logs/NN_name.log`, `.rc`, `commands.txt`.

Result: `VERDICT.md` (18 rows; one discrepancy, D1: the sprite's committed `gamma_tau_lowD.csv` has LF, the writer writes CRLF).
Scripts: `run.sh` and, after the fold of the CRLF commit, `run2.sh` (`logs2/`) (rows 1 to 12 and 14 to 20 of `logs/commands.txt`), `ctl_gamma_tau.py` (the `gamma_tau_3044` item on any CSV).
The other commands are in `logs/commands.txt`. Removed as redundant copies: `all_values.csv` before and rebuilt (same
md5 0fa17e207a442584ec1e6dff9958943c, `logs/md5_inputs.txt`) and `delta_dd_lowD.csv` before (unchanged by the rebuild).
