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
