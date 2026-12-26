# findings (draft)
1. note step 2, "Both regions are simply connected, so the integral does not depend on the path": not needed; path independence of `Hd` is the Cauchy-Riemann computation
   (dH/dx = -G, dH/dy = -iG), `diag_hasDerivAt`; no Cauchy on a non-convex region.
2. The interior of Omega_1 does not contain the segment -R <= x <= R of the line y = R (points just below it with x - y > -2R, x < R are not in the region):
   there G is only continuous, which is all the tail integral k needs. The gluing across the line is only for x < -R.
3. Phase: the path integral is Tint with g(t) = c e^{-it} (t <= tau), e^{-i tau} after, |g| <= sqrt 2: leanwhole's T_ball, T_lip apply unchanged (constants 17/64 sqrt2, 15/64 sqrt2).
4. tau = max(0, min(R - y, -R - x)) is continuous on the plane.
5. The cone disc B(-kappa, rho) lies in Re omega <= -(X+1): omega_t = -X + i L pi is NOT in the disc; the note's step 3 needs realness to spread along the top line from omega_t to the disc
   by the ODE (2) (true; done in `top_real_spread`, with the ODE on the boundary line from the ODE inside, `boundary_ode`).
6. Decay: with Re s = x + t on the path (exact), the first |x|/2 of the path has |Re s| >= |x|/2 >= |omega|/4 (|y| <= |x|), so d(s) >= d(omega)/4; C = 200 (note: "|s| >= |omega|/3" is true with sqrt 2, we use 4).
