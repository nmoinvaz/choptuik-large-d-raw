# I1274-macm3/d300646875_a320_h21: gamma at D 3.00646875 on #1302's stage 5 walk state W142 at M' 320 (stretched grid), 21 nodes

Machine: macm3 (MacBook Air M3, 6 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (with #1302).
Order: t5, run directly over hc, 2026-12-22 08:30 UTC. Written before any check line; `forecast.md` the same. It is the lowest-D gamma reading so far, 0.0005 in D
below W126 (`../d300696875_a256_h21`), on the lowest point the stage 5 walk had solved.

## Input

`I1302-dh610/stage5/walk/w142s5_D3.006469_M320.npz` at raw b8785e4b5 (|F| 1.17e-27, margin 1.752e-3, PASS, 1 Newton call), copied by `git cat-file blob` into
`~/Source/scratch-1274/inputs/`, outside this folder. sha256 8a81f4b01ad12d2e2cff534ad782891053aa06d5c8f79f4a44fc54398f458cab.

## Code and settings

- As `../d300703125_a320_h21`: `hp/i1274/rii.py` from the worktree `~/Source/choptuik-1274w52` (main b148eb55), kernel `~/Source/venv-1274`, `nice -n 10`,
  `caffeinate -is`, 6 threads, a 36 h alarm.
- Checks `plain`, `stored`, `control` (`--mutate=chart`) and `rule.py` unchanged: go when stored is at most 1e-14 and control is above 1e-10. The guard needs each
  check's last `|F|` line to print ` M 320 map [1.94, 0.42]` and `chart designed`.
- Main run: `--sigma 9.6101 --tol 1e-15 --max_it 16 --newton 1 --compare`. One Newton step in place of two: at W124 the steps moved lambda by 8.3e-21.
- sigma: lambda extrapolated through the M' 320 stretched readings: 9.61004 (four lowest D) and 9.61007 (five), in (ln(D - 3), ln lambda) 9.61007 for both.

## Stop rules (t5 reads the log and reports)

- The chain stops before the main run if the rule or the guard says stop.
- lambda more than 0.01 from sigma, or more than 6 iterations, or a mode residual above 1e-15: report, do not rerun.

Files: README.md, forecast.md, chain.sh, rule.py, checks.log, chk_*.log, probe_stop.txt, run.log (with `/usr/bin/time -l`), rii_a320_block,
d300646875_a320_h21_newton.npz.
