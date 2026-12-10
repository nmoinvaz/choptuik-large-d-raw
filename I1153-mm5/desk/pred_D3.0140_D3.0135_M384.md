# desk/pred_D3.0140_D3.0135_M384: D 3.0140 and 3.0135 at M 384 on the half-node chart (written 2026-12-10 21:16 UTC, before either solve)

## Setup and premise checks
- Inputs: dh610's converged, replanned M 320 states `inputs/nh3140r_D3.0140_M320.npz` (Delta 2.124657250324271, own plan 1596 steps) and
  `inputs/nh3135r_D3.0135_M320.npz` (Delta 2.1175296551217175). Each was copied from origin/main and is identical to its git blob
  (`cmp` against `git show`; blob ids 84f0be37f and ba72ecaa2). D 3.0130's replan file is not on origin yet.
- These states carry meta h, hp, design and valley (a designed chart, K = 21 nodes, no `iv`), so my `build_seed_tilt.py` (z only) does not fit them.
  `tools/build_seed_nh.py` is macm3's `build_seed_rn.py` (z exact, h and hp by zero-padded FFT) with a selftest: round trip 320 -> 384 -> 320 of z
  2.3e-13, of h 6.7e-16 and of hp 5.0e-16, Delta bit for bit; `--mutate=1` (z) and `--mutate=2` (h) each exit 1 (`desk/seed_selftest.txt`).
- `floor_cut_check.py` exit 0, controls off, on, nodz each exit 1 (`desk/floor_cut_check.txt`), main 8e42ee38a. hp/i1153 is the same in main bb53ec69d.
- Flags: dh610's half-node pilot (`run_nh6_pilot.sh`) with tol 1e-28 and --floor_dz 1e-12: `pilot.py SEED OUT --replan --it_max 8 --tag <tag> --threads 9
  --start_max 0.4 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --tol 1e-28 --floor_cut 10 --floor_dz 1e-12`. Stops: floor rule with the guard, 6 h (timeout), 20 GB.
  The two points run together at 9 threads each on this 18-core machine; D 3.0130 follows when its M 320 state is on origin.

## Basis
The only M 320 -> 384 data on this chart near D 3 are dh610's and macm3's rn384 rows at D 3.022 to 3.028 (`hp/data/delta_tilted_lowD.csv`, kind re-noded):
| D | Delta(384) - Delta(320) | |F| of the M 384 start (its row) |
|---|---|---|
| 3.022 | -2.735e-8 | 1.78e-13 |
| 3.024 | -1.380e-8 | 2.24e-14 |
| 3.026 | -7.256e-9 | 4.73e-15 |
| 3.028 | -3.974e-9 | 1.08e-15 |
The change goes as (D - 3)^-p with p 7.8, 8.0, 8.1 over the three steps; the start |F| as (D - 3)^-p with p about 20 (23.8, 19.5, 19.8). I carry both to
3.014 with p 7.5 (the change; p falls toward lower D) and p 20 from the 3.022 row. These are extrapolations over a factor 1.6 in D - 3, so the ranges are a factor 2 for the
change and a factor 7 for the start |F|.

## Predictions (each point)
| | D 3.0140 | D 3.0135 |
|---|---|---|
| start |F| (the resampled seed, state 0) | 1.5e-9 (2e-10 to 1e-8) | 3.0e-9 (4e-10 to 2e-8) |
| |F| after call 1 | 3e-14 (1e-15 to 1e-12) | 1e-13 (3e-15 to 3e-12) |
| calls to converge (floor stop; the call that confirms the floor included) | 3 (2 to 4) | 3 (2 to 4) |
| wall per call, 9 threads, 2 lanes together | 1.6 ks (1.1 to 2.5) | 1.6 ks (1.1 to 2.5) |
| peak RSS | 3.4 GB (2.3 to 4.2) | 3.4 GB (2.3 to 4.2) |
| Delta(384) - Delta(320) | -8.1e-7 (-4e-7 to -1.6e-6) | -1.06e-6 (-5e-7 to -2.1e-6) |
| plan steps after the replan | 1596 x 1.19 = 1900 (1700 to 2100) | 1900 (1700 to 2100) |
Wall per call: the M 512 tilted call at 3.04315 took 2.2 ks at 10 threads alone; times (384/512)^2.8 = 0.45 for M, times 1.15 for the nh plan's steps, times 1.5 for
9 threads sharing the machine with a second lane. Peak: 6.5 GB at M 512 there, times (384/512)^2, 3.7 GB, and dh610's M 384 3.19 GB.
Whole run per point: about 3 calls, 1.4 h (1 to 2.2 h).

## L prediction (for the end: needs the three points)
L = (D - 3) Delta' / Delta at the midpoints, Delta' from the neighbouring points 0.0005 apart. With c(D) = Delta(384) - Delta(320) from the table above, L(384) - L(320) =
(D_mid - 3)/Delta * (c(D+) - c(D-)) / 0.0005: +3.2e-6 at D 3.01375 (+1e-6 to +1e-5) and +4.4e-6 at 3.01325 (+1.5e-6 to +1.4e-5), taking c(3.0130) = -1.4e-6.
The sensitivity of L to Delta at one point is 13 per unit. The claim's gap is 3.6e-3 and 3.8e-3, so this is about 1e-3 of the gap: L does not depend on M at that level.
Errors named: the change is a resolution change between M 320 and 384, not an error bar; the ranges above are my guesses of the extrapolation, not a measured spread.
