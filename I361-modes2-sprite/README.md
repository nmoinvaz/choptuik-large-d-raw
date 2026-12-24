# I361-modes2-sprite: logs and json of the second program for the count of growing modes at D = infinity (mode_second.py)

Machine: Fly sprite (x86-64 Linux, 8 cores, 8 GB), 2026-12-24. Script `solver/inner_conv/mode_second.py` of branch `wip/i361-modes-second` (start f9a103ca6),
note `proof/A_all_modes_second.md`. Task: #361, problem P2 (a second, blind program for the count of proof/A_all_modes.md). The center is
`I361-modes/center/inf130.json` (read from this repository with `git show origin/main:I361-modes/center/inf130.json`). Each log is the stdout of one command,
`mode_second.py CENTER <command> [options]`; the options are in the file name or the first line.

- `res/`: `check.log`, `spectrum_<J>_<M>.log` and `spectrum_J<J>_M<M>.json` (the Hill block j <= J, odd |mu| <= M), `quotient_*`, `resolvent_20_11.log`, `tail_J80.log`,
  `blocks_J80.log`, and the first `floquet_J40`, `floquet_J52`, `floquet_J60` logs (N = 40, K = 28, from earlier states of the code: kept as run; the note's table uses `res2/`)
- `res2/`: `floquet_J<J>_N<N>_K<K>[_mutate=...].log` (J = 24, 40, 52, 56, 60; the controls are the `_mutate=` logs) and `exits.txt` (its first lines are failed launches of the
  helper script, not runs)
- `ctl/`: the controls of `check`, `spectrum`, `quotient`, `resolvent` and `tail` (each exits 1)
- `forecast.md`: the forecast written before the Hill runs, and its scoring
- `run_spec.sh`, `run_floq.sh`: the launch scripts (paths relative to the home folder)
