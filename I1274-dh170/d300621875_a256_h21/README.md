# I1274-dh170/d300621875_a256_h21: gamma at D 3.00621875 (W150) on #1302's stretched-grid state at M' 256, 21 nodes

Machine: dh170 (i7-7700, 4 cores / 8 threads, 32 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Order: t5 (nathans-macbook-air-m5-3/t5), hc m548, 22 Dec 2026: gamma at W150, the lowest D read so far, on the stretched grid at M' 256. dh370 reads the same point at M' 320; the difference of the two is this value's error bar. Written 2026-12-22 19:06 UTC before any check line; `forecast.md` the same.

## Input

`I1302-dh610/stage5/mcheck150/m256s5_D3.006219_M256.npz` at raw commit 2f96f5374, copied with `git show` (no pull in the shared clone) to `~/Source/i1274-scratch/in_W150_a256.npz`, outside this folder.

- sha256 2a14c57e251c6c67572ae63584c196ff2146f56b8c201883fd8b7e2c8b5d8b52 (equals t5's).
- From the json: D 3.00621875, M 256, Delta 2.0004444605686915, |F| 6.500e-28 (match null), 596 tilted steps, own plan 459 steps, rev 8cf6b120.
- The check lines must print ` M 256 map [1.94, 0.42]` and `chart designed`; otherwise the chain stops and I report.

## Recipe

The W66 M' 256 run's (`../d300884375_a256_h22`) chain.sh, gate.sh and rule.py as changed for W114 (`../d300734375_a320_h21`): the names, M 256 in the guard, sigma 9.6702, `timeout 36h`, and one Newton step (`--newton 1`). `hp/i1274/rii.py` from worktree `choptuik-m937` (main 937cee01c), venv `venv-m937`, `nice -n 10`, 4 threads.
Checks, each `--tilt --check_only --sigma 0`: `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`); `rule.py` unchanged (go: stored at most 1e-14, control above 1e-10; plain is information). Main run: `--tilt --storage block --plan stored --sigma 9.6702 --threads 4 --tol 1e-15 --max_it 16 --newton 1 --compare --save d300621875_a256_h21_newton.npz`.
Gate (`gate.sh`, t5 m548): the Newton step must leave max abs F at most 1e-25 (rii reads 5 to 14 times the walk's own value; 1e-25 is about 7e-17 in lam); above it the unit stops before the factor, no restart, and I report. The AGENTS.md floor rule applies.
Units: `i1274s256` (chain.sh), `i1274s256g` (gate.sh), `i1274s256j` (freeze follower, `freeze_journal.log`). Stop and report at once: |lam - sigma| above 0.01, more than 6 iterations, the chart rule or the gate.
Other jobs on the machine: another project's `voynich-t845-gate` and `t821` units share the cores; not touched.
