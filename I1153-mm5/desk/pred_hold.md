# desk/pred_hold: does a held (HOLD, H0) block cover the band-edge rows at M 384? (written 2026-12-10 23:09 UTC, before any computation)

Prediction: NO.
Why:
- The only mechanism in the kernel that holds unknowns is `kfreeze` (pins p1 harmonics k > kfreeze to zero and drops the matching of p's harmonics at the
  horizon block, model.rs Ctx::freeze) with `match_node`. The metas of the M 320 and M 384 states, nh 3.0140 and rn 3.022, read kfreeze None, match_node None:
  nothing is held at M 320 or at M 384. All 4 (K + 1) M + 1 unknowns are free (nh K = 21: 33793 at M 384; rn K = 20: 32257), Delta included. I found no `HOLD` or
  `H0` in hp/ (grep of *.py, *.rs, notes): if they name something in a branch I do not have, I cannot test that.
- The seed's residual sits in segment blocks 5-7 (x 0.0013 to 0.02), whose rows are collocation rows of free unknowns. Blocks 8-21 of F are below 1e-3 in the earlier diagnosis; I have not yet read the horizon block's.
Then the table, per state: (1) held unknowns: none, so held-row max and 2-norm are 0 (empty set); free rows = all.
(3) The exact Newton step has F.J dz / |F|^2 = -1 identically. The f64 step's dz solves J_f64 dz = -F, so F.J dz / |F|^2 = -1 + O(|J - J_f64| |dz| / |F|).
- nh 3.0140 M 384: slope between -1 and +0.5, point guess -0.2 (the line search found no decrease down to lam 1/1024 with both Jacobians, so the slope must be
  within about 1e-3 of zero or positive, or the model must fail at tiny lam; the first is my pick: -0.01 to +0.5).
- rn 3.022 M 384: -0.99 to -1.0 (it descended).
- |F + J dz| / |F|: nh near 1 (0.5 to 2), rn at most 1e-2.
- Where an ascent comes from, by unknown section (centre, nodes of the valley, other nodes, horizon, Delta): the contribution of the nodes at x 0.005 and 0.02 and of the
  valley segment's rows, not the horizon's.
If instead the slope is about -1 at nh, the step is a descent direction at first order and the line search failure comes from F(z + lam dz) failing to follow
its linearization at lam <= 1/1024 (a residual that is not smooth at 1e-3 relative: plan, segment step count or tilt margin changing with z).
