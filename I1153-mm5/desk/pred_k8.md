# Order (k8) predictions, written 10:20:36 UTC, before any jvp of k8
Tool: `tools/k8_fine.py` (double-double `Solver.jvp` on the (a) state at M 384, D 3.0220, 14 threads; vectors x_1..4 of the asked-plan run, `out/weak/k7_rn384_D3.0220_M384_X.npz`). It gives |J_plan x_j|, an UPPER bound on sigma_j of that plan's Jacobian (sigma_j <= |J x_j| only for j = 1; for j > 1 it is a Rayleigh-type value of the span), not sigma itself: a weaker direction not in the asked run's span cannot show up. No LU, no weak_subspace.
Plan step counts at M 384 (`out/weak/k8_plans_M384.json`, plan only, already seen): stored 2855, asked (tol 1e-30, hmax 0.05) 3587, "fine" as ordered (tol 1e-31, hmax 0.005) 3829. hmax does not bind: tol 1e-30 with hmax 0.005 is the asked plan, step for step. And tol 10x smaller adds 6.7% steps, so the ordered "fine" plan is nearly the asked one. Added to make the test sharper: "tol40" (tol 1e-40, hmax 0.05) and "bisect" (every step of the asked plan split in two, 2x the steps).
Controls (must reproduce): asked plan |J x_1| = 1.3766e-7 (k7); stored plan |J x_1| = 1.506e-7 (k7_cross json; the 4.816e-7 first written here was the k7 table's transposed cell, corrected 10:27 before any k8 result was used); random unit vector |J r| >= 100 |J x_1| on every plan; `--mutate` (random vectors for x_j) must fail the asked-reproduction control and exit 1.

Predictions (|J x_1| against 1.3766e-7, the bar being 10%):
1. "fine" (tol 1e-31, hmax 0.005): within 3%: 80%.
2. tol40: within 10%: 70%.
3. bisect: within 10%: 65%; 10% to a factor 2: 15%; below 1e-8: 10%; above a factor 2: 10%. Reason: going from the stored to the asked plan (+26% steps, the outer segments 2.6x) moved |J x| by 1.5e-7; if that error falls with a high power of the step, a bisection moves it by far less than 1e-8. If the effect is not a step-size error but a property of the plan's node placement, the bisect can move it as much again.
4. x_2..4 under bisect within 10% of 1.393e-7, 1.697e-7, 1.701e-7: 60%.
Stop rule from t5: any plan with |J x_1| below 1e-8 (the asked plan is not fine enough): stop, report, no k9. If |J x_1| stays within 10% on all three: k9 follows. What the bar does not show: a weaker direction on the finer plan (needs a weak_dir run, 1 h).
Wall: plan 15 s each, 15 jvps at about 1 to 2 min: 20 to 35 min.

## Scored 10:47:51 UTC
Result (`out/weak/k8_fine_M384.json`, log): |J x_1| against 1.3765567870765e-7 on the asked plan: fine (tol 1e-31, hmax 0.005, 3829 steps) 1.3765567870767e-7; tol40 (6915 steps) 1.3765567870767e-7; bisect (7174 steps) 1.3765567870767e-7. x_2..4 equal to 1e-13 on all three too. Random vector 2.1016 on all plans.
1. fine within 3%: right (equal to 12 digits). 2. tol40 within 10%: right. 3. bisect within 10%: right (65% branch, equal to 12 digits, a stronger agreement than I predicted). 4. x_2..4 within 10%: right.
Controls: asked reproduces k7 (right); the stored-plan control printed False in this run because its coded reference (4.8157e-7) was my transposed cell of the k7 table; the stored plan's value 1.505922034199713e-7 equals the k7_cross json's to every digit (script now reads the json); random large (right). `--mutate`: random vectors give 2.54 on stored and asked plans, asked-reproduction fails, exit 1 (`k8_fine_M384_mutated.log`).
Bar (t5): |J x_1| moves by less than 10% on the finer plans: passed (moves by 1e-12 relative). Wall: 15 jvps in 15 min (about 1 min per jvp at 3587 steps, 2 to 5 min at 6915 to 7174).
