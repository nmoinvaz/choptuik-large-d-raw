# I1231-macm3b: lifts of D 4.25-5.75 from M 64

Machine: macm3 (MacBook Air M3, 8 cores, 24 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231 (t5's order of 2026-12-09).

- Code: worktree `~/Source/choptuik-i1231m3b` at main b99932915, venv `~/Source/venv-macm3-i1231b` (python3.14, pinned requirements), hp built here (`build.log`, `build_hp.sh`).
- `inputs/list.txt`: "D start_state M1,M2,...", D in the order 4.25, 4.5, 4.75, 5.25, 5.5, 5.75. The start states `m64_D<D>.npz` are copied unchanged from `I775-win/`. `tools/` is copied unchanged from `I1231-dh370/tools/`.
- `desk/`: predictions written before each run, and the results beside them.
- `out/`, `states/`, `run.log`, `push.log`: as in `I1231-dh370/`.

- 2026-12-09: `tools/lowd_lift.sh` edited at t5's order, "--no_dtau_timing)" to "--no_dtau_timing $LIFT_ARGS)" (the unedited copy is `tools/lowd_lift.sh.orig`); `LIFT_ARGS` carries lift's own options (`--kc`, `--ks`, `--nodes`). The tools copy from `I1231-dh370/` is the four-decimal-name version, which is exact for every D here.
