# I1040-macm3: step_timing_check.py on a quiet Mac, the cause of its failures and the revised check

Machine: macm3 (MacBook Air M3, 4 performance and 4 efficiency cores, 8 threads, 24 GB, macOS 26.3.1), Python 3.14.3.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1040

hp built by `hp/build.sh` (CARGO_PROFILE_RELEASE_STRIP=false, nice 10) in the new venv `~/Source/venv-1040`, from the
worktree `~/Source/t5-1040` of main 733c7da8: multidouble 10.4.0, multishoot 10.2.0, multisolver 0.9.2 (hp/Cargo.toml).
State: the check's default, `hp/data/lowD_states/highm15_D3.7000_M80.npz` (M 80, N 5121). 4 threads, `nice -n 10`.

## Hypotheses and predictions, written before the runs (2026-12-19)

From the stored logs of `I1040-win2/` (quiet, failed checks 1, 2, 4) and `I1040-dh610/` (loaded, failed 2, 4):

- **H1, the CPU-seconds premise.** The check carries the Jacobian's time C from the dense calls to the block calls
  through each call's ratio of wall to process CPU seconds, on the premise that the same work takes the same CPU
  seconds. On win2, quiet, the dense calls' C in CPU seconds (second entry times cpu / wall) was 3.19, 4.17 and
  5.09 s for the same work, +60% from first to last. So the premise fails without load, and a median over three such
  values is 20% off two of three block calls: that is checks 2 and 4 (-21.6%, -21.3%). Prediction for macm3: if the
  dense calls' C in CPU seconds spreads (max / min - 1) by more than 10% over the dense calls of a run, H1 holds here
  too; if it stays within 5% over at least 10 dense calls, the premise holds on macm3 and the win2 failure is that
  machine's.
- **H2, a structural bias of the carry.** C_b = C_d (cpu_d / wall_d) (wall_b / cpu_b) assumes the Jacobian runs at
  each call's mean parallelism. The block and dense calls differ in their other parts (the dense LU is parallel and
  large; the staircase LU is a chain of small steps), so their mean parallelisms P = cpu / wall differ even at a fixed
  speed. Prediction: on calls that agree in speed, the block closure's offset is about (P_d / P_b)(C_d / R_b) - 1, where
  R_b is the block call's wall less its four entries.
- **H3, the release of the stored LU.** newton_mixed replaces the solver's stored LU after its four timers stop
  (`self.lu = Some(lu)`, hp/src/python.rs), so the previous call's LU is freed inside the call and outside every
  entry. After a dense call that is two n x ld arrays of f64 (about 420 MB at N 5121). Check 1 failed on win2 only on
  the dense call that follows a dense call (the check alternates block, dense / dense, block), 0.0475 s of 1.895 s
  against 0.003-0.008 s on the others; dh610's largest dense gap was the same call. Prediction for macm3: the dense
  calls that follow a dense call have a larger wall less entries than those that follow a block call, by about the time
  of a separately timed release of a dense LU (`Solver.set_horizon_alpha(0)`, which drops the stored LU and changes
  nothing else at the default 0). If the two kinds of dense call show the same gap, H3 is disproved.

Run 0 is the check unchanged at 733c7da8 (`--reps=3`, then the control `--mutate=drop --reps=2`), run 1 the same
check at `--reps=10`, whose alternation gives 5 dense calls after a dense call and 5 after a block call.
