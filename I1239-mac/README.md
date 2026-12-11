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
- `pr6/`: PR 6 (`weak_subspace` and kin on multisolver's `subspace::weak_subspace`, `wip/i1239-subspace`, 4b0a872c5),
  held. `predictions.md` was written before the run and before the diagnostic. `subspace_check.py --threads=4`
  (`subspace.log`, exit 1) and its control `--mutate=lu` (`mutate_lu.log`, exit 1). `subspace_diag.py`
  (`subspace_diag.log`) takes the check apart. dd: measured as ||(I - Qa Qa^T) Qb||_2 the sines are 5e-16 to 1.1e-10
  for k 1-4, within their bounds; the check's 3.9e-8 and 5.8e-8 are the f64 floor of its sqrt(1 - c_min^2). qd (T81
  conv_pin7, D 72.8, M 32): the singular values come in near-degenerate pairs (relative gaps 1.4e-12, 2.6e-10, 3.8e-8
  and 5.0e-6 inside the pairs 1-2, 3-4, 5-6, 7-8; sigma_1 1.8e-24, sigma_8 1.9e-16). The spans of whole pairs agree
  (sines 1.4e-15, 1.5e-15, 4.9e-12, 2.1e-15 at k 2, 4, 6, 8), the split inside a pair does not (sines 2.5e-4, 1.1e-7,
  2.0e-4, 0.30 at k 1, 3, 5, 7), and sigma_7-8 differ by 1.6e-6 and 9.4e-6 relative, where (sigma_8 / sigma_1)^2 =
  1.2e16 reaches 1/u. The check's bound has no rounding term, so it asks for the split inside a pair to 1e-10.
- `pr7/`: PR 7 (the predictors on multisolver's `predict`, `wip/i1239-predict`, ace58a5eb), held.
  `predictions.md` was written before the run and before the diagnostic. `predict_check.py --threads=4`
  (`predict.log`, exit 1): lagrange, hermite and lagrange_q within their bounds (worst rust error over bound 0.97,
  0.98, 0.0025), tangent (D 4, M 48) ratio 4.0002 with e(1e-4) 1.9e-7, refine 1 moving it by 0; tangent_q (T81
  conv_pin7, D 72.8) e(1e-4) 2.8e41, ratio 65.9. Controls, each exit 1: `--mutate=ulp` (`mutate_ulp.log`) and
  `--mutate=kappa` (`mutate_kappa.log`). `tangent_q_diag.py` (`tangent_q_diag.log`): the differenced dF/dD meets the
  jet's as h^2 (relative 8.9e-3, 8.9e-5, 8.9e-7, 8.9e-9, 8.8e-11 at h 1e-8 to 1e-12; not converged at 1e-7 and above),
  so the jet's dF/dD is right. The tangent from the difference stays far off at every h: max |t| 1.1e19 at the
  driver's h 1e-10 against rust's 2.5e-3, its error falling as h^2 from 4.5e21 times max |t_rust| there. J's
  singular values down to 1.8e-24 (pr6) amplify the difference's h^2 error, so on this state a central difference
  cannot be the tangent's reference.
- `rerun/`: every check again after the stack was rebased onto main 0c3698db6 (#1247 merged, with multidouble 7.3.0
  and multishoot 7.1.0; multisolver stays 0.5.1; the stack's hp/src/python.rs, hp/python and scripts byte-identical).
  `predictions.md` was written before the build. Release build of 61a9e9dc2 (`build.log`, `run.out`), then from
  each branch's worktree with its own driver.py: `pr10/`, `pr9/`, `pr6/`, `pr7/` and `pr5/` hold the same results
  as the first run, line for line apart from the timings (the same exits, controls firing). `pr4/` on that build
  is void: PR 4's driver.py unpacks `newton_loop`'s observer tuple as 4 values and PR 5's kernel gives 5
  (`pr4/tuple_probe.log`, ValueError), so every handover to Newton failed (`pr4/lm.log`); the run was stopped.
  `pr4own/`: PR 4 on a build of ce73e5ba8 itself (`build.log`, `run.out`): `lm_check.py --threads=4` (`lm.log`,
  exit 1) with delta within the bound and far failing on the Python side as in the first run, the same numbers;
  `--mutate=jac` and `--mutate=state` exit 1 and `pinned_route.py` as before, each log the same as the first run's
  apart from the timings.
- `rulings/`: PRs 4-10 again after the coordinator's rulings, on one release build of b82486b8b (a local integration
  commit: main bb53ec69d with the six branches; `build.log`, `run.out`). `predictions.md` was written before the runs.
  Each check runs from its own branch's worktree with that branch's driver.py.
  - `pr4/` (`wip/i1239-lm`, 4538650be; both engines judged against the root, newton_solve's Python loop from
    `lowD_D4.0000_M48` to tol 1e-27, Delta 3.445452796165311): `lm_check.py --threads=4` (`lm.log`, exit 0): delta,
    rust LM 2 + Newton 2 and py LM 3 + Newton 1, each converged at the root (Delta - root 0, bound 8.0e-25); far, rust
    LM 5 + Newton 2 at the root, py 20 LM steps without a handover, 3.4e-8 off (the known defect, printed, not judged).
    Controls, each exit 1: `--mutate=jac` (`mutate_jac.log`, no handover, Delta 1.0e-6 off) and `--mutate=state`
    (`mutate_state.log`, lm_loop reports max |F| 1.5e-24 where its state has 1.1e-16). `pinned_route.py`
    (`pinned_route.log`, exit 0): py and auto both solve F = c on a PinnedSolver (2.5e-31), the same z, and engine
    rust on the wrapper is refused.
  - `pr9/` (`wip/i1239-anm`, a19b9a1e6): `series_check.py --threads=4` (`series.log`, exit 0): z_1..z_8 bit for bit in
    the cases plain, norefine and held; control `--mutate=kappa` (`mutate_kappa.log`, exit 1), every word of z_8
    differing in all 3 cases.
  - `pr10/` (`wip/i1239-circle`, 7ed244709): `circle_check.py` (`circle.log`, exit 0) and its control `--mutate=arg`
    (`mutate_arg.log`, exit 1, all 16 cases differ), each line the same as `rerun/pr10/`'s apart from the timings.
  - `pr5/` (`wip/i1239-deflated`, 5b4237c54): `deflated_check.py --threads=4` (`deflated.log`, exit 1): all 3 cases
    end on the rust engine with "ValueError: not enough values to unpack (expected 5, got 4)". 5b4237c54 made
    newton_loop pass its observer the merit only with a basis, and deflated_newton's phase 'full' passed none; the
    defect went into main as 3537f5b4e and is fixed in `dfix/`. Control `--cases=junk --mutate=delta`
    (`mutate_delta.log`, exit 1): both its phases have a basis, so it ran and fired for its own reason (the rust sel
    phase not accepted, Delta 1e-6 off).
  - `pr6/` (`wip/i1239-subspace`, 9f6bfccb0; the check now compares cluster spans by the projection sine,
    ||(I - Qa Qa^T) Qb||_2, and singular values): `subspace_check.py --threads=4` (`subspace.log`, exit 0): dd sines
    6.7e-16 to 1.1e-10 at k 1-4, qd (T81 conv_pin7, D 72.8, the near-degenerate pairs as clusters 1-2, 3-4, 5-6, 7-8)
    sines 3.0e-15 at k 2, 4, 6, 8, every one within its bound. Control `--mutate=lu` (`mutate_lu.log`, exit 1).
    `sigma_diag.py` (`sigma_diag.log`): numpy's f64 eigh of the Gram matrix squares its condition, so on the Python
    path's basis sigma_7 and sigma_8 are 1.6e-6 and 9.4e-6 off the reference (rust, w 12, 24 iterations), and on
    rust's basis 5.7e-5 and 2.1e-2; a 40-digit eigh of the same Gram matrix and an SVD of J^-T Q without the Gram
    matrix both meet the reference to about 1e-15 (2.6e-13 for the Python basis' f64 SVD), as rust does.
  - `pr7/` (`wip/i1239-predict`, dabc36299; tangent_q now judged by its dF/dD at h 1e-11 and 5e-12):
    `predict_check.py --threads=4` (`predict.log`, exit 0): lagrange, hermite and lagrange_q within their bounds
    (worst rust error over bound 0.97, 0.98, 0.0025), tangent ratio 4.0002, tangent_q's dF/dD ratio 4.0000 with
    e(1e-11) 8.9e-9 and tangent_q equal to -qlu_solve(g_jet). Controls, each exit 1: `--mutate=kappa`
    (`mutate_kappa.log`, ratio 1.0000) and `--mutate=ulp` (`mutate_ulp.log`).
- `dfix/`: the fix of deflated_newton's phases without a basis (branch `wip/i1239-deflated-fix`, eaf5345ea on main
  1c83d81e6: every phase gets a basis, an (L, 0) array in 'full'; `_loop_g` checks the observer's tuple length).
  `predictions.md` was written before the runs. `part1/`, on the installed release build of b82486b8b (its
  newton_loop, DeflSrc, rnorm_dd and every file of hp/src but python.rs are main's, byte for byte), with the fix's
  driver.py: `deflated_basis_check.py --plain --out` (`plain_out.log`, 4 steps to max |F| 4.3e-30, no basis) and
  `--compare` of an (L, 0) basis against it (`empty_cmp.log`, exit 0, the same record word for word); its control
  `--mutate=basis` (`mutate_basis_cmp.log`, exit 1, 0 steps, no_decrease); `empty_new.json` and `mut_new.json`, the
  records for part 2. `deflated_check.py --threads=4` (`deflated.log`, exit 0): the 3 cases converge on both engines,
  each line the same as `rerun/pr5/`'s apart from the timings; its control `--cases=junk --mutate=delta`
  (`mutate_delta.log`, exit 1).
  `part2/`: a release build of 4c9b283c4 (main before 3537f5b4e; its newton_loop takes no basis; `build.log`), then
  from the fix's hp/ with 4c9b283c4's driver.py: `deflated_basis_check.py --compare=part1/empty_new.json`
  (`empty_cmp.log`, exit 0): the loop without a basis on that kernel has the same record, word for word, as the loop
  with the (L, 0) basis on part 1's kernel (4 steps, max |F| 4.3e-30); its control `--compare=part1/mut_new.json`
  (`mut_cmp.log`, exit 1: 4 steps against the control's 0).
- `pr6fix/`: #1255's review fixes (`wip/i1239-subspace` 96c8c5e0f: seeds the binding cannot take go to the Python
  iteration, nonpositive singular values refused, the seed tests and the controls sign and seed), on the installed
  release build of b82486b8b, with that branch's driver.py. `predictions.md` was written before the runs.
  `subspace_check.py --threads=4` (`subspace.log`, exit 0): the numbers of `rulings/pr6/`, and seed None and a
  Generator run in the auto engine and are refused by the rust engine in both cases. Controls, each exit 1:
  `--mutate=sign` (`mutate_sign.log`, singular values not positive, rel 2.0 at every checked k), `--mutate=seed`
  (`mutate_seed.log`, TypeError for seed None and a Generator in both cases) and `--mutate=lu` (`mutate_lu.log`,
  sines 2.5e-2 to 9.6e-1).
- `upstream/`: PRs 3 (`newton_qd` on multisolver's ladder), 8 (`newton_od`'s plain path), 9's given z_1 and 11
  (multishoot's team), rebased onto main 908030e76 (multisolver 0.6.0, multishoot 7.2.0): one release build of the
  integration commit 4cc67bbb5 (`build.log`; a first build of 3b99f12a4 on an older main was stopped before any check,
  `build_3b99f12a4_stopped.log`), each check from its branch's worktree with that branch's driver.py.
  `predictions.md` was written before the runs and revised four times before any check. `pr11/`: `team_check.py`
  (`team.log`, exit 0, bit for bit); control `--mutate=ulp` (`mutate_ulp.log`, exit 1). `pr9g/`: `series_check.py`
  (`series.log`, exit 0, all four cases bit for bit); control `--mutate=kappa` (`mutate_kappa.log`, exit 1, all four
  cases). `pr8/`: `newton_od_check.py` (`newton_od.log`, exit 0: both engines 3 steps to 9.8e-60 of the planted root);
  control `--mutate=offset` (`mutate_offset.log`, exit 1). `pr3/`: `newton_qd_check.py` (`newton_qd.log`, exit 0: far
  bit for bit; F, all and sel within their bounds, but all and sel did not converge in either engine, against the
  prediction); control `--cases=far,sel --mutate=state` (`mutate_state.log`, exit 1 from far only: in sel the mutated
  run also stops without converging, so the control does not fire there). `pr3/diag/`: the cases all and sel again with the
  Python iteration's directions in both engines (`pybasis.py`, `pybasis_all_sel.log`, exit 0): neither converges there
  either, so multisolver's basis is not why they stop.
  `pr3b/`: the check with F, all and sel moved to a second stored state (`wip/i1239-newton-qd` 1d54d2778;
  `predictions.md` before each run). With deflated_check's D 4 state (L 1921) far matched again but F had no line
  after 21 min, stopped (`newton_qd.log`); a pilot at D 30 (`pilot/`) did not converge in all. `run2/`: the D 4
  run again, detached, then its control.
