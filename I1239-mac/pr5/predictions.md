# PR 5 (deflated_newton's phases on newton_loop with a basis, subspace::Deflated): predictions, written before the run

State: hp/data/lowD_states/lowD_D4.0000_M48.npz (D 4, M 48, n = 1921), planned from itself. w 24, tol 1e-27.

- `deflated_check.py --threads=4` (cases all, junk, far): exit 0.
  - all (Delta + 1e-6): phase 'all' converges in 2-4 steps or stalls into 'full'; both engines the same phases,
    converged, Delta within 2 |dDelta_est| + 1e-28 |Delta| (expected apart by about 1e-20 or less).
  - junk (junk_only): 'all' then 'sel'; both end converged or both accepted at the stall, the same way.
  - far (Delta + 1e-3): more steps, damped at first; same end and phases.
- `--cases=junk --mutate=delta`: exit 1. Delta's direction in the basis freezes Delta at +1e-6, so the rust run's
  'sel' phase stalls with a Delta correction near -1e-6 and is not accepted, where py's converges or is accepted.
- Cost: each case runs a few Jacobians and LUs at n = 1921 per engine; minutes, not hours.
