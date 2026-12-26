# Forecast (written 2026-12-26 after reading the note and code, before any computation of mine)

Most likely places for an error, in order:

1. Binding of record, center and inverse (gap, not a wrong number). `close` takes Z, Y0 and |A| from a JSON that
   carries no hash of the center, and writes the center's sha256 from the file it was given. The record's Y0 is
   only as good as the pairing of three files made on a Windows machine. I expect the numbers to be consistent
   (sha a96773da matches the file I hold) and the finding to be about wording.
2. What the ball is. The note says "ball ... in the scaled l1 norm of (Y, c, omega)" and "exactly one zero of the
   D = infinity equations". The record has no r_original (verify never reached that line because its list of
   radii ended early) and `close` does not compute it. The weighted norm has kappa on c. I expect the stated radius
   1.18e-22 to be the F-ball radius r_max, and the radius for the original problem to be smaller by a factor
   near 1 + kappa_max e^(...) rho/4 2|Y||c|. Expect a wording finding, maybe a small number change.
3. Delta's error: the midpoint is printed with 26 digits, and the half-unit of the last digit (5e-26) is not added to
   the radius 5.13e-25 ("+- 5.2e-25" may then be short by 5e-26 or not, depending on the digits).
4. K: my derivation should agree term by term (kappa_min in c_m and in the slot weights, kappa_max on c rows).
   I expect no error.
5. Window and far classes at 101/103/102: the lemmas need Jw >= JB + 2, Mw - 2 hw(c) > NB, etc. I expect all to hold
   with a wide margin. The note says the window is "five powers past the block", but Jw is 130, 29 past 101.
   Probably a wording error about the forecast script's `past_j` range (JB+1..JB+5).
6. The block rounding at n = 21115 (the Ozaki exactness 2 beta + ceil(log2 n) <= 53 holds, beta 18, 36 + 15 = 51).

Result I expect: the claim stands; findings are wording/gaps (1, 2, 3, 5), no wrong bound.

# Score (2026-12-26, after the runs)

1. Provenance: right. The sha256 matches (a96773da), the numbers are consistent, and the gap is that `close` cannot check the pairing (finding 3).
2. The ball: right, and the number is 4.64e-24 for the original problem against 1.1885e-22 for F (finding 2).
3. Delta's error: right. The far end of the enclosure is 5.55e-25 from the printed value, 3.5e-26 beyond the quoted 5.2e-25 (finding 1).
4. K: right, no error: my K equals the program's with relative difference 0 (K(0) = 1638.1866).
5. Window wording: right (Jw 130; five powers is the forecast script's range).
6. Rounding at n 21115: right for the dd path (beta 18, 36 + 15 = 51 <= 53 at n 21115 and at 24072); my own sliced product has the same margin.
Not forecast: the far lemmas' conditions are asserted by no line (finding 4); the controls' records carry "mutate": null (finding 6).
Result: the claim stands, as forecast. No wrong bound; one quoted error short by 7%.
