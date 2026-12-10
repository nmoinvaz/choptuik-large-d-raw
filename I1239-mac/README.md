# I1239-mac: the coordinator Mac's loop checks of the solver-loop moves to multisolver

Machine: the coordinator's Mac (macOS 27, Apple M5, native NEON release build of hp), 2026-12-10. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1239

- `pr2/`: PR #1242 (`newton_solve`'s f64 and f64h loops on multisolver 0.5.1), checked at a8f02ad66 (wip on 1c5868899),
  squashed and rebased onto main as 6d3147eb5 with the same hp/src, Cargo files and loop_check.py. Build into a uv venv
  with `hp/build.sh` (`build.log`). From hp/: `loop_check.py --threads=6` (`base.log`): the 12 cases (delta, far, stall,
  calls, refuse, f64, f64h, f64floor, f64retry, dd4, retry, dd4retry) bit for bit, exit 0. Controls, each exit 1:
  `--cases=dd4retry --mutate=ulp` (`ulp.log`, zl 5121 of 5121 words differ) and `--cases=stall --mutate=armijo`
  (`armijo.log`, a different step from record 3). `run.out` is the driver's own log, with the rc of each step.
