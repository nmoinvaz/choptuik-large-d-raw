# Forecast, written 2026-12-22 ~20:50 UTC before the runs (t5/#363 contour task)

Premise to check first: "movable pole of the inner ODE with a fixed leading power". From the equations
(xi^2 D' ~ cS, xi^2 S' ~ c xi D' + cED, xi c' = cE, E = D^2/2) the balance is D ~ t^-1/2, S ~ t^-1, c ~ t^-1/2
(t = xi - xi_p), so Q = sum_k D_k D_-k ~ 1/t: a simple pole of Q, a square-root branch point of D. A Newton
iteration xi <- xi + Q/Q' on 1/Q then converges quadratically to xi_p.

Forecast (confidence in brackets):
1. [85%] The pole exponent is -1/2 for D, -1 for S, -1/2 for c, -1 for Q at every singularity found (slopes within 0.05).
2. [70%] At arg x = -2.10 there are poles of the lower sum both inside and outside r1 (0.9 to 1.05 r1), as the
   fraction scan suggested; so no arc of fixed radius near r1 is free. A canonical contour (arc at a small radius, then
   out the real axis) is free of singularities unless a pole sits near the real axis.
3. [50%] For arg x in [-2.3,-1.9] a contour with clearance >= 0.03 r1 exists at every step; [30%] a pinch (two poles
   closing on the contour class) appears somewhere in that range.
4. [60%] The planted ODE y' = y^3 + a y finds its pole to < 1e-8.
5. Time: map of one record, one sum: about 1 minute; the 9 steps of the range need tuned records beyond arg -2.10, which
   exist only if the new contour passes the stall: 30 to 90 minutes. Ray -pi/4 to |x| = 12: 30 to 60 minutes (one process,
   about 20 s a point). Cost of the circle: sectors needing a moved contour 6 to 10 of 16, about 4 to 6 hours on 4 processes.

## Scored at 2026-12-22 ~22:35 UTC

1. Exponents -1/2, -1, -1/2 and Q -1 within 0.05: yes, at 11 of 11 poles (largest deviation 0.009).
2. Poles on both sides of r1 at -2.10: yes (one on the arc, 2e-4 r1; two inside, two outside within 0.25 r1). The canonical
   contour (arc at 0.7 r1, then out the real axis) is NOT free: a pole crosses the real-axis leg at arg x = -2.4864.
3. Clearance >= 0.03 r1 at every step: no, 0.02 to 0.03 (moved-contour test). A pinch: none seen.
4. Planted pole to 1e-6: found to 1e-14.
5. Time: map of one record 20 to 30 s per sum (forecast 1 min); range -2.3 to -1.9: finding the contour took about 1.7 h
   (more than the forecast), the tuning on it 0.2 h; the ray to 12: about 35 min (forecast 30 to 60); sectors needing a moved
   contour: 4 to 13 of 16 (forecast 6 to 10), 2.3 to 2.8 hours on 4 processes (forecast 4 to 6).
