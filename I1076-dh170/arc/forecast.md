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

# forecast for step 4, written 2026-12-23 07:25 UTC before the first loops run

Cost: a piece of arc is 30 to 60 points at 1.5 s per point on 4 processes, about 1 minute. Twelve segments of the 3 x 3 grid
with 2 to 4 pieces each: 30 to 60 minutes for the discovery on SW and SE alone, if no piece runs away. The interior check
(6 points x about 20 seeds) about 20 minutes.

Result (SW, SE): the roots over each grid node are 2 (R, L) at the mid-line nodes (3.7873456, 0.20654 and 0.25654), 2 at the
SW corner (the R root and the det < 0 root that the east arc leaves the box with), and 1 or 2 at the others. I expect each
quarter's boundary to be one closed curve running through both bubbles of the south edge (65%), a closed curve that closes
to 1e-8 with every step under the rules (80% given that), and a signed count of 0 for SW (60%), because the R sheet alone
has none in NW and the L roots lie in the same region as the R roots. I cannot forecast SE: its east edge was never valued.
Not forecast with a number: whether the fold line reaches NW (t5's point 4): the fold west of the row (3.7395) has det J_3 > 0
at the stored R values at wf 0.20654 and the stored R rows above it have det > 0, so the fold line is more likely
below wf 0.2190 (60%).
STOPPED 10:34 UTC (date -u) after 110 pieces; roots per node 22 18 23 23 10 9

Interior check forecast (10:36 UTC, written at launch): SW, 3 interior points (the first three of six), 90 s per lift. Roots per
point about 10 to 20 (the nodes have 22). I expect most lifts to reach an edge and lie on a piece (70%); some to time out at 90 s
(these count as not resolved); no closed bubble (75%). Run time about 30 to 45 min.
