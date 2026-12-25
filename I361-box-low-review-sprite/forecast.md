# Forecast (before any run), t5 review of the second program, e in [1/2000, 9/2500]

Started 2026-12-24 22:11 UTC (start.txt). Cap 7 h.

## F1. Where an error is most likely

1. cover's join between parts with different centres (J_c 70 vs 80, other harmonic counts), `same_shape` padding and the
   distance in omega. The test dist + rmin(left) <= rmax(right) is right if dist is in the norm of the radii. The
   likelier fault is a quiet mismatch: records are accepted by their centre hash only, not by KDEG, J, PD, rdisc,
   rho, or a, b inside the centre's range. I expect no wrong bound there but a gap in what cover checks.
2. The option --pd. Markov's inequality in `lebesgue` uses (n-1)^2, which follows PD, so I expect it right. A
   hard-coded 7 or 49 somewhere else (Lemma 5's r^-(PD+1) reads PD) would be the fault; I expect none.
3. --ratio / J_w: the tail (rho/rho')^(Jw+1-q) with ratio 11/10 and q up to J+1 = 73: (10/11)^88 = 2e-4 times C'.
   Expect right. C' = Lemma 3 at rho' needs Lemma 1 at rho', which closes only at J_w large; the logs show it.
4. Memory: the three new ranges need 7.4, 8.4 and 11.2 GB (their logs); my cap is 6 GB. Expect the r3b and r2b
   intervals not to run as written; I shall plan a copy that gives the same numbers in less memory, and say so.
5. Stored Delta: rows read with float(D) somewhere would drift 1e-15..1e-18; the widened enclosures are 1e-13
   wide, so no row fails, but the reading rule of AGENTS.md may be broken in form.
6. Text: "one family in e" asserts continuity inside an interval, which no section proves (IFT / uniform contraction).

## F2. Expected numbers of the reruns
Same bits as the records except program hash, times (same code, same BLAS may differ in the last digits: Accelerate
vs OpenBLAS; I expect Z equal to 1e-6 relative, not bit-identical; Y0 equal to 1e-9 since defects are exact integers).

## Score (written 2026-12-24 23:34 UTC, from ~/out361boxlowrev/work logs)

1. cover joins between parts with different centres: no wrong bound, as forecast. The gap found: a record is taken on its
   centre hash alone (KDEG, PD, rdisc not compared); all 32 records have KDEG 7. HELD.
2. --pd: Lebesgue bound uses (n-1)^2; recomputed 2.2870 / 2.4288 on 2e6 points against the program's 2.2926 / 2.4387. HELD.
3. --ratio: (10/11)^88 = 2.3e-4; Lemma 1 at rho' raises if it does not close. HELD.
4. Memory: raw logs 7.4, 8.4, 11.2 GB for the three ranges. I did NOT forecast that the sprite's permission check would refuse
   the J = 72 lean run (three refusals), nor that a lean wrapper would bring J = 60 to 3.7 and 4.6 GB (wall times: 481 s
   for interval 16 of 17 on 8 threads alone; 1342 s for interval 6 of 7 with another job on the same cores). PARTLY.
5. Stored Delta: 45 of 45 inside, as forecast; and the gaps are 1e-22, far inside the enclosures (not forecast). HELD.
6. Text: "one family in e" has no continuity argument inside an interval: finding 2. HELD.

## F2 score (reruns)
Predicted: Z equal to 1e-6 relative, Y0 to 1e-9. Found: Z to 1.3e-13, every float to 2.5e-11 (interval 16 of 17) and 1.1e-12
(interval 6 of 7), the strings equal. Better than forecast. My own program: predicted 20-25 minutes per e; found 65 to 230
seconds once the cores were not shared (4 nodes at 24 s each; 250 s each with two jobs on 8 cores).
