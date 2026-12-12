# I1153-dh610/nh/lift384: M 384 states by exact lifts of the converged M 320 half-node states, D 3.018, 3.017, 3.016

Machine: dh610 (Fedora, i7-12700; 10 threads, the machine otherwise idle). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153
Order: t5's hc of 2026-12-12 20:52 UTC. The cont384 walk (cubic predictor through four M 384 states) stopped at D 3.0193: the step at 3.0184 started at |F| 4.68e-3 and did
not converge in six calls (raw e47addf08, I1153-dh610/nh/cont384/D3.0184). A lift of the M 320 state at the table's own D starts nearer (rn384: 3.6e-4 at D 3.022, then 1.9e-7
and 1.8e-13) and pairs each M 384 row with an M 320 row at the same D.

Recipe (rn384's, I1153-dh610/rn384): `build_seed_rn.py` (with `rs_exact.py`, main cb6c9ab96's resample, sha256 5209e455...) resamples the converged M 320 state exactly to M 384 on its own
nodes, valley, plan, h and hp; its band-limit and round-trip asserts must pass. `run_lift384.sh D REFD DEADLINE_EPOCH PRED_S` (rn384's `run_rn384.sh`) then runs `i1153/pilot.py`
one call per invocation with `--start_max 0.4 --min_cut 2 --gate_calls 3 --gate_F 1e-3 --tol 1e-12 --tag ln384 --threads 10`, with its branch guard (|Delta - REFD| > 1e-6) and
its small-lam stop, and adds the two stops of `lift_stops.sh` (call N >= 3 with a cut under 100; the iterate's p1 bands above k/M 0.8 at 1e-1 / 1e-1 / 5e-1 or more).
`lift_stops_test.sh` holds their controls (each must fire on the failed D 3.0184 step and not on a converged one).
Code and venv: worktree ~/Source/choptuik-1153-nh (wip/i1153-nh-hold, 50a92af3), venv ~/Source/venv-1153. Forecasts, written before each launch and scored after: `desk_lift384.md`.

Order of the steps: D 3.018 (seed I1153-macm3/nh/nh_D3.0180_M320.npz), then 3.017 (I1153-dh610/nh/nh_D3.0170_M320.npz), then 3.016 (I1153-dh610/nh/nh_D3.0160_M320.npz); cap 5 h each.

| D | seed (M 320 state) | sha256 | Delta (M 320, REFD) |
|---|---|---|---|
| 3.018 | I1153-macm3/nh/nh_D3.0180_M320.npz | 5899706c9e34196ec92ffc53bdb1af39c9fe1e3d40d64ae1b99770d76b958dcb | 2.1783780060146865 |
| 3.017 | I1153-dh610/nh/nh_D3.0170_M320.npz | bd1e29a5aaaff8186bac3c3f96b6b09dd50a8979973d5856fc803f3ba41e65ac | 2.1654596408605538 |
| 3.016 | I1153-dh610/nh/nh_D3.0160_M320.npz | 281ca6878857ca5d338b974398e5ef269e1b7cfc6e3b9355b32764b6fe3afa80 | 2.152213811842759 |

Files: `seed384_from320_D*.npz`, `build_*.log`, `ln384_D*_M384.{json,jsonl,log,npz}` and `_ckpt.npz`, `ln384_D*_pilot.log`, `ln384_D*.{log,exit}`, `ln384_D*_stopped.txt`, `run.out`.
