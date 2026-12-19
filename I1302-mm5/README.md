# I1302-mm5: a third M' at W56 on the stretched grid, solved from the resampled start

Machine: mm5 (Mac mini M5 Pro, 6 performance and 12 efficiency cores, macOS), 6 threads, nice 10.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1302 (registered in comment 7859070810 before the run).

`w56r384/r384.sh`: a320w56 (raw `I1302-dh610/stage2/`) resampled to M' 384 by main's `hp/i1153/resample_tilted.py`
(the file must equal `I1302-mac-rs/rs384w56_D3.009156_M384.npz` byte for byte, sha256 1af1ffce...), a smoke call
(`pilot.py --it_max 0`), then `pilot.py` with stage 3's flags, cap 14 h, pass |F| <= 1e-20. Then
`resample_tilted.py a320w56 -> 384 --compare r384w56` for the fields' d(384, 320), against d(320, 256) in
`I1302-mac-rs/rs320w56.out`. Code main 07f42ab7 (`hp/` identical to 733c7da8); kernel `venv-prab-M` (abe5d47e,
main's bits). Predictions (information, not gates): |dDelta(384, 320)| <= 0.3 x 1.76e-9, and the fields' ratio
d(384, 320) / d(320, 256) <= 0.3 in p1, p[0] and m[0].

## Result (2026-12-19 03:02 UTC)

- Resample on mm5: every gate passed (`rs384.out`), and the file equals the Mac's rs384w56 byte for byte (sha256
  1af1ffce...; both machines are arm64 macOS).
- Smoke: state 0 |F| 5.66e-05 (`smoke/r384.out`).
- Solve: converged in 46 min, state 2 |F| 1.23e-27 (`r384w56.out`, `r384w56_D3.009156_M384.json`), Delta
  2.0509519258381013761.
- `cmp384.out` (a320w56 resampled to 384 against r384w56): Delta's difference 3.177e-11 against 1.762e-9 from 256 to
  320 (ratio 0.018); fields' d(384, 320) 1.633e-4 (p1), 7.161e-5 (p[0]), 7.578e-5 (m[0]) of each block's largest,
  against d(320, 256) 1.217e-3, 7.228e-4, 7.072e-4 (`I1302-mac-rs/rs320w56.out`): ratios 0.134, 0.099, 0.107. Both
  predictions (<= 0.3) held.

## w66r384/: W66 at M' 384 (registered on #1302, comment 7859798258)

`w66r384/r384.sh`: the seed's a320w66 (raw `I1302-dh610/stage3/seed/` 9efceff75) resampled to M' 384 (every gate,
`rs384.out`), a smoke call (state 0 |F| 5.97e-05), then pilot.py with stage 3's flags: converged in 47 min, state 2
|F| 5.68e-28 (`r384w66.out`). `cmp384.out`: a320w66 resampled to 384 against r384w66; `cmp320.out`: a256w66 resampled
to 320 against a320w66 (run by hand after the script, the same code and kernel).

| M' step | Delta: new - ref | p1 | p[0] | m[0] |
|---|---|---|---|---|
| 256 -> 320 | 8.708421e-10 | 1.070e-3 | 6.239e-4 | 6.109e-4 |
| 320 -> 384 | 6.214711e-11 | 2.369e-4 | 1.024e-4 | 1.054e-4 |

(fields: max|d| over each block's largest.) The second reading, Delta of this solve against dh610's a384w66 (x86, from
map_start), waits for that solve.

## w66r384/planx/: why mm5's and dh610's M' 384 solves at W66 differ in Delta by 5.2e-16

Registered (comment 7859798258): the two M' 384 solves agree in Delta to 1e-20. They differ by 5.18e-16 (mm5 minus
dh610's `I1302-dh610/stage3/seed/a384w66`). Their records differ in the plan (seg_steps 926 on dh610, made by
pilot.py at map_start's state, against 848 on mm5, made at the resampled state) and in the chart's h and h' (max
difference 1.3e-18 and 1.9e-16, `run2.out`). `planx.sh`/`planx2.sh`: one call (--it_max 0) of each converged state, and
of mm5's with dh610's plan, chart or both swapped into its meta (`x_*.npz`; the first try of the swapped cases failed
on an import, `run.out`):

| state | plan | chart | |F| |
|---|---|---|---|
| a384 (dh610's) | dh610's | dh610's | 3.87e-27 (dh610: 3.87e-27) |
| r384 (mm5's) | mm5's | mm5's | 5.68e-28 |
| x_plan | dh610's | mm5's | 5.68e-28 |
| x_chart | mm5's | dh610's | 1.42e-14 |
| x_both | dh610's | dh610's | 1.42e-14 |

So the platforms agree, the plan does not matter at this level, and the chart does: the resample's h' (resample_tilted.py)
and map_start's h' are two computations of the same map's h' that differ in their last digits, and the two solves are
of two discrete problems.
