# Forecasts (#89 D 100 in H), written before the numbers they name

Machine dh170-fedora, load about 19 from other users' jobs, so wall times run long. One thread, nice 12.

## F1, 16:31 UTC 2026-12-26: whole forecast

Inputs: A_far_weighted_lemmas.md section 3 and 4, A_FINITE_D_LOW.md section 3, I89-weighted-sprite logs.

| quantity | forecast | why |
|---|---|---|
| Y0 needed (Z 0.7, J0 90) | 6.1e-14 in H | table of lemmas.md section 4 |
| Y0 of the centre, float64 | 1e-12 to 1e-9 | a centre of 57 harmonics at 1e-15 residual; |X'A| about 5e6 times rounding 1e-16 gives 5e-10 |
| a (block, J0 90) | 0.2 +- 0.1 | fc100: block 0.2033 in the sum norm |
| b (rest to block) | 1e2 to 1e3 at Lm 45, falls with Lm to 1e0..1e1 at Lm 73 | M 13 control gives 173; decay e^-1.2 per harmonic past the block |
| c (block to rest) | 0.05 to 0.1 | M 13 control 0.090 |
| d (rest, operator norm) | 0.55 +- 0.05 | M 13 control 0.552 (high powers 0.551) |
| b c < (1-a)(1-d) needs | b below about 4 | (1-a)(1-d)/c = 0.8*0.45/0.09 |
| verdict | does not close at Lm 45 or 57; closes only at Lm 73 or not at all | cut model: Lm for cut < 0.1 is 72 in H |
| Y0 test | fails: needed 6e-14 below float64 centre error | the centre defect floor is the harder wall |
| memory | V of Lm 73: 0.7 GB per matrix, 3 to 5 GB in all | nk_point log 1.27 GB at M 33 |
| time | Lm 45: 40 +- 20 min; Lm 57: 1.5 h; Lm 73: 3 to 6 h | fc100 27 min at M 33, scaling N1^2 Lm^2 nc |

Lm 73 is over the 2 hour line. It gets a word to t5 before it starts.

## F2, 16:31 UTC: centre chain (conv.py go M 45 then 57 at J 70, rho 0.05, D 100 from the M 33 state)

Time: M 45: 12 +- 6 min; M 57: 25 +- 15 min (M 33 took 251 s at J 90, each run about 1.7x the previous per
harmonic step, Jacobian n = 2 K (J+1)). Result: converges to |R| < 1e-14 with Delta 1.74502648443282 +- 3e-14.

## F2 score (16:45 UTC)

Centre chain M 45 and M 57 at J 70: M 45 268 s (forecast 12 +- 6 min: faster, 4.5 min), M 57 533 s (forecast 25 +- 15 min: faster, 8.9 min). Both |R| < 1e-15. Delta 1.7450264844327 (M 45), ...325 (M 57), M 33 had ...328: the differences 3e-13 are the harmonic truncation, not noise.
Harmonic tail printed by conv.py: 2e-8 (M 45), 3e-10 (M 57).

## F3, 16:46 UTC: centre chain M 73 then M 85 at J 90 (conv.py go, one thread, 2 to 4 GB)

Time: M 73 40 +- 20 min, M 85 80 +- 40 min (n = 4 K (J+1) = 13.5k and 15.7k unknowns; M 57 J 70 with n 8.2k took 533 s, cubic in n).
Result: converges to |R| < 1e-14. Harmonic tail 1e-11 +- 1 decade (M 73), 1e-12 to 1e-13 (M 85): the tail falls by e^-4 per 12 harmonics.
J 130 is not run: n = 22.6k at M 85 needs 4.1 GB for the Jacobian and as much again for its LU, over the 8 GB cap. The coefficients above p 90 at r 0.04 are (0.04/0.0674)^90 = 1e-20 of the leading ones.

## F4, 17:00 UTC: whole-bound runs with M2 = M + 24, Lm = M2 + 14, N1 = J + 12 (J 90, s 2, J0 90)

Control (M 13, M2 27, Lm 41, N1 102) took 217 s, of which Mats 171 s. Scaling from that: M 33 (M2 57, Lm 71) 18 +- 8 min, M 45 (M2 69, Lm 83) 30 +- 15 min.
Forecast results (op norm in H): a_dag grows about e^{0.5} per harmonic step of 2 (1.75e8 at M 33 in l1); b_N (op) 5 to 60 and not falling with M; c 0.09 +- 0.03; d_N 0.52 +- 0.04.
Verdict forecast: b_N alone already exceeds the 2 that d = 0.8 allows, at M 33 and M 45, so the test fails there without any Q term (D1 at distance 25 gives bQ above 1e3).

## F4 score (17:26 UTC)

M 33 (M2 57, Lm 71): Mats 859 s, all 962 s (forecast 18 +- 8 min: 16 min, inside). M 45 (M2 69, Lm 83): Mats 1308 s, all 1457 s (forecast 30 +- 15: 24 min, inside).
a_dag 8.9e7 at M 13, 33 and 45 alike (forecast: grows with M: WRONG, it is set by one weakly determined mode, sigma_min of the weighted block 1.1e-8 at all three).
b_N (op): 0.545 at M 33 and 45 (forecast 5 to 60: WRONG; the neighbors in harmonic are small once M >= 33, the largest column is the power J+1 column at harmonic 1, 0.49). c 0.071 (forecast 0.09 +- 0.03: inside). d_N 0.352 (M 33), 0.277 (M 45): fewer columns than the section (forecast 0.52 +- 0.05: WRONG for this M2, right for M2 large).
bQ by D1 at distance 25: 1.5e7. Verdict forecast "fails at M 33 and 45 without Q" WRONG: it fails only because of Q.

## F5, 17:27 UTC: M 33 with M2 109 (distance 77 for bQ near 1), Lm 123, N1 102, J0 90, centre c90_73 (J 90, M 73)

D1 at the M 73 centre (t_cut.py): bQ 12.8 at k 70, 0.105 at k 85, so bQ = 1 near k 77 (J0 90); J0 45 needs k 85 for 2.2.
Time: Mats 75 +- 30 min (nc 92*55 = 5060, rows 103*124; 3.5 x the M 45 run), memory 3 +- 1 GB.
Result: d_N 0.55 +- 0.03 (the section value 0.552), c 0.07, b_N 0.55, bQ 1 +- 0.5 (D1), a_dag 8.9e7. d = sqrt(d_N^2 + D2^2 + dH^2) = 0.85 +- 0.03 with D2 0.2.
Test b c < (1 - a)(1 - d): b c = 0.1, (1 - d) = 0.15: closes by a hair or fails; I forecast it FAILS with the quadrature d (0.6 of the time) and closes if d is the measured section 0.552 plus Lemma C measured (0.551).

## F5 score (18:20 UTC)

M 33 M2 109 Lm 123, J0 90: Mats 2726 s, all 2850 s (forecast 75 +- 30 min: 47 min, inside). Memory under the 4.5 GB cap.
d_N 0.3524 (forecast 0.55 +- 0.03: WRONG; identical to the M2 57 run to 12 digits, so the far-harmonic columns add nothing to d_N; the control's 0.518 was a block of 13), c 0.0707 (inside), b_N 0.5447 (inside).
bQ: the run gave 27.2 against forecast 1 +- 0.5: the Fields at L 123 hold rounding noise past the centre's 73 harmonics, and e^{sigma |mu|} blows it up (Op_sigma inf above sigma 0.26). With the fields at L 90 (the centre's own content) bQ = 1.36 (forecast inside). Fix: far_weighted_whole.high_terms uses Lop 90.
Test with the placeholder D2 0.2: d 0.7335, b 1.465, b c 0.103 < (1 - a)(1 - d) 0.267: closes. Forecast "FAILS with the quadrature d, 0.6" WRONG.
phiabs D2 (sqrtCR, nu1 109): 0.1619 (J0 90), 0.1630 (J0 45); nu1 121: 0.1358, 0.1366.
Centre defect in H (J0 90): M 73 2.1e-15, M 85 2.6e-15, against the 1.8e-14 the test needs at Z 0.85 (6e-14 at Z 0.7).

## F6, 18:25 UTC: the same run with J0 90 and 45 on one build of the columns, D2 measured (0.16192, 0.16301)

Time 50 +- 10 min (Mats 45 min, two weights 2 to 3 min each). Result: J0 90: d 0.724 +- 0.002, Z (max) 0.85 +- 0.01, test closes with margin 2.7.
J0 45: a_dag 1e8 +- 0.5 decades, bN 0.55 +- 0.05, bQ at k 77: 20 (from the a_dag of J0 90; D1 at J0 45 needs k about 95), so b 20 and the test FAILS at J0 45 with this M2.

## F6 score (19:00 UTC)

Two-weight run on one build (M 33, M2 109, Lm 123), 18:21 to 18:56: J0 90 closes (d 0.7241, b 1.465, b c 0.1036 < 0.2759, Z 0.8466, needed defect 1.73e-14, 9.98e-15 with sqrt 3, centre 2.08e-15). Forecast d 0.724 +- 0.002, Z 0.85 +- 0.01, margin 2.7: all inside (margin 2.66).
J0 45 FAILS at M2 109 (forecast: fails): a_dag 6.52e7 (forecast 1e8 +- 0.5 decade: inside), bN 0.542 (inside), bQ 15.0 (forecast 20: inside), b c 1.06 > 0.270.
Scan with the measured a, bN, c, d_N, D2, dH (t_scan_m2.py): J0 90 closes from M2 109 (Z 0.85) and has Z 0.774 from M2 121; J0 45 closes from M2 115 (Z 0.944, needed defect 3.5e-15, below the centre's 4.2e-15, so not with margin) and has Z 0.78 from M2 127.

## F7, 19:02 UTC: M 33, M2 127, Lm 141, J0 90 and 45 (d2 0.16192, 0.16301 from nu1 109, an upper bound since D2 falls with nu1)

Time 75 +- 20 min (Mats 2726 s at M2 109 scales with nc and rows: x1.35), memory 4.5 +- 1 GB.
Result: d_N 0.3524 and 0.3517 to 6 digits (same as at M2 109), b 0.545 / 0.551, Z 0.774 / 0.780, closes at both weights; needed defect with sqrt 3: 2.2e-14 (J0 90) and 3.1e-14 (J0 45), against the centre's 2.1e-15 and 4.2e-15.

## F8, 19:05 UTC: the block alone with weight 1 (s 0), M 33, M2 35, Lm 49: a_dag in l2 and the l1 column-sum norm of X' (the sum norm's a_dag)

Time 3 +- 2 min. Result: a_dag (l2, weight 1) 8.9e7 +- 0.3 decade (the weight at J0 90 is 1 to 7 over the block); l1 a_dag 1e8 to 5e8 (F4 quoted 1.75e8 in l1).

## F9, 19:07 UTC: rho sensitivity, r 0.035, 0.045 and 0.050 (r 0.04 is the base), block alone (M 33, M2 35, Lm 75), J0 90 and 45, with D1 and Lemma C at M2 109

Time 4 +- 2 min each. Result: a_dag falls with r (the note: x47 from r 0.040 to 0.045 at D 60); at D 100 I forecast a_dag 3e7 +- 1 decade at r 0.045 and 1e7 +- 1 decade at 0.05, b_N and c rise (0.8, 0.1), dH rises 0.61 -> 0.68 +- 0.05 -> 0.80 +- 0.1, and Op_sigma (so bQ) goes inf at a smaller sigma: bQ at k 77 changes by a factor of 3 +- 2 decades at most; verdict: r 0.045 closes with a smaller margin, r 0.05 fails (b c above 0.2 from c and b_N).

## F9 score (19:40 UTC)

rho sweep, block alone (M 33, M2 35), J0 90: a_dag 1.77e9 (r 0.035), 8.9e7 (0.040), 9.8e6 (0.045), 1.75e6 (0.050): falls 1000x over the range (forecast 3e7 and 1e7 at 0.045/0.05: a_dag at 0.045 is 3x smaller than forecast, at 0.05 5x smaller: inside a decade). bN 0.65, 0.545, 0.470, 0.414 (forecast: rises: WRONG, it falls with r), c 0.059, 0.071, 0.084, 0.103 (rises: right), dH 0.663, 0.611, 0.577, 0.563 (forecast: rises, WRONG: it falls with r, since the floor is alpha sup|c|^2/r).
bQ at M2 109 (k 77), J0 90: 0.28 (r 0.035), 1.36 (0.04), 243 (0.045), 1.2e5 (0.05): the strip sigma where Op_sigma stays finite shrinks with r. Verdict forecast "r 0.045 closes with a smaller margin, r 0.05 fails" holds only through bQ at this M2: both close with a larger M2.

## F7 score (19:58 UTC)

Run took 15 min once Mats finished (unit 19:02 to 19:56 = 54 min wall; forecast 75 +- 20: faster by 21 min, inside the band's edge); t_mats 3221 s. d_N 0.352399200131816 and 0.3517439595795029: identical to 15 digits with M2 109 (hit). b 0.5447 / 0.5508 (forecast 0.545 / 0.551, hit). Z 0.7739 / 0.7802 (forecast 0.774 / 0.780, hit). Needed defect with sqrt 3: 2.17e-14 / 3.15e-14 (forecast 2.2e-14 / 3.1e-14). With the review's 1.22: 3.08e-14 / 4.47e-14. Closes at both weights. D2 and dH were not recomputed at M2 127: D2 is the M2 109 value (an upper bound, it falls with nu1), dH does not depend on M2.
