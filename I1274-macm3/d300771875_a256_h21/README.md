# I1274-macm3/d300771875_a256_h21: gamma at D 3.00771875 on #1302's re-noded W102 state at M' 256 (stretched grid), 21 nodes

Machine: macm3 (MacBook Air M3, 6 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (with #1302).
Order: t5 (nathans-macbook-air-m5-3/t5), run directly over hc, 2026-12-20. Written before any check line; `forecast.md` the
same. It is the first gamma reading on #1302's stage 4 node set (node 0.005 deleted, tilted segment [0.0025, 0.02]).

## Input

`I1302-mm5/s4mcheck/m256s4_D3.007719_M256.npz` at raw 1ea93cb44 (mm5's M' 256 solve of the re-noded W102 for the M' check
of F765), copied by `git show` into `~/Source/scratch-1274/inputs/`, outside this folder.
sha256 a6fb41cbc8d3a39004a7c3fa0c072de5824ca4cbf20d6dab2dcb6a9e4f6ab0d8 (724302 bytes). Meta: D 3.00771875, M 256,
map [1.94, 0.42], valley [0.0025, 0.02], 21 nodes.

## Code and settings

- `hp/i1274/rii.py` from the worktree `~/Source/choptuik-1274w52` (main b148eb55; rii.py sha256 ac056b7d..., the same file as
  main's at 63f23238). Kernel: `~/Source/venv-1274` (hpkernel built from 8259d1c4, 2026-12-12), as for W52's run.
- `nice -n 10`, `caffeinate -is`, 6 threads, a 36 h alarm on the main run.
- Checks (`--tilt --check_only --sigma 0 --threads 6`): `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart
  --plan stored`). `rule.py` is dh370's W56 M' 256 rule: go when stored is at most 1e-14 and control is above 1e-10.
  A guard in `chain.sh` also needs each check's last `|F|` line to print ` M 256 map [1.94, 0.42]` and `chart designed`.
- Main run: `rii.py rii_a256_block <state> --tilt --storage block --plan stored --sigma 9.3340 --threads 6 --tol 1e-15
  --max_it 16 --newton 2 --compare --save d300771875_a256_h21_newton.npz`, output in `run.log`.
- sigma 9.3340 is t5's extrapolation of lambda: degree 2 and 3 fits through the 22-node walk states' M 320 readings
  (D 3.00959375 to 3.00884375), shifted by the stretched-minus-uniform offset at W56 (+1.68e-4), give 9.33319 and 9.33485.

## Stop rules (t5 reads the log and reports)

- The chain stops before the main run if the rule or the guard says stop.
- lambda more than 0.01 from sigma, or more than 6 iterations, or a mode residual above 1e-15: report, do not rerun.

Files: README.md, forecast.md, chain.sh, rule.py, checks.log, chk_*.log, probe_stop.txt, run.log (with `/usr/bin/time -l`),
rii_a256_block, d300771875_a256_h21_newton.npz.
