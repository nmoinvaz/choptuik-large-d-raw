# I364-h2second-sprite: a second, blind program for step H2 of Lemma J1 at three harmonics

Machine: Fly sprite choptuik-sprite1 (8 vCPU, x86-64 Linux), python-flint, 2026-12-23.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364

- `derivation.md`, `forecast.md`: the author's own derivation and forecast, written before the runs.
- `final_chain_*`: `solver/proof/j1_h2_second.py chain` at ln n = 70, 82, 89, 100. `chk*_M3_*`, `chk*_M1_*`: its checks and controls.
- `inner_M3.json`, `inner_M1.json`: the actual solution the checks compare with. `REPORT.md`: the author's report.
- `t5-rerun/`: 14 commands (`jobs.txt`: wanted exit code, name, command) run again from a fresh worktree; `parcheck.txt` lists the exit codes.
