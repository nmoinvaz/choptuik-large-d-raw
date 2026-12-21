# I1274-macm3/d300703125_a320_h21: gamma at D 3.00703125 on #1302's stage 4 walk state W124 at M' 320 (stretched grid), 21 nodes

Machine: macm3 (MacBook Air M3, 6 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (with #1302).
Order: t5 (nathans-macbook-air-m5-3/t5), run directly over hc, 2026-12-21. Written before any check line; `forecast.md` the
same. It is the lowest-D gamma reading so far, 0.0005625 in D below W106 (`./d300759375_a320_h21`, the same recipe), on a
point the stage 4 walk solved and passed (raw c35db6ffa, points.csv row W124).

## Input

`I1302-dh610/stage4/walk/w124s4_D3.007031_M320.npz` at raw c35db6ffa (the stage 4 walk's W124 solve, |F| 4.20e-28, margin
1.846e-3, PASS, 1 Newton call), copied by `git cat-file blob` into `~/Source/scratch-1274/inputs/`, outside this folder.
sha256 7f86ac6aaaa547d3c8f0349803e81d1b9499557a48742373f00d79a2443329f6 (936542 bytes), the same as dh610's file. Meta:
D 3.00703125, M 320, map [1.94, 0.42], valley [0.0025, 0.02], kt 36, kc 100, ks 250, 21 nodes.

## Code and settings

- As `./d300759375_a320_h21`: `hp/i1274/rii.py` from the worktree `~/Source/choptuik-1274w52` (main b148eb55; rii.py the
  same file as main's), kernel `~/Source/venv-1274`, `nice -n 10`, `caffeinate -is`, 6 threads, a 36 h alarm.
- Checks (`--tilt --check_only --sigma 0 --threads 6`): `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart
  --plan stored`). `rule.py` unchanged: go when stored is at most 1e-14 and control is above 1e-10. The guard in `chain.sh`
  needs each check's last `|F|` line to print ` M 320 map [1.94, 0.42]` and `chart designed`.
- Main run: `rii.py rii_a320_block <state> --tilt --storage block --plan stored --sigma 9.4813 --threads 6 --tol 1e-15
  --max_it 16 --newton 2 --compare --save d300703125_a320_h21_newton.npz`, output in `run.log`.
- sigma 9.4813 is t5's extrapolation of lambda through the stretched-grid readings W66 (M' 256), W98, W102 and W106
  (M' 320): Lagrange quadratic through the last three 9.48110, cubic through all four 9.48133, the same in (ln(D - 3),
  ln lambda) 9.48136 and 9.48137.

## Stop rules (t5 reads the log and reports)

- The chain stops before the main run if the rule or the guard says stop.
- lambda more than 0.01 from sigma, or more than 6 iterations, or a mode residual above 1e-15: report, do not rerun.

Files: README.md, forecast.md, chain.sh, rule.py, checks.log, chk_*.log, probe_stop.txt, run.log (with `/usr/bin/time -l`),
rii_a320_block, d300703125_a320_h21_newton.npz.
