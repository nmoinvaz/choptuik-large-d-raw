# I1274-macm3/d300759375_a320_h21: gamma at D 3.00759375 on #1302's stage 4 walk state W106 at M' 320 (stretched grid), 21 nodes

Machine: macm3 (MacBook Air M3, 6 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (with #1302).
Order: t5 (nathans-macbook-air-m5-3/t5), run directly over hc, 2026-12-21. Written before any check line; `forecast.md` the
same. It is the lowest-D gamma reading so far, on a point the stage 4 walk solved (F769). Its M' error is not measured
here: W102's pair (`./d300771875_a256_h21` at M' 256, `../../I1274-win2/d300771875_a320_h21` at M' 320) gives the M' change
on the same node set 0.000125 higher in D.

## Input

`I1302-dh610/stage4/walk/w106s4_D3.007594_M320.npz` at raw ca0a868dc (the stage 4 walk's W106 solve, |F| 4.43e-27, margin
1.935e-3, PASS), copied by `git show` into `~/Source/scratch-1274/inputs/`, outside this folder.
sha256 0440a6cdf99730d1713b557c58c20ba7a2de62c8b32e50b91ead5fe0fb1d0989 (934770 bytes). Meta: D 3.00759375, M 320,
map [1.94, 0.42], valley [0.0025, 0.02], 21 nodes.

## Code and settings

- As `./d300771875_a256_h21`: `hp/i1274/rii.py` from the worktree `~/Source/choptuik-1274w52` (main b148eb55; rii.py the
  same file as main's), kernel `~/Source/venv-1274`, `nice -n 10`, `caffeinate -is`, 6 threads, a 36 h alarm.
- Checks (`--tilt --check_only --sigma 0 --threads 6`): `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart
  --plan stored`). `rule.py` unchanged: go when stored is at most 1e-14 and control is above 1e-10. The guard in `chain.sh`
  needs each check's last `|F|` line to print ` M 320 map [1.94, 0.42]` and `chart designed`.
- Main run: `rii.py rii_a320_block <state> --tilt --storage block --plan stored --sigma 9.3605 --threads 6 --tol 1e-15
  --max_it 16 --newton 2 --compare --save d300759375_a320_h21_newton.npz`, output in `run.log`.
- sigma 9.3605 is t5's extrapolation of lambda through the three stretched-grid readings W56 (9.0617644, M' 320), W66 (the
  uniform M 320 reading 9.11774 plus W56's stretched-minus-uniform offset 1.68e-4) and W102 (9.3351706, M' 256): a
  quadratic gives 9.36077, the straight line from W66 to W102 gives 9.35931.

## Stop rules (t5 reads the log and reports)

- The chain stops before the main run if the rule or the guard says stop.
- lambda more than 0.01 from sigma, or more than 6 iterations, or a mode residual above 1e-15: report, do not rerun.

Files: README.md, forecast.md, chain.sh, rule.py, checks.log, chk_*.log, probe_stop.txt, run.log (with `/usr/bin/time -l`),
rii_a320_block, d300759375_a320_h21_newton.npz.
