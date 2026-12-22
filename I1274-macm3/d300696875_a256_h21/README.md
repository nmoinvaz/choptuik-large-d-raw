# I1274-macm3/d300696875_a256_h21: gamma at D 3.00696875 on #1302's W126 state at M' 256 (stretched grid), 21 nodes

Machine: macm3 (MacBook Air M3, 6 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (with #1302).
Order: t5, run directly over hc, 2026-12-22 03:08 UTC. Written before any check line; `forecast.md` the same. It is the M' 256 partner of
`../../I1274-dh370/d300696875_a320_h21` (M' 320 on dh370, running): the two give gamma's change with M' at the lowest D of the
stage 4 walk.

## Input

`I1302-dh610/stage4/mcheck126/m256s4_D3.006969_M256.npz` at raw d12c3775b (dh610's M' 256 solve of W126), copied by
`git cat-file blob` into `~/Source/scratch-1274/inputs/`, outside this folder. sha256
4127f62daaa47b60c6dae9e4cb8020051e8da436cd22db1c2d90805f469b4ea9 (725126 bytes).

## Code and settings

- As `../d300703125_a320_h21`: `hp/i1274/rii.py` from the worktree `~/Source/choptuik-1274w52` (main b148eb55), kernel
  `~/Source/venv-1274`, `nice -n 10`, `caffeinate -is`, 6 threads, a 36 h alarm.
- Checks: `plain`, `stored`, `control` (`--mutate=chart`), and `rule.py` unchanged: go when stored is at most 1e-14 and control
  is above 1e-10. The guard needs each check's last `|F|` line to print ` M 256 map [1.94, 0.42]` and `chart designed`.
- Main run: `--sigma 9.4952 --tol 1e-15 --max_it 16 --newton 1 --compare`. One Newton step, as dh370's run (at W124 the steps
  moved lambda by 8.3e-21).
- sigma: lambda through the stretched M' 320 readings with W124's 9.48137158808. Quadratic through the three lowest D
  9.495216, cubic through four 9.495241; the same in (ln(D - 3), ln lambda) 9.495242 and 9.495243.

## Stop rules (t5 reads the log and reports)

- The chain stops before the main run if the rule or the guard says stop.
- lambda more than 0.01 from sigma, or more than 6 iterations, or a mode residual above 1e-15: report, do not rerun.

Files: README.md, forecast.md, chain.sh, rule.py, checks.log, chk_*.log, probe_stop.txt, run.log (with `/usr/bin/time -l`),
rii_a256_block, d300696875_a256_h21_newton.npz.
