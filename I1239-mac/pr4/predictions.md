# PR 4 (lm_solve on multisolver's Levenberg-Marquardt): predictions, written before the run

State: hp/data/lowD_states/lowD_D4.0000_M48.npz (D 4, M 48, 9 nodes, n = 1921), planned from itself
(Solver.plan(z, 1e-32, 0.05)). tol 1e-27, newton_after 1e-22 (the callers' value), it_max 20.

- `lm_check.py --threads=4` (cases delta: Delta + 1e-6; far: Delta + 1e-2): exit 0.
  - py: its first LM step keeps mu = 0 (Gauss-Newton, Newton's step), so it reaches |F|_2 < 1e-22 in 2-3 LM steps,
    then Newton (newton_solve, engine auto, on multisolver's Armijo loop) converges in 1-2 steps.
  - rust: multisolver's mu starts at tau 1e-3 times diag(G) and shrinks by about 1/3 per accepted step, so its steps
    contract linearly at first: 3-6 LM steps to max |F| <= 1e-22, then the same Newton.
  - both end converged; final Deltas within 2 x the larger last |dz| (or 1e-28 |Delta|); lm_loop alone reports the
    max |F| of the state it returns, bit for bit.
- `--cases=delta --mutate=jac` (rust engine with the Jacobian's Delta column zeroed): exit 1. Its LM steps never move
  Delta, so max |F| stays near |dF/dDelta| 1e-6 and it never reaches the handover: end "lm" against "converged".
- `--cases=delta --mutate=state` (lm_loop's returned Delta moved one ulp before its residual is measured): exit 1, the
  max |F| of the moved state is not the one lm_loop reported.
- Cost: unknown before the pilot. The py LM forms 8 LUs of G + mu^2 diag(G) per step (n = 1921), the rust LM one per
  trial. The delta case runs first and alone, as the pilot.

## Rerun, 2026-12-10 17:25 UTC (after the pilot at multisolver's tau 1e-3 failed)

The first pilot (`pilot_delta_tau1e-3.log`) failed: from mu 1e-3 multisolver's LM made 20 steps and left max |F| at
1.3e-17, above newton_after 1e-22, so it never handed over. Its prediction ("3-6 LM steps") was wrong for that start.
lm_loop now starts at LM_TAU = 1e-16 (the Python loop's mu 1e-8, squared). The rerun pilot (`pilot_delta.log`) passed
with 2 LM steps. Predictions for the rest, unchanged in their criteria:

- far (Delta + 1e-2): rust LM 3-10 steps, then Newton; both converge; dDelta within 2 max last dz.
- --mutate=jac: the Delta column zeroed, LM cannot move Delta, no handover: FAIL (exit 1).
- --mutate=state: lm_loop's returned Delta one ulp up, its fn[-1] no longer the max |F| of the state: FAIL (exit 1).
- pinned_route.py (newton_solve on a PinnedSolver with offset 1e-12, engines py and auto): py solves F = c (pinned
  residual near 1e-27, bare residual near 1e-12); auto, routed on hasattr(s, "newton_loop"), solves F = 0 (pinned
  residual near 1e-12): the routing in main ignores the wrapper.
