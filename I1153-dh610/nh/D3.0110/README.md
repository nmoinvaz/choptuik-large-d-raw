# I1153-dh610/nh/D3.0110: D 3.0110 at M 320 on the half-node chart, two starts compared, half step

Machine dh610 (i7-12700). Issue #1153. Order of t5, 2026-12-11 06:05 UTC: build the start two ways and evaluate |F| (max and in the horizon block) of each, one residual each, no Newton, then launch from the smaller.
(a) the parabola through 3.01125r, 3.0115r, 3.0120r with the harmonics k >= 60 of a_h and m_h held at 3.01125's (`march_rn.py --hold_k 60`, tag nh3110);
(b) the cubic through 3.01125r, 3.0115r, 3.0120r, 3.0125r with the same hold (`--z4`, tag nh3110c; pilot.extrapolate_poly, checked by `extrap_check.py` on planted cubics, its two mutations fail).
t5's text for (b), "quadratic through 3.0115r, 3.01125 and the next converged point above", names the three points of (a); the cubic is the reading of "one order higher" (flagged to t5 at 06:06 UTC).
Code: branch wip/i1153-nh-hold of ~/Source/choptuik-1153-nh. Predictions in `desk_nh13.md`, written before the builds.
