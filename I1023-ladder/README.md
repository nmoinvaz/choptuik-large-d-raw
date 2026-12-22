# I1023-ladder: what makes the RT system's deep directions at D 40.02 (320-bit roots and directions)

Machine: three cloud Linux machines and the coordinator's Mac
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1023

Machines: three cloud Linux machines (x86-64; every root and direction of the readings) and the coordinator's Mac (Apple
silicon; a second 32 x 101 root with five solves, the planted checks and the readings). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1023. Result:
notes/RT_FORMULATION.md section 14.2. Code: `solver/rt/rt_ladder.py` and `solver/rt/rt_rowcount.py`.

## Inputs (this repository)

- `I1023-mac/grids/states/U0_101.npz` (sha256 3981ec01...), `U0_141.npz` (8b05d320...)
- `I951-win/solves/k0c_D40_mutnorows_D40.0201_32x121.npz` (0c8f3de8...)

## Results

Reading (`logs/read.log`, `read/read_101_121_141.json`): HORIZON BRANCH, every bar of T1 to T7 met. The deep directions are
copies of the scalar's branch s^21.13 at xi = -1, two per harmonic k = 1/2, 3/2, ..., and each grid has an isolated root.

## Files

- `design/`: the branch's commits as patches, with their times in `commits.txt`. They hold the design, bars, amendments and
  forecasts as committed before each run (section 14.2 of the note keeps only the result).
- `roots/101.npz`, `cloud/roots/<N>.npz`: the roots at 320 bits. `z` holds hex mantissa:exponent strings
  (`rt_ladder.unpack_arb`), `steps` the Newton history, `maxF` the final max|F| by rt_mp's own residual. `101x86` repeats
  the Mac's 101, `101k7` is K = 7, and `121b` is the second root on 32 x 121, from the 101 state.
- `dirs/101/` (the Mac's five solves), `cloud/dirs/<N>/rough<i>.npz`, `smooth<i>.npz`: x and v of J x = v at that root, in
  the same format; `root.npz` is a copy of it.
- `cloud/logs/`: the cloud runs' logs, and their exit codes and times in `codes_<part>.txt`.
- `logs/read.log`, `read_161.log` (N = 121, 141, 161), `read_lambda2.log`, `exponent_*.log`, `weighted_*.log`, `rows_101.log`, `deltas.log`: the readings.
- `logs/final/`: every planted check and mutation with the final scripts, `codes.txt` with the exit codes.
- `logs/rowcount_*.log`: the exact ranks. `logs/platform_101.log`: the Mac against x86-64.
- `logs/profile_141.log`, `stored_harmonics.log`: |omega_i| of p_1, p_3, p_5, and the harmonics of the stored directions.
- `logs/failed/`: runs stopped by coding errors, and readings that failed or were replaced (a fit of the tail's modulus, and
  the amplitude at the horizon). `logs/stopped/`: runs stopped by hand in favor of the cloud's.
- `scratch_*.py`: the scripts of `deltas.log`, `platform_101.log`, `profile_141.log`, `stored_harmonics.log` and of two
  planted trials of a free-exponent fit that was dropped.
- `run_grid.sh`, `run_controls.sh`: the drivers on the Mac. `setup.sh`, `run.sh`: the cloud's.
- `smoke/`: a run of every code path on tiny grids that are not roots. It reads nothing.
