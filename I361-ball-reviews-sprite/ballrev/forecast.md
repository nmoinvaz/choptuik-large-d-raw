# Forecast (written 2026-12-25 17:40 UTC, before any run of mine; I had already read section 9's text of
# A_all_modes_cut.md by mistake in the same command that printed section 8, so steps 1 and 2 are not blind to the
# lemma statements; I had NOT read mode_cut_ball.py or mode_tail.py)

Where an error is most likely, in order:
1. Lemma Q / Lemma 4 change of basis: Q is not unitary, so the resolvent of M^ = Q T Q^-1 needs Q^-1 = (1+G)^-1 Q^H;
   a missed (1+G)^-1 or ||Q|| factor, or ||x|| measured in the Q basis, would make |R| low by 1+delta. Next to it the
   eigenvector matrix V of T11 (five poles, one multiplicity-like pair 5.21 twice?) and the Sylvester residual.
2. The float64 majorants (mode_tail.py): rounding of long sums, premise "fields within 1e-10 of majorant", sums in
   1+1e-12 per operation: the longest sums have 3e4 terms, whose worst-case bound is 3e4*1.1e-16 = 3.7e-12.
3. Cells in theta: closed cells sharing endpoints, last cell reaching pi as a ball upper end; entries beyond.
4. The coupling entry k_J <- h_(J+1): sign and scaling s_J/omega. A wrong sign changes nothing in a bound by moduli
   (|b| is used) but would in the head's monodromy if the head includes it; it does not (Lemma 1: head excludes it).
   So the sign fault probably is NOT caught by modulus bounds; it is caught only by the planted comparison.
5. H2 for omega: the stored radius covers Y only? omega enters as 1/omega; I expect the change of omega by 1.4e-20 to
   change the head monodromy by ~1e-15 (e^I0 = 6.4e3, |A| ~ 200, pi/omega^2), so |R|*that ~ 2e-3: closes, but is
   absent from the left side.
6. Harmonics above 131: Chernoff overflow beyond |mu| = 215 uses weighted sums of fields (sigma <= 0.6): unproved.
7. Taylor lemma: expect right (checked the recursion and Q(rho) by hand).

My own script (review_mode_ball.py), time and result forecast:
- head J = 20, N = 41, n = 42, Taylor/Magnus-free, 96 bits: monodromy in 1-3 min on one core; radius 1e-25 to 1e-30.
- Their J = 20 radius (their table, K = 256, m = 24..48): about 1e-31; my route (Krawczyk-free: Taylor with a
  different step count, K = 128 steps) will have radius of the same order or larger; balls overlap: yes.
- count 5 outside at J = 20? The head J = 20 is not their J, the count is that of the head itself: expect 5 (their J = 30
  `compare` agrees with float64); at J = 20 maybe different (J = 40 refused ε_th = 3.8). I expect 5 at J = 30.
- |R| from my winding-count route: the sup of the resolvent by sampling is a lower bound only, so I report the
  rigorous bound from my own resolvent via ball inversion on a z-grid with Lipschitz cells: ~1.4e12 at J = 30, agreeing
  with theirs to within a factor 1.2 (their bound is within 1.0 to 1.7 of the sampled maximum).

# Score (written 2026-12-25 ~19:12 UTC; times from the programs' clocks)

| item | forecast | measured | verdict |
|---|---|---|---|
| most likely error: Q^-1 vs Q^H in the resolvent | possible | `apply` carries (1+G)^-1 through delta/(1-delta); no error | wrong guess, no defect |
| most likely error: float64 majorants | rounding of long sums, 3e4 terms | longest sum 801 terms (9e-14); series, entries >= exact + 1e-12; but the slack matrix (float64 difference) loses the slack: a_dat 2.2e-4 -> 1.1e-3 | right area, other mechanism |
| cells in theta | last cell / overlap | asserted tiling; dropped s-cell not caught by `planted` | inside |
| sign of k_J <- h_(J+1) not caught | yes (moduli) | exit 0, bounds equal | right |
| omega change 1.4e-20: effect ~1e-15 on M, a_omega ~2e-3 | ~2e-3 | bound 4.2e-15 on M, a_omega <= 6.1e-3 (measured derivative: 1.7e-4) | right order, bound 3x higher |
| my head J 20, N 41: time | 1-3 min | 478 s (K 128, order 44, 160 bits, one core) | 3x slower |
| my radius J 20 | 1e-25 .. 1e-30 | 4.5e-30 | inside |
| overlap with theirs | yes | yes at J 8, 20, 30 (midpoint difference 1e-19, 5.9e-33, 5.9e-33) | right |
| count at J 20 / J 30 | 5 | 10 at J 20; 11 by float64 eigenvalues at J 30 (see the doc) | wrong: heads below J 40 do not have 5 |
| |R| | ~1.4e12 at J 30 | 1.56e7 at J 20 (theirs 2.04e7) | wrong: |R| grows with J |
