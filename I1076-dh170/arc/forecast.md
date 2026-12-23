# forecast, written 2026-12-23 07:15 UTC before the first real run

Cost: one residual evaluation is 0.23 s (measured), so a Jacobian (7 evaluations) is 1.6 s on one process and a corrector
step of the arc about 3 iterations, 5 s per point on one process, 1.5 s on 4. A control or a pilot is minutes, not hours.

Control (row 0.24404321, R root, A 3.7873456 +-0.03125): reproduces the 8 stored values to 1e-9: 60%. The risk is the
corrector's tolerance: the rounding noise of r_3 is about 3e-5 against Jacobian entries of 1e6, so x is good to 1e-11 only
if noise_3 is near that; if the stored values (found by `_refine3`) differ from the arc's by 1e-9 to 1e-8 I report the number.

Pilot (row wf 0.20654321, from both gap ends): both ends are folds: 60% (t5's 70%, lowered because det J_3 was positive and
smin/smax only 0.027 to 0.052 at the last valued points, and a ratio that small at A 3.7395 against 0.43 at 3.747 does
look like a fold within 0.003 in A, but the sign of det J_3 at the end has not been seen to change). If a fold: the t
component of the tangent changes sign within 0.003 in A of the last valued point. The curve then comes back as a third root
at the same A, with F_3 farther from both L and R than they are from each other (|F_3(L) - F_3(R)| 0.05). Time of a pilot
leg: under 10 minutes.
