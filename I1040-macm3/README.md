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

The venv first lacked mpmath (the driver imports it): those three runs stopped at import (`setup_fail/`); mpmath 1.3.0
and gmpy2 2.3.2 were installed (numpy 2.5.5), and the runs were made again.

## Runs 0 and 1: the check of 733c7da8, unchanged (2026-12-19 00:21-00:24 UTC)

Each run starts only after CPU use stayed under 10% of the 8 CPUs for 20 s (`run_1040.sh`, `wait-arriba cpu`); 3-5%
busy before each. Readings by `analyze_1040.py` (its output is `analysis_base.txt`).

| run | command | exit | expected | failing checks |
|---|---|---|---|---|
| 0 | `--reps=3 --threads=4` | 1 | 0 | 2, 4, 6 |
| 0 | `--reps=2 --threads=4 --mutate=drop` | 1 | 1, check 1 | 1, 6 |
| 1 | `--reps=10 --threads=4` | 1 | 0 | 6 |

- **H1 holds on macm3.** The same columns slowed through the run: run 1's dense second entry went 1.578, 1.607, 1.720,
  ..., 1.852, 1.847 s (spread +17.3%), and its CPU seconds with it (5.93 to 7.02 CPU s, +18.3%). Each call's ratio of
  CPU to wall seconds stayed fixed (3.75-3.79 dense, 3.93-3.96 block), so CPU seconds follow the machine's speed (this
  fanless laptop slows under sustained load) and do not cancel it. The old check's block closure then drifts with the
  call's place in the run, +14.0% at rep 0 to -7.5% at rep 9, and its median over 3 calls is -6.4% (run 0).
- **H2 holds.** At a fixed speed the carry is biased by the calls' mean parallelism: P_dense / P_block - 1 = -4.0%
  (run 1) and -5.0% (run 0); on win2's log -13.1%, on dh610's +2.6%.
- **H3 does not hold on macm3.** Every dense call left 0.0001 s outside its entries, after a dense call or after a
  block call alike (5 and 5 in run 1). Freeing a dense LU costs nothing measurable here, so win2's 0.0475 s gap and
  dh610's 0.0098 s stay unexplained by this test.
- **Neighbouring calls agree.** A block call's wall less its entries against the dense call of its rep (the call next
  to it): -5.0%, +2.8%, -1.1%, +1.0%, -1.2%, +0.7%, -0.6%, +0.1%, -0.3%, +0.5% (run 1; median -0.1%, sums -0.3%).
  The signs alternate with the order block, dense / dense, block, as a slow drift makes the second call of a pair the
  slower one. Neighbouring calls of one kind differ by at most 1.8% (dense) and 3.0% (block).
- **Check 6 failed in all three runs** (+10.6%, +9.7%, +6.8%): it compares the loop's step, made at the end of the
  run, with the CPU-carried median of all dense calls; against the run's last dense call its t_jac is -1.1% (run 0)
  and +0.9% (run 1) off.

## Hypotheses and predictions for the revised check (written before its runs)

The revised `hp/step_timing_check.py` (branch `wip/i1040-timing` ec53f2c7) compares each block call with the dense
call next to it in wall seconds, without CPU seconds; makes one untimed block and dense call first; frees the stored
LU before each timed call by a call of its own (`Solver.set_horizon_alpha(0)`); brackets the loop's step (check 6) by
two dense calls; adds check 7 (a dense call that frees a dense LU holds that release outside its entries); and judges
checks 2, 4 and 6 by the bar only where neighbouring calls of one kind differ by at most the bar, else fails them only
past the bar plus that change and exits 2 for a smaller difference.

Predictions on macm3, 4 threads, quiet as above:
- `--reps=5`, three runs in a row: exit 0 each; neighbouring calls within 5% (judged); checks 2 and 4 within 2% of 0,
  check 6 within 2%; check 7 passes with a release under 0.001 s.
- `--reps=2 --mutate=drop`: exit 1, checks 1 and 7 fail (the dense factorization is 6.0-6.3% of a dense call, the
  dropped amount), the others pass (check 2 moves by the block factorization's 1.2% of a block call).
- `--reps=2 --mutate=fill`: exit 1, checks 4 and 6 fail (t_fill is under 0.1% of C), the others pass.

## Runs 2-4: the revised check at ec53f2c7 (2026-12-19 00:28-00:32 UTC)

| run | command | exit | expected | failing checks |
|---|---|---|---|---|
| 2a | `--reps=5 --threads=4` | 0 | 0 | none |
| 2b | `--reps=5 --threads=4` | 0 | 0 | none |
| 2c | `--reps=5 --threads=4` | 0 | 0 | none |
| 3 | `--reps=2 --threads=4 --mutate=drop` | 1 | 1, checks 1 and 7 | 1, 7 |
| 4 | `--reps=2 --threads=4 --mutate=fill` | 1 | 1, checks 4 and 6 | 4, 6 |

Every prediction held. Runs 2a-2c: neighbouring calls of one kind within 2.38%, 1.72% and 2.69% (judged); check 2
+0.35%, +0.35%, -0.32%; check 4 -0.28%, -0.28%, +0.38%; check 6 -0.40%, -0.22%, -0.15%; check 7 passes, the release
printed as 0.0000 s. Run 3: checks 1 (6.31%) and 7 (+6.10%) fail, check 2 -0.38%. Run 4: checks 4 (-97.15%) and 6
(-94.51%) fail.

## Predictions for runs 5 and 6 (88502663: the tau control, releases in milliseconds)

Check 2 had no runnable control: drop moves it by the block factorization's 1.2% only, and its other one is a build
before #523. `--mutate=tau` runs the block calls with `jac_mutate=1` (their f64 lanes leave out the tau derivative), so
their Jacobian is cheaper than the dense calls' C by the tau derivative's share of the columns. That share was 24-46% at
M 160-192 (notes/HIGH_M.md section 4, builds before #523); at M 80 it is not measured.
- Run 5, `--reps=2 --threads=4 --mutate=tau`: exit 1 with checks 2 and 4 failing, the block closure positive by the
  share (entries + C exceed the wall). If the share at M 80 is under 5%, the control does not fire at this state.
- Run 6, `--reps=5 --threads=4`: exit 0 as runs 2a-2c, with every release under 1 ms.

## Runs 5 and 6 at 88502663 (2026-12-19 00:34-00:35 UTC)

| run | command | exit | expected | failing checks |
|---|---|---|---|---|
| 5 | `--reps=2 --threads=4 --mutate=tau` | 1 | 1, checks 2 and 4 | 2, 4 |
| 6 | `--reps=5 --threads=4` | 0 | 0 | none |

Both predictions held. Run 5: without the tau derivative the block calls' wall less entries is 1.245 s against the
dense pair's 1.604 s (rep 0), so check 2 reads +26.47% and check 4 -26.38%; check 6, whose loop step is not mutated,
-0.28%. The tau derivative is about 22% of the columns at M 80. Run 6: neighbouring calls within 1.45%, checks 2, 4 and
6 at +0.42%, -0.35% and -0.30%; freeing a dense LU (two 5121 x 5128 arrays of f64) took 0.003-0.004 ms and a block LU
0.015-0.018 ms, so on macOS the release costs nothing a timing can see.

## What is left open

- H3 on Linux and Windows: whether the 0.0475 s (win2) and 0.0098 s (dh610) that dense calls freeing a dense LU held
  outside their entries are that release. The revised check's check 7 measures it on any machine; macOS frees in
  microseconds and cannot test it.
- The revised check has not run on win2, where neighbouring calls differed by up to 48% (dense, 0.94 then 1.39 s): its
  gate would leave checks 2, 4 and 6 not judged there (exit 2) unless the machine repeats better.

Files: `run_1040.sh` (one run: quiet gate, header, exit line), `runs_base.sh`, `runs_rev.sh`, `runs_rev2.sh` (the
runs in order), `analyze_1040.py` (the readings above; `analysis_base.txt`, `analysis_rev.txt`), `exits_1040.txt`, one
log per run, `setup_fail/` (the three runs without mpmath).

## The commits

The runs name the commits they ran: 733c7da8 (main), ec53f2c7 and 88502663 (kept at `wip/i1040-timing-runs` of the
code repository). The branch `wip/i1040-timing` squashes them: its b0e59169 holds the same `hp/step_timing_check.py`
as 88502663 (no difference), and 059dd687 adds the notes (notes/HIGH_M.md sections 1.2 and 4).

The build: `build/build1040.sh` made the venv and ran `hp/build.sh` (2026-12-18 23:50:48 to 2026-12-19 00:17:22 UTC,
exit 0, `build/build1040.log`): hpkernel neon, multidouble's Python package at 40c4a553 (hp/pyproject.toml).
