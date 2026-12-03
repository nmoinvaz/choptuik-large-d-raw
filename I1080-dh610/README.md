# I1080-dh610: #1080's control walk d, restarted at iteration 1's point (win2's restart plan of I1080-win2/control_d c33b8025, run on dh610)
Machine: dh610 (Fedora 45, i7-12700, 20 threads, at most 6 used here), t5n's session. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1080

Criteria and pins: `I1080-win2/control_d/README.md`, section "Restart" (comment 7180394583), unchanged; the amendment for
the move to dh610 is in the issue before the run.

- `control_walk_d.jsonl`: walk d's row 0 (win2's file; dh370's row 0 has the same numbers, only `sec` differs).
- `control_check.py`: the pass check (blob 483e9871, dh370's).
- `d2/run_d2.sh`: win2's `d2/run_d2.ps1` in bash (a systemd user unit, nice 10, one BLAS thread); `d2/check_d2_start.py`,
  `d2/hier_nb_fulldigits.py` (64363623), `d2/row0_info.py`, `d2/solved_v.py`: win2's `d2/` files, unchanged.
- The run writes `d2/steps_d2.txt`, `d2/logs/`, `d2/start_direct.json`, `d2/path_n20.jsonl`, `d2/path_n40.jsonl`,
  `d2/path_mut.jsonl`, `d2/check_d2_start.txt`, `d2/control_walk_d2.jsonl`, `d2/control_walk_d2.exit`,
  `d2/control_check_d2.txt` and `d2/D2_DONE.txt`.
- `tools/i1080_setup.sh`: the code worktrees (`~/Source/c1080-main` 57eda12c, `c1080-x2` 10a5854f, `c1080-walk` 73dcf243 of
  choptuik-large-d) and this raw worktree (`~/Source/raw-i1080`).
- Python: `~/Source/venv-i1026` (Python 3.14.10, numpy 2.5.4, scipy 1.18.1, mpmath 1.3.0 on its python backend, numba
  0.68.1), the versions of win2's venv-i962.

## Walk d3 (2026-12-03)

Walk d2's iteration 1 is the stall that stopped win2's walk d: row 0's harmonics are 31 decades from the root at the next point
(`d2/pilot_call_time.py`, `d2/logs/pilot_call_time.log`: max|r₃..r₅| 3.5e+6, ymax 328; one residual call 103 s at row 0's point,
160 s there). Amendment and expectations: issue comment 7370645964.

- `d3/run_d3.sh`: the d2 start recipe at each row's next point, one `zero_mp.py --iters=0 --procs=4` iteration per row `k`
  (k = 1 takes d2's row 0 as the previous row); d2's pins, scripts and checks, unchanged. A systemd user unit `i1080-d3`.
- Per row: `d3/k<k>/prev.jsonl` (the previous row), `start_direct.json`, `path_n20.jsonl`, `path_n40.jsonl`, `path_mut.jsonl`,
  `check_start.txt`, `row.jsonl` (the walk's row), `logs/`. Overall: `d3/steps_d3.txt`, `d3/rows_d3.jsonl`, `d3/rows_all.jsonl`
  (d2's row 0 and every d3 row), `d3/control_check_d3.txt`, `d3/D3_DONE.txt`.
- Walk d2's process was left running as a cross-check; if its iteration 1 returns, its row is compared with `d3/k1/row.jsonl`.
- `zeros.csv`: the two certified M = 3 zeros, what the M = 5 walks found for them (x1, x2), the fundamental (control target), the
  control walk d3's last row and d2's stalled row, from `hp/i1080/zeros_csv.py` (choptuik-large-d, wip/i1087-1080) run on a
  checkout holding the raw files named in each row.
- `d3/i1080_walk_rows03.svg`: step, distance to the target and |R1| by iteration for the control walk's four rows.
