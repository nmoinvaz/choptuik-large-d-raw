# Forecast (written 2026-12-25 15:4x UTC, before any run, before reading cone_range.py)

Where an error is most likely, in order:

1. r. The join log's r is a radius in a norm; the certificate's x is (Y, w) with Y coefficients weighted rho^p and the
   *node* variables may be scaled (Y in the sqrt(u) = xi variable, or w scaled by something). If nk_box.py's r is in a
   different norm (max instead of sum, or Y without rho^p weights, or |dw| scaled), r in |dY|+|dw| is off by a factor.
   Most likely place for a wrong constant. Forecast: the radius is in the right norm (the author's box 4 numbers hold
   to r = 0.058, which is 1e11 times r: so even a factor 1e3 does not change the verdict). Verdict-relevant risk: low.
2. Tail beyond the window (powers > 100 at the midpoint e, and |mu| > 64). The tail bound "x^-101 times the norm at radius x rho"
   needs a norm at radius x rho of the *center*, which the code gets from the samples or from the exponential majorant.
   The mu-weighted term of dZ needs |mu| weights; the tail in mu is a separate item. Risk: medium. Verdict risk: low
   because the margin in e m^2 is 3.4x.
3. Interval of e: coefficients monotone in e (nonnegative) so the upper end is used. e1 = e/(1-e) is increasing, fine.
   The center's c at an interval is a bound of a *set* of centers (polynomial in e), the midpoint E0 with a Lipschitz
   constant q vs d + q eps <= eps. Risk of a wrong Lipschitz constant: medium (the author's test: --mutate halves it).
4. Prop 3b needs sup of c over u <= rho, theta real, i.e. m = sup c, and the code bounds nc + v_a with nc = ||c0|| the norm
   with the rho^j weights. OK. Risk low.
5. Y(0,1) : the code may take Y_{0,1} of the center (a complex number; odd gauge makes it purely imaginary), |.| is the modulus
   and the theorem needs Y(0,.) not = 0. Harmonic mu = 1 at j = 0: right. Check normalization of Y: Y = y/xi, so Y(0,.) =
   lim y/xi. R = -Y(0,theta)^2/(2 t^2) in the theorem. Risk low. The "Y(0,1)" notation might be the amplitude 2|Y_{0,1}|
   (value of Y(0, theta) at a point) vs coefficient. |Y(0,1)| >= 2.719 is the coefficient (A_finite_D.md section 2: 2.72). Fine either way.
6. The gap between the runs (step 6): the claim is about the later centers; main's records are earlier runs. A radius of the
   older run 6.14e-13 (box 1) is larger than the later 8.26e-15: the ball is bigger. The cone holds up to r = 0.60 so
   whichever it is, covered, provided the *centers* are within 0.6 of each other: they are within 7e-17. Gap statement: holds.
   Box 2: the earlier r = 3.35e-11, polynomial missing. The cone claim holds for a ball of radius up to 0.27 around
   the later center. If the earlier box-2 center is within 0.27 (very probable: it solves the same system and the unique zero
   in a ball of radius 3.35e-11 around ... ) then it holds, but to prove that the two centers are close needs a join:
   both balls hold the zero of the *same* system only if they intersect... Actually no: any solution within 0.27 of the later
   center is covered; the earlier record's zero is *a* zero, and is in the earlier ball. Needs the earlier ball to
   meet the later one. Without the polynomial, cannot be shown. Possibly closable with e=0, and with the existing e=1/2000 join (box 1/box 2).
7. Planted faults: expect the program's own checks to miss: tail dropped (if margin large, it may still pass because e m^2 margin
   is 3x and tail is small), e1->e (tiny change), Lipschitz halved (if q is small the margin d + q eps <= eps holds anyway).
   Expect 2-3 not caught by exit 1 when run through the `run` path alone, caught only by `planted`.
8. Time: second implementation per interval: building the center series in a window of 100 powers with |mu|<=64 in flint balls:
   a few minutes per interval; 4 boxes x 2 intervals + whole box 4 (32 intervals) too much at 100 bits unless smaller window.
   Forecast: first+last of each box at window 60 powers x |mu|<=40: ~1-3 min each. Box 4 whole in 32 intervals: ~40 min at 2 procs.

# Score (written 2026-12-25 16:2x UTC)

1. r norm: forecast "right norm, low risk" -> right. nk_box.py line 136, nk_point.py lines 115 and 260, poly.json Y scaled (|Y| 12.88).
2. Tail beyond the window: forecast medium risk, low verdict risk -> no error found; the bound is 10^9 above the float tail.
3. Lipschitz halved: forecast "may not be caught" -> right: q is 6x the true constant, m unchanged to 9 digits.
5. Y(0,1): right (coefficient of u^0 e^{i theta}, unscaled).
6. Gap: forecast "holds for 1 and 3; box 2 needs a join" -> right; the chain through e = 1/2000 closes box 2 without the polynomial.
7. Planted faults: forecast 2-3 missed; actual 4 of 6 missed (tail, Lipschitz, width, r). e1 -> e was caught (forecast: missed): the
   defect check fires at box 4 (6.8e-4 > 1e-5) and `planted`/`single` fire too.
8. Time: forecast 1-3 min per interval and ~40 min for box 4. Actual: eight intervals in 45 s, box 4 in 40 intervals in ~2 min
   (window 80 x 48, 4 procs). Forecast too slow by ~20x.
Finding not forecast: the planted check's label (D = 200 is e = 1/200 = D 202); the rounded-up 0.01694.
