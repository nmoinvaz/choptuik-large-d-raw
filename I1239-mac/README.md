# I1239-mac: the coordinator Mac's loop checks of the solver-loop moves to multisolver

Machine: the coordinator's Mac (macOS 27, Apple M5, native NEON release build of hp), 2026-12-10. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1239

- `pr2/`: PR #1242 (`newton_solve`'s f64 and f64h loops on multisolver 0.5.1), checked at a8f02ad66 (wip on 1c5868899),
  squashed and rebased onto main as 6d3147eb5 with the same hp/src, Cargo files and loop_check.py. Build into a uv venv
  with `hp/build.sh` (`build.log`). From hp/: `loop_check.py --threads=6` (`base.log`): the 12 cases (delta, far, stall,
  calls, refuse, f64, f64h, f64floor, f64retry, dd4, retry, dd4retry) bit for bit, exit 0. Controls, each exit 1:
  `--cases=dd4retry --mutate=ulp` (`ulp.log`, zl 5121 of 5121 words differ) and `--cases=stall --mutate=armijo`
  (`armijo.log`, a different step from record 3). `run.out` is the driver's own log, with the rc of each step.
- `pr2b/`: `newton_solve`'s f64g and f64hg steps refined by multisolver's `gcr::Refined`, checked at 8cdd26e26 (branch
  wip/i1239-newton-loop-gcr, f3c59ae0c with fixups 1c02ef874 and 8cdd26e26). `PREDICTIONS.md` was written before each
  run and records what came out. Run 2 (`build.log`, then `run.sh`, whose `run.out` holds each step's rc): from hp/,
  `loop_check.py --threads=6` (`base.log`): the 12 cases bit for bit, and the four sized cases f64g, f64hg, f64gblock and
  f64gfar with the same steps, the same per-step products and flags and dDelta 0 (bound about 2e-26), exit 0. Controls,
  each exit 1 by its check: `--cases=f64g,f64gfar --mutate=jvp` (`jvp.log`, products [30, 0, 0] against [3, 3, 3]),
  `--cases=dd4retry --mutate=ulp` (`ulp.log`) and `--cases=stall --mutate=armijo` (`armijo.log`). `run1/` is the first
  run at 1c02ef874, whose control `--mutate=gcr_tol` did not fire (the plain f64 step already converges in 3 steps on
  this state) and was replaced by `jvp`.

- `pr4/`: PR 4 of the plan (`lm_solve`'s Levenberg-Marquardt steps on multisolver 0.5.1's `lm`, branch
  `wip/i1239-lm`), checked at 277a6f4c5 (stacked on 33e880646, #1242). `predictions.md` was written before the runs and
  records the change after the first pilot. Build of 4465c852a (`build.log`; the same hp/src and Cargo files as
  277a6f4c5), then each step run with 277a6f4c5's driver.py through `../run_with_driver.py`; `run.out` holds each
  step's rc. From hp/: `lm_check.py --threads=4 --cases=delta` first at multisolver's own tau 1e-3
  (`pilot_delta_tau1e-3.log`, exit 1: 20 LM steps left max |F| at 1.3e-17, no handover), then at LM_TAU 1e-16, the
  Python loop's smallest damping (`pilot_delta.log`, exit 0: 2 LM steps, the same end, dDelta 0). `--cases=far`
  (`far.log`, exit 1): rust 5 LM steps and Newton to Delta 3.445452796165311, the stored root's, but the Python loop
  made 20 LM steps without a handover; `lm_far_diag.py 40` (`far_diag.log`) runs that loop alone for 40 steps: from
  step 4 it takes mu 1e-2 each step, and |F|_2 falls from 4.9e-8 to 3.3e-8 by step 40, with no handover. Controls, each exit 1: `--mutate=jac`
  (`mutate_jac.log`, no handover, Delta 1e-6 off) and `--mutate=state` (`mutate_state.log`, lm_loop's max |F| no
  longer its state's). `pinned_route.py` (`pinned_route.log`): newton_solve on a PinnedSolver (offset 1e-12), engine
  py solves F = c (pinned residual 2.5e-31), engine auto runs the bare Solver.newton_loop and solves F = 0 (pinned
  residual 1.0e-12).

- `stack/`: the release build of 9034e2ecc (`wip/i1239-circle`, the top of the stack 5 > 6 > 7 > 9 > 10, each on
  277a6f4c5), `build.log` and `run.out`. The checks of PRs 5-10 below ran on this build, each from hp/ of its own
  branch's worktree with that branch's driver.py (`../run_with_driver.py`). The later PRs only add Rust code, apart
  from their import lines and PR 9's `held` field in the jet problem of PR 7 (None for `tangent`), so each PR's
  bindings run unchanged.
- `pr10/`: PR 10 (`modecount_circle.circle` on multisolver's `circle::circle`, `wip/i1239-circle`, 9034e2ecc).
  `predictions.md` was written before the run. `circle_check.py` (`circle.log`, exit 0): the 10 planted cases and 6
  alias cases with the same windings, resolved flags and point counts, and zeros apart by at most 4.7e-13 against
  estimates of 2.1e-7 to 2.7e-2. 1054 of multisolver's 1079 evaluations are at the same points as the Python scan's
  (the prediction said all). Control `--mutate=arg` (`mutate_arg.log`, exit 1): all 16 cases differ.
- `pr9/`: PR 9 (`anm_run.coefficients` on multisolver's `anm::series_with`, `wip/i1239-anm`, e49765486).
  `series_check.py --threads=4` (`series.log`, exit 0): z_1..z_8 bit for bit in the cases plain, norefine and held.
  Control `--mutate=kappa` (`mutate_kappa.log`, exit 1): every word of z_1..z_8 differs in all 3 cases.
- `pr5/`: PR 5 (`deflated_newton`'s phases on `Solver.newton_loop` with a basis, multisolver's `subspace::Deflated`,
  `wip/i1239-deflated`, 17277f61f). `predictions.md` was written before the run. `deflated_check.py --threads=4`
  (`deflated.log`, exit 0): cases all (phases all > full, 5 steps each), junk (all > sel, 5 steps each) and far (all >
  full, 6 steps each), each converged on both engines with dDelta 0. Control `--cases=junk --mutate=delta`
  (`mutate_delta.log`, exit 1): the rust run's sel phase is not accepted, Delta left 1e-6 off.
