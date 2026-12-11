# AC20-mac: the merge checks of the implosion tables and the stronger-pair rerun at gamma = 2, n = 5

Machine: Nathan's MacBook Air (M5), 2026-12-11 06:56-07:05 UTC. Task: agent-comms issue #20 (private tracker), merged
by t5 from the sprite run in `AC20-sprite4/`. Code: `solver/harmony/implosion/` of main at 780432ea9 plus the merge
(`shoot_mp.py` keeps the caller's precision on import and gains `configure()`; `implosion_table.py` requires B
inside A strictly and writes `--csv`).

- `strong_2_5.jsonl`, `strong_2_5.log`: `implosion_table.py table --gammas 2 --ns 5 --strong` (A dps 36, B dps 44),
  exit 0, quoted 1.2070010729187119353341133 (25 decimals), B inside A.
- `pilot_cmd.txt`: `shoot_mp.py 7/5 1.0786 1.0806 30 24 40 1e-24` with the merged code; its bracket is the line of
  `harmony-mac/implosion/r3_75_dps30.log`, times aside.
- `check.txt` (PLANTED PASS, exit 0), `check_mut.txt` (`--mutate=alpha`, exit 1), `selftest.txt` (exit 0; the
  case B 5e-29 above A now expects DISAGREE).
- `report_merged.txt`: the report over `AC20-sprite4/{table,table_extra,table_strong,map}.jsonl` and
  `strong_2_5.jsonl`: 40 entries, 40 OK, none strictly outside.
