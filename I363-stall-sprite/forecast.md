# Forecast (#363, task t5), written 2026-12-22 before the continuation runs

Done before this file: the exact Jacobian (tangents through series, both rays, both arcs, demixing) agrees with central
differences at x = 1, 5 and 8.99i to the differences' own disagreement; five mutations each fail (exit 1).
Measured before this file (rho command, last converged record of each stalled path):
- ray -pi/4, 7.54-7.54i, r1 0.2354: singular values (relative variable) 3.7e8 and 3.5e2, rho_diag 7e-10,
  and a change of r1 by 1e-4 moves the Newton root by 7 (relative), i.e. the root at fixed x depends violently on r1.
- arc 10.85+5.13i (last record with rho < 1e-8), r1 0.2685: 6.6e9 and 1.0e5, rho 5e-11, a change of r1 by 1e-4 moves the
  root by 2e-7 only: r1 is NOT what stops this path.

Hypotheses.
- H_r1 (ray -pi/4 only): the tuned condition r_{+-3}(r1) = 0 is the true S_{+-3} = 0 only while the fast-mode amplitude at the
  matching radius, a1 = |S_1| e^{-1/(2 r1^2)} r1^{Re x}, is small. At 7.54-7.54i with |S_1| = 1.2e5 and r1 = 0.2354 it is 0.26, and
  r1_of(x) raises r1 with Re x. So the stall is the finite-r1 problem's own basin closing (nonlinear terms), not a singular
  point of the true family. A smaller r1 following a1 ~ 1e-3 should remove it.
- H_other (arcs): not a1 (it is ~1e-6 there); unknown, to be read from the loops.

Expected outcomes.
1. Exact Jacobian + damped Newton at the old r1 rule (walk): ray -pi/4 advances by at most 0.5 in |x| before it stops again
   (70 %); arc 10.85+5.13i stops again within 0.05 rad of arg 0.47 (70 %); arc -6.09-10.34i stops again within 0.3 in
   |x| of its start (60 %). Chance that any of the three passes its stall at the old r1 rule: 25 %.
2. Ray -pi/4 with r1 chosen from a1 (restart from |x| = 5): passes 10.7 and goes on to |x| = 12 (55 %), at a cost of
   about 1.5 min a point (an exact Jacobian costs 14 s, a plain residual 2 s at |x| = 7.5).
3. Loops of radius 0.3: planted control returns to the other root with x_p inside and to the same root with x_p outside (95 %);
   the regular loop at x = 5 closes (95 %). Loops around the three stall points: no branch point inside (65 %, then "basin").
Time: walks 20 min each on 3 processes; loops 24 points x ~1.5 min = 35 min each.
