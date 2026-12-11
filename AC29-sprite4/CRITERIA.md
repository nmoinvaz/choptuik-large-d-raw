# Criteria for agent-comms #29 (Yahil family in gamma), written 2026-12-11 06:55 UTC, before any numerical run

Variables: tau = -t, y = r/(Kt^(1/2) tau^(2-g)), rho = R(y)/(2 pi G tau^2), u = Kt^(1/2) tau^(1-g) U(y),
w = (2-g) + U/y, Kt = K (2 pi G)^(1-g).  At g = 1 these are lp_core's (R, w, y).

C1 symbolic. The (R', w') system derived by sympy from the PDEs (continuity, momentum, Poisson with the Lagrangian
   mass identity) reduces at g = 1 to lp_core.rhs, difference simplifies to 0. Control: a wrong gravity coefficient
   or a wrong pressure coefficient must give a nonzero difference.  Exit 0 only if both hold.
C2 planted. The gamma-code at g = 1 (not lp_core) reproduces y* and rho0 of the pilot (notes/HARMONY.md,
   solver/harmony/larson_penston/compare_lit.py) to |diff| < 1e-40 each.  Control: with the pressure coefficient
   scaled by (1 + 1e-6), y* must move by > 1e-9 (the check can see a wrong coefficient).  Both at 256 bits or more.
C3 continuation. Steps in g from 1 upward with a tangent predictor and a Newton corrector, each point solved at two
   precisions (p1 < p2 bits, series order n scaled with it).  Pass at a point: |y*(p1) - y*(p2)| and |R0(p1) - R0(p2)|
   below 1e-20 (the digits the lower precision can hold, stated in the report), and Newton ends with |F| below the
   precision's floor.  A step that fails is halved, not skipped; no point is quoted without both precisions.
C4 consistency along the family. At each g: sonic-point relations (D = 0 and numerators 0) hold to the precision's
   floor; w(0) = 4/3 - g from the origin series.  Control: a mutation of the sonic slope (d1 perturbation of w1) must
   make the shooting residual jump by more than its floor.
C5 end of the family. Say where the continuation stops (g_stop) and why, one of: g reaches 4/3; Newton fails at every
   step down to a minimum step 1e-6 with a named quantity diverging or a branch merging; the sonic point's slope
   discriminant turns negative.  A stop is accepted only if re-tried from a different predictor/ym.
Every quoted +- is named: two-precision spread, step-halving spread, or none (nothing is an enclosure).
