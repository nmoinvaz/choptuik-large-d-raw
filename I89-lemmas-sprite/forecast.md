# Forecast for #89 (written 2026-12-26 14:36 UTC (from date -u), before any new number of this task)

Read so far: the notes, far_weighted.py, and one run of `far_weighted.py bound` and `z2` (reproduces Op 0.6114, Z2 H 654 at radius 0.01,
K 83.9 at nmax 200; l1 4838). Nothing else computed.

1. Lemma G (quadratic term). Expect it to HOLD as stated (85 %): in |.|_* = K|.|_w the space is a Banach algebra, the diagonal
   operators, B, u and the integral keep their norms (u and the integral gain (1 + 1/J0)^s), a centre field acts by M_s(f; 0) <= |f|_*, and
   the exponential of a perturbation is e^a - 1 = sum a^k/k! with no constant, so |1|_* = K never enters if c-bar is taken out first.
   K then enters only on products of two perturbations and, through R = K r, on the radius. So the 5.7e4 = K Z2~ is already the "K on
   products of two perturbations, M_s on every centre factor" scheme, and I expect no saving from step 4(a) except the Cauchy radius:
   z2_forecast takes r_* = s/2, which costs a factor 4 against r_* << s (161.5 at radius 0 against 654 at 0.01), the same in l1.
   Risk: the radius-Volterra bound for 1/(1 - L) (needs the multiplier norm to be monotone in the radius; true by the maximum principle) and
   the reality condition (S is an isometry of H since w depends on |mu|: fine).
   Lemma D (cuts). Expect it to HOLD ONLY IN A CHANGED FORM (60 %): the operator norm on H of the far-harmonic rows is not the largest column
   (l1) sum. The kernel of the majorant is a convolution in the harmonic shift s, so a weighted Schur test (rows and columns of Phi^abs)
   replaces it; the sup norm of a centre field is lost there (|f| has T(|f|) = |f|_1), which is harmless at p <= J + 1 where A is small.
   Where the "four kinds of rows" differ: the block rows (strip weight, no change), the non-block rows of far-harmonic columns (Schur),
   p >= J + 2 (Lemma C), and the truncation tails (Lemma 3 inequalities in H).
2. K Z2~ (radius 0.01, now 5.7e4 at J0 90, 4.6e4 at J0 45, l1 4.9e3): best I expect from any weight with the far bound below 0.7 at D 100:
   2.0e4 (range 1.0e4 to 4.0e4), from a weight with separate scales in p and mu (the centre's mean |m|_1 differs in the two directions) and
   J0 near 45. A block in l1 with H only on the far space (b): 1.5e4 (0.6e4 to 4e4), estimate only, since the far part of v is 0.1 to 0.3 of the
   block part (T_FB 0.09) and K r_F^2 is then as large as the block-block term. Smallest price found: about 4 times l1 (now 12 times).
3. Verdict test at D 100: K Y0 + (Z - 1) R + Z2~ R^2/2 < 0 needs K Y0 |X'| K Z2~ < (1 - Z)^2 / 2, with |X'| 1e8, K Z2~ 2e4, Z 0.7:
   Y0 below about 2e-14 (range 5e-15 to 8e-14), measured in |.|_w. A float64 centre does not reach it; a double-double centre with M >= 45 and
   Lm near 72 does.

## Run: far_weighted.py block (scratch regeneration of B_D100_r04.npz, 171 MB, not pushed: over the 90 MB limit)
Written 2026-12-26 14:40 UTC. Forecast: 45 minutes with --procs=2 under nice (the note's figure, shared cores: up to 70), 171 MB file,
memory under 1.5 GB. Result needed for |X'| in other weights (step 4).

## Score of the block run (14:33 to 15:07 UTC): forecast 45 minutes, 171 MB, under 1.5 GB. Found 34 minutes (1288 columns), 171171996 bytes. In range.

## Run: far_weighted_quad.py price (X' of the block in 20 weights) -- written 15:12 UTC
Forecast: 8 minutes (about 20 s per weight: Fields at N 151, L 27, an SVD and an inverse of 1275 x 1275), under 1 GB. Result forecast: |X'|_w between 6e7
and 2e8 for the isotropic weights (J0 45: 7.1e7, J0 90: 9.7e7 as in the CSV of A_far_weighted.md), the weights with a small Jp 3 to 10 times smaller; the net
price |X'| K Z2~ then has its minimum at J0 45 to 60 and none of the 20 weights is below 2 times the sum norm's 2.0e11.

## Score (written 2026-12-26 15:40 UTC, after the runs; every number is in solver/inner_conv/data/far_weighted_quad.csv unless said)

| forecast | found | verdict |
|---|---|---|
| G holds as stated (85 %) | holds; proved line by line; one constant was wrong in the code (omega at S, not S/K): K Z2~ 5.7e4 -> 3.0e4 | right on the lemma; I expected no saving in 4(a) and found a factor 1.9 |
| the Cauchy radius R* = S/2 costs a factor 4 | 4.0 (161.5 at radius 0, 654 at 0.01, in the old code) | right |
| D holds only in a changed form (60 %) | yes: column norm in H is not an operator norm; Schur test; the strip cut is as in the note | right |
| smallest K Z2~ at radius 0.01 about 2.0e4 (1.0e4 to 4.0e4) | 2.73e4 (J0 45), 3.0e4 (J0 90); at R* << S 6.7e3 and 7.5e3 | in range |
| a weight with separate scales in p and mu would help | Jp 20, Jm 90 gives a' K Z2~ 2.0 times the sum norm's (J0 45: 2.35, J0 90: 3.6); K Z2~ itself is not lower (1.05e4 against 6.7e3) | partly: it helps a' (|X'| 4.5 times lower), not K Z2~ |
| (b) block in the sum norm: 1.5e4 (0.6e4 to 4e4), estimate only | no gain: 3.95e3 (J0 90, far part 0.1 of the block, conversion 36) against 7.5e3 pure H, and a' is 1.8 to 2.5 times larger | wrong in sign of the hope, right that it was an estimate |
| smallest price about 4 times l1 (now 12) | K Z2~ 5.8 to 6.5 times; a' K Z2~ 2.0 to 3.6 times; with Y0 in H 0.2 to 0.5 of Y0 in l1 the whole test is 0.7 to 1.2 times the sum norm's | the 12 was too pessimistic; I had not forecast the Y0 ratio |
| Y0 below 2e-14 (5e-15 to 8e-14) at Z 0.7 | 6.1e-14 (J0 90) to 1.6e-13 (best weight with parity) | in range at J0 90, above at the best weight |
| a float64 centre does not reach it | not decided here: the number is the order of the l1 certificate's Y0 8e-13 at D >= 279 | open |
| block run 45 minutes | 34 minutes | in range |
| |X'|_w 6e7 to 2e8 for isotropic weights | 9.75e7 (J0 90), 7.1e7 (45), 4.0e7 (20); Jp 20 Jm 90 3.9e7 | in range |
Unforecast and found: d, the rest-to-rest operator norm in H, is 0.552 on the computed section (J0 90), N alone 0.518, high powers 0.551; the largest column in H is 0.412.

## Run: far_weighted_quad.py phiabs (Phi^abs of D2 at D 100, nu1 91) -- written 15:40 UTC
Forecast: 12 to 25 minutes single process (92 input powers x about 8 s: 105 iterations of about 8 products of 100 x 201 arrays), under 0.5 GB.
Result forecast: the l1 column sum of Phi^abs over p' <= J + 1 at nu1 91 is small, below 0.2, because the symbol at |mu| >= 92 is below 0.004 and the centre has
99 % of its mass at |mu| <= 9; sqrt(C R) with the weight factor is below 0.3 for J0 90 and 45 (the factor (1 + (|dp| + |s|)/(J0 + 91))^2 is under 1.5 for |dp| + |s| <= 40).

## Score of the phiabs run (15:36 to 15:46 UTC; forecast 12 to 25 minutes, found 4 minutes per nu1): l1 column sum 0.212 (forecast below 0.2: slightly above), sqrt(C R) 0.216 and 0.218 (forecast below 0.3: in range)
at nu1 91; at nu1 27 (not forecast) 0.72 and 0.74.
