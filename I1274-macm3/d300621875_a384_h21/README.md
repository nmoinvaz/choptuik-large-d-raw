# I1274-macm3/d300621875_a384_h21: gamma at D 3.00621875 on #1302's stage 5 check state at M' 384 (stretched grid, W150), 21 nodes

Machine: macm3 (MacBook Air M3, 6 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (with #1302).
Order: t5, run directly over hc, 2026-12-22 20:00 UTC. Written before any check line; `forecast.md` the same. It is the third grid at the lowest D with a reading in progress.

## Input

`I1302-dh610/stage5/mcheck150/m384s5_D3.006219_M384.npz` (raw 2f96f5374; |F| 1.56e-27, Delta 2.000444470131425), copied into `~/Source/scratch-1274/inputs/`,
outside this folder. sha256 966138557319c3e04f35522be8650639da6c3319f0b3f79dd2f09c07ba076086.

## Code and settings

- As `../d300646875_a320_h21`: `hp/i1274/rii.py` from the worktree `~/Source/choptuik-1274w52` (main b148eb55), kernel `~/Source/venv-1274`, `nice -n 10`,
  `caffeinate -is`, 6 threads, a 36 h alarm. The guard needs ` M 384 map [1.94, 0.42]` and `chart designed` on each check's last |F| line.
- Main run: `--sigma 9.6702 --tol 1e-15 --max_it 16 --newton 1 --compare`, the shift of the other two grids.

## Stop rules (t5 reads the log and reports)

- The chain stops before the main run if the rule or the guard says stop.
- lambda more than 0.01 from sigma, or more than 6 iterations, or a mode residual above 1e-15: report, do not rerun.
