# AC20-sprite4: raw output of the r^(n)(gamma) tables and the odd-n conjecture map (Buckmaster-Cao-Labora-Gomez-Serrano implosion)

Machine: a Fly sprite (8 cores shared; at most 4 compute processes, each under `nice -n 10`), 2026-12-11 04:31-07:00 UTC.
Task: agent-comms issue #20 (private tracker; its text is not reproduced here). Scripts: `solver/harmony/implosion/`
(`implosion_table.py`, `float64_check.py`, and `shoot_mp.py` with its new `configure()`), main at c19b8c45 plus the
uncommitted changes listed in the agent's REPORT.md. mpmath 1.3.0 (python backend), Python 3.14.4.

Result files (one json line per entry; fields `A` and `B` are the two precisions' brackets):
- `table.jsonl`: odd n = 3, 5, 7, 9 at gamma = 6/5, 4/3, 7/5, 3/2, 5/3, 2, 3 (A dps 32, B dps 40). The entries
  (2, 9) and (3, 9) have B outside A there; `table_strong.jsonl` has them again with A dps 36 and B dps 44.
- `table_extra.jsonl`: gamma = 11/10 and 5 at n = 3, 5, 7; n = 11 at gamma = 7/5, 5/3, 6/5, 2.
- `table_strong.jsonl`: the `--strong` reruns (A dps 36, B dps 44), and gamma = 11/10 and 5 at n = 9.
- `table_even.jsonl`: gamma = 7/5, even n = 2, 4, 6, 8 (right-branch switches only).
- `map.jsonl`: the three claims on a grid, gamma = 11/10, 6/5, 4/3, 7/5, 3/2, 5/3, 2, 3, 5 times n = 2..11.
- `pilot_v1_table_dps30_38.jsonl`, `pilot_map.jsonl`, `pilot_table.jsonl`: pilots (v1 = A dps 30, B dps 38, which left
  B 6e-27 outside A at gamma 3, n = 7).
- `accept_r3.jsonl`: the acceptance rerun of gamma 7/5, n = 3.

Command logs: `step1_*.log` (the pilot's first-step command, and the interval grid, before and after the refactor of
`shoot_mp.py`), `kres_planted*.log`, `check*.log`, `selftest.log`, `table_mutate.log`, `map_mutate.log`,
`report_final.log`, `report_control_shifted_B.log`, `float64_check*.log`, `float64_offset.log`, `dps16.log`, `dps20.log`,
`r3_vs_pilot45.log`, `step1_vs_pilot.log`, `log_*.log` and `chain_*.log` (stdout of the runs; `*.moved_earlier` are logs
of running jobs that a `mv` of mine moved aside, restored afterwards).
- `final_code_map_check.*`: the final code's map at 7/5, n = 3, 4, identical to the production cells.
- `table_strong.jsonl` also holds the stronger-pair reruns at (gamma, n) = (2, 9), (3, 9), (2, 11), (6/5, 11), where the first
  pair left B outside A by 4e-28 to 3e-27.

Added by t5 when merging (2026-12-11): the folder was written as `T20-sprite` and pushed as `AC20-sprite4`. The merged
`implosion_table.py` requires B inside A (strictly), so the entry gamma = 2, n = 5 of `table_extra.jsonl` (B 1.66e-30
above A) is replaced by a stronger-pair rerun on the Mac, folder `AC20-mac/`.
