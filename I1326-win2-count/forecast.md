# Forecasts for #1326 count (written 2026-12-23 before step 2; clock from date -u)

Measured before writing: det M costs 7 s per point (1 thread, ks 200, D 250), 13 s at ks 504; setup 30 s.
Budget: 7 processes, so about 60 determinants per minute.

## F1. Control: known solution, D 250, boxes aL 0.3 (step 2)
- Time: 1200 +- 500 determinants, 25 +- 12 min wall on 7 processes with prefetch rounds.
- Result: windings of det M (winding g + expected zeros): B0 1, B1a 1, B1b 1, B1c 0, B1 2, U0 0, U 0, full 2;
  winding of g 0 in every box; every box resolved; largest step below pi/4. --mutate=nolam: B1b (box with the
  real rate) winding of g +1 and full +1, others unchanged.

## F2. Second solution, D 250 (step 4)
- Time: 1500 +- 600 determinants, 35 +- 15 min.
- Result: P(winding of g above 0 in some box, i.e. a zero beyond 0, lam_g, the real rate) = 55%. If present, a complex
  pair with Re lam between 0.3 and 3 and Im below omega/2 (omega 4.02, so Im below 2.0): 70% of those cases.
  The real rate near 2.0 (between 1.9 and 2.2): 90%.

## F3. Precision (step 3)
- The ball determinant of the double-double matrix agrees with the double-double LU's to a phase of 1e-6 rad at
  Re lam below 2.5, and fails (above 0.1 rad) at some contour point with Re lam above 5: 50%.

## F4. Lowest D (step 4)
- Not forecast until the states are there.

## Revision 2026-12-23 07:40 (before the control run; written after the first measurements)
Measured: the double-double determinant is noise at D 250 for both solutions (octo-double against double-double matrix:
phase differs by 3.15 rad at 0.3+2i for the known solution; the exact determinant of the double-double matrix moves
0.1 to 3 rad with one rounding per entry). So F1, F2 use the octo-double matrix with an exact (ball) determinant:
10.5 min a point on one thread (build 9 min, determinant 1 min), 6 processes.
- F1 (control, known, D 250, octo, boxes B1a, B1b, B1c, B1, aL 0.3, h0 0.9, tol 1.5): 50 +- 20 determinants,
  100 +- 40 min wall (rounds of the refinement are serial). Windings of det M: B1a 1, B1b 1, B1c 0, B1 2; winding of g 0
  in each; every step below 1.5 rad. --mutate=nolam: winding of g +1 in B1b and in B1. 55% that the control passes at
  the first try (the octo determinant has never been used for a count here).
- F2 (second, D 250): same cost. P(extra zero in the strip) 50%.

## Revision 2026-12-23 09:10 (after t5's message; written before the D 61 control and before any count at D 55, 65)
The D 250 control failed (octo-double matrix of the dd state: no zero at lam_g 0.9717 or lam 2.0117; real-axis ln|det|
smooth from 0.3 to 6). The work moves to D 61.0264 (control, known solution), then the second solution at D 55 and 65.

Definition of a physical mode, fixed now: a zero of det M with Re lam > 0.3 that (1) lies in the same box at kfreeze 11,
13 and 15, (2) has the same value in the two cuts to 1e-3 (real roots) or 1e-3 in both Re and Im (complex pairs), (3) is
present at D 55 and D 65 with values that differ by no more than a smooth drift (taken as: below 5e-2 for a change of
D by 10, the size lam_g and the real rate drift over that range) and (4) is not in the note's list of artefacts. A zero
that fails (1) to (3) is an artefact or unresolved and is reported as such, not counted. Real roots and complex pairs are
reported separately, with multiplicity (winding of the smallest box around the root).

Forecasts:
- F5 control at D 61.0264, dd, boxes of the note, h0 0.4, --procs 7: 300 +- 100 determinants in 10 +- 5 min; boxes
  B0 1, B1a 1, B1b 1 (lam_phys 2.0435325), B1c 0, B1 2, U0 0, U 0, full 2 and winding of g 0 everywhere (the note's
  verdict: three zeros 0, lam_g, lam_phys); --mutate=nolam: +1 in B1b, B1, full. Quarter-points contour: refused
  (unresolved) or non-integer, 70%.
- F6 second solution D 55: real rate a little below 1.9837 (between 1.95 and 1.98), 80%. P(a zero beyond 0, lam_g and
  the real rate in Re > 0.3) 50%; if there is one, it is a complex pair 60%.
- F7 D 65 repeats D 55 (same boxes, same windings): 75%.

## Scoring (11:35 UTC)
- F5 control D 61.0264: 105+4 determinants in 68 s with 7 procs (forecast 300 +- 100 in 10 +- 5 min: wrong, fewer and faster). Windings B0 1, B1a 1, B1b 1, B1c 0, B1 2, U0 0, U 0, full 2 with g winding 0: as forecast. nolam: B1b +1, B1 +1, full +1: as forecast. Quarter-points contour (h0 = hmin = 1.6): refused, UNRESOLVED on its edges (as forecast).
- F6 D 55 real rate 1.9513 (forecast 1.95 to 1.98: right). Extra zero beyond 0, lam_g and the real rate: yes (forecast 50%); a complex pair, as forecast (60%).
- F7 D 65 repeats D 55: yes, same windings in every box at kf 11, 13, 15 (forecast 75%).
