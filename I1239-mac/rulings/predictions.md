# I1239-mac/rulings: predictions, written before the runs (2026-12-10 ~20:52 UTC)

One build of the six branches together (local integration commit b82486b8b: main bb53ec69d with lm 4538650be, deflated
5b4237c54, subspace c803e6c0a, anm a19b9a1e6, predict 84d1d3414, circle 7ed244709; the integration tree's python.rs and
driver.py hold every line each branch adds, checked line by line). Each check runs from its own branch's worktree with
that branch's driver.py (run_with_driver.py). The observer tuple of newton_loop now has a fifth value only with a basis
(PR 5), so PR 4's driver runs on this build (the previous rerun needed PR 4's own build for that).

## PR 4, lm_check.py with the ruling (judge both engines against the stored root)

The root: newton_solve's Python loop from the stored state lowD_D4.0000_M48 on the case's solver, to tol 1e-27.
- delta: root Delta = the stored one to about 1e-28 relative; rust and py both hand over and converge, each within
  twice its last |dz| (or 1e-28 |Delta|) of the root: they agreed with each other with dDelta 0 before. PASS.
- far: rust hands over after 5 LM steps and converges to the root (Delta 3.445452796165311...). py: printed as the
  known defect (mu 1e-2 every step, no handover in 20 steps), not judged. PASS.
- --mutate=jac (cases delta): rust's LM never moves Delta, no handover: FAIL (fires).
- --mutate=state (cases delta): lm_loop's reported max |F| is not its state's: FAIL (fires).

## PR 5, PR 9, PR 10: scripts unchanged, the same lines as rerun/ (646821af0) apart from the timings

- deflated_check: all, junk, far the same phases and steps, dDelta 0; --mutate=delta fires.
- series_check: z_1..z_8 bit for bit in plain, norefine, held; --mutate=kappa fires (every word differs).
- circle_check: 16 cases with the same windings, zeros at most 4.7e-13 apart; --mutate=arg fires.

## PR 6: pr6/predictions.md. PR 7: pr7/predictions.md.
