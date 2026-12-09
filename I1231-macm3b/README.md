# I1231-macm3b: lifts of D 4.25-5.75 from M 64

Machine: macm3 (MacBook Air M3, 8 cores, 24 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231 (t5's order of 2026-12-09).

- Code: worktree `~/Source/choptuik-i1231m3b` at main b99932915, venv `~/Source/venv-macm3-i1231b` (python3.14, pinned requirements), hp built here (`build.log`, `build_hp.sh`).
- `inputs/list.txt`: "D start_state M1,M2,...", D in the order 4.25, 4.5, 4.75, 5.25, 5.5, 5.75. The start states `m64_D<D>.npz` are copied unchanged from `I775-win/`. `tools/` is copied unchanged from `I1231-dh370/tools/`.
- `desk/`: predictions written before each run, and the results beside them.
- `out/`, `states/`, `run.log`, `push.log`: as in `I1231-dh370/`.

- 2026-12-09: `tools/lowd_lift.sh` edited at t5's order, "--no_dtau_timing)" to "--no_dtau_timing $LIFT_ARGS)" (the unedited copy is `tools/lowd_lift.sh.orig`); `LIFT_ARGS` carries lift's own options (`--kc`, `--ks`, `--nodes`). The tools copy from `I1231-dh370/` is the four-decimal-name version, which is exact for every D here.

## Run 2 (2026-12-09 22:10 UTC)
inputs/list2.txt: D 4.25, 4.75, 5.25, 5.5, 5.75, each from its converged M 96 state, M 128 only (copied to inputs/list.txt, which the wrapper reads; run 1's list is list_full.txt). run_main2.sh: LIFT_ARGS of run 1 plus --it_max=40, LANES 2, THREADS 3, HOURS 5. The solves resume from the checkpoints of run 1 (desk/pilot2_D4.25.md).

## Run 2 stopped by hand, runs 3 and 4 (2026-12-09 23:21 UTC)
t5 stopped the lanes at 23:19:54 UTC: the five M 128 lifts of D 4.75, 5.25, 5.5, 5.75 could not reach 1e-25 in 40 calls. Run 2 got D 4.75 to |F| 1.1e-12 after 39 calls (cut 1.13 per call; the lift was killed in its call 40), D 5.25 six calls without progress (1.3e-13), D 5.5 and D 5.75 did not start. Their M 128 states are the unconverged checkpoints in states/ (*_ckpt.npz, *_fail.npz): not results. Their M 96 states are converged (|F| about 1e-30); the M 64 to 96 changes are in desk/pilot2_D4.25.md. D 4.25 M 128: run 3 (run_d425_run3.sh, 25 calls, resumed at iteration 40) ended at |F| 5.3e-25; run 4 (run_d425_run4.sh, same settings, resumed at iteration 25) is under way. Each run's start is the converged M 96 state with --it_max=25 and THREADS 2.
D 4.25 M 128 converged in run 4 at 23:29 UTC on 2026-12-09 (|F| 8.1e-26 at its floor, 12 calls, Delta(M 128) - Delta(M 96) = -2.628002e-15); state states/lift1231_D4.2500_M128.npz.
