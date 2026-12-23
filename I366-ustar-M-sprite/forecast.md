# Forecast for the numerical test of (M) (written before the run, 2026-12-23)

Test: `solver/proof/b1_ustar_M_routes.py`, chain B (u* = 0.01199025, c = 0.1605, r1 = 0.00888, s0 = 0.0085025), n = e^70
(above e^67.1), the exact M = 1 model with the b-mode slaved to first order (b5_path.py's choice: the exact ϑ row has rate
n/(2z) ~ 1e30 and cannot be integrated), mpmath 60 digits, Bulirsch-Stoer in the path parameter, steps of |ΔU| <= 3.
Data at z_s = s0 e^{i alpha}: the inner formal series (J = 60) plus a perturbation of relative size 1e-14 (a free fast-mode
admixture as large as lemma S's tube allows).

Routes from z_s to u*: R1 gamma' (ray to r1, spiral c), R2 the arc down to arg z = 0 then the real segment,
R3 ray to 0.0087 then the spiral through u*, R4 arc to theta = 0.9, ray out to the spiral c, then the spiral,
R5 arc to theta_s = ln(u*/s0)/0.5 then the spiral c = 0.5.

Forecast: all five end values agree. Growth of the fast mode: e^17 on the real segment (1/(2 s0) - 1/(2 u*) = 17.1),
decay on the arc and the ray (cos(arg) <= 0 there for arg > pi/2). A 1e-14 admixture reaches 1e-14 e^17 = 2e-7 at u*, far
below the ball (0.01). Digits: the integrator's error tol = 1e-48 times e^17 (2.4e7) times the Lipschitz growth of the other
modes (< e^10): the end values agree to 1e-35 (range 1e-40 to 1e-30), relative to |Y| ~ 0.1.
Time: about 3 min a route, 15 min in all, one process.
Controls (exit 1 = caught; the unmutated run exits 0):
 --mutate=data  route 2 starts from data changed by 1e-25 relative: the difference is about 1e-25 e^17 = 2e-18 (range 1e-22
                to 1e-15), far above 1e-35.
 --mutate=pole  a planted simple pole, residue a = 1e-20, in the Phi row at z_c = 0.0095 e^{0.6 i} (inside R_out, between R1
                and R2): R1 and R2 differ by 2 pi i a times the Phi-row gain, about 1e-19 (range 1e-21 to 1e-17); R5 and R1 agree
                if z_c lies on the same side of both, differ if not.
 --amp scan     the free admixture raised from 1e-14: the routes keep agreeing while the solution stays in the ball; the
                difference jumps only when the admixture times e^G reaches O(1) (forecast: not before 1e-9, the ball's
                0.01 over e^17 = 4e-10; a blow-up of the integrator is also a "difference").

## Score (after the run, 2026-12-23 13:50)
- Agreement of R1 to R5: forecast 1e-35 (1e-40 to 1e-30); result 1.19e-44 (R2 against the others), 8.6e-54 to 3.6e-48 among R1, R3, R4, R5. Better than the range:
  the step error estimate (<= 1.4e-48 per step) was an upper estimate and only the real leg grows (e^17).
- --mutate=data: forecast 2e-18 (1e-22 to 1e-15); result 1.08e-25. Wrong: the change of 1e-25 rides the slow part and is not amplified;
  I multiplied by the real leg's e^17, but over a whole route the fast mode is multiplied by e^-58 whatever the route.
- --mutate=pole: forecast 1e-19 (1e-21 to 1e-17); result 1.22e-18. Inside the range.
- Time: forecast 3 min a route, 15 min in all; result 7.5 to 10 min a route, 4 in parallel, about 25 min wall.
- The scan of the admixture to the ball was not run.
