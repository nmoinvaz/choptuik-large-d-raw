# Forecast (written 2026-12-25, before running any script; start 09:46 UTC)

Where an error is most likely (ranked):
1. The margin. delta_budget = 2e-8 is assumed. For solution 2 the modes 0, 1, 2 have condition numbers 5e9, 1e9, 1e8 and the pair
   has 6e5, so |C||C^-1| of the quotient is large and delta_allowed is far below the 1.1e-7 of solution 1. I expect 1e-10 to 1e-13,
   so the J = 112, N = 101 head would not be enough and the count would want J >= 128 (past the stored powers) or no J at all.
2. H2/H3 (data). H2: the 1/48 certificate (5.31e-23 in the rho-norm) gives per-power relative 1e-4 only to about j = 60 (the
   fields fall by 0.685 per power at rho = 1/36 = 1.95 per power relative to a (4/3)^j growth of the allowed error).
   The 1/36 certificate (radius 1.3e-20 at rho = 1/36) reaches about j = 95. So H2 cannot be proved at j = 100 to 128 as stated.
   H3 cannot follow from any certificate at a fixed weight (a norm at weight rho gives boundedness, not decay). A contraction on
   the powers above J0 at a larger weight rho' = rho/Q gives an envelope N Q^j with Q = rho/rho'; rho' is limited by the
   singularity (about 1/24.7) and by exp(rho' N^2/4) in the contraction. I expect Q near 0.8 to 0.85 provable, not 0.70.
3. The code (mode_tail.py): midpoint sums and cumulative sums of mu on cells used as integrals over r (a half cell off, wrong
   direction where mu < 0); the combination of the head's cut in nu with the second-order term (full-harmonic head used for
   both propagators in eps_Delta); the weight e^(amax (a+1)) on G_a in the Gershgorin row sum (unexplained, conservative);
   the unused `remainder`; rows beyond power 800 dropped.
4. The algebra: Lemma 2, Lemma 3 and the Schur step (*) are right as written (I expect to re-derive them without change).
   The block-norm matrix needs the quotient by the true modes of the whole system; the oblique term is not in (*).
My expectation for the second implementation: entries of C(theta) agree to 1e-13; my log norm bound at J = 80 is within a few
percent of the note's I0 = 8.76 and above the true |M_J|; the direct test passes with the ratios 3e2 to 7e6 (a large slack).
Verdict forecast: the lemmas stand; H2 holds only to about j = 95; H3 not proved at Q = 0.70; the margin of 2e-8 is wrong by a
large factor for solution 2; so the claim does not stand as stated (J = 112, N = 101 is not enough).

# Scoring (written 2026-12-25 10:50 UTC, after the runs)

1. Margin: forecast 1e-10 to 1e-13, so that J = 112, N = 101 is not enough. Result 2.3e-11 (weighted norm), 5.5e-11 at most. Right.
   It also asked for J >= 128: right (J = 126 gives 3.5e-11; J = 128 is outside the method).
2. H2: forecast "about j = 60" for the 1/48 certificate and "about 95" for the 1/36 one. Result 63 and 97. Right.
   H3: forecast Q near 0.80 to 0.85 provable, not 0.70. Result 0.80 (closes at x = 1.25, fails at 1.30). Right.
3. Code: midpoint and cumulative sums (found, F9), the weight e^(amax(a+1)) (found, F9), the unused `remainder` (found, F9).
   Not forecast: the line's scale 1.078 is in the text and not in the code (F7).
4. Algebra: forecast "the lemmas are right as written". Right; (*) is sharp.
5. Second implementation: forecast entries to 1e-13 (result 1.7e-15 relative), my I0 within a few percent of 8.76 (8.72),
   the direct test passing with ratios 3e2 to 7e6 (result 3e2 to 3e10, E_hh 6e5 to 4e6).
Misses: (a) replacing H2 by the certificate LOWERS (*) (1.48e-9 against 2.35e-9): I expected the opposite. (b) |E_hh| is
the loosest block, not E_th. (c) The pair of modes needs its own argument (F4); I did not forecast it.
