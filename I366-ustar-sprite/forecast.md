# Forecast (written 2026-12-23 07:5x UTC, before the runs)

Step 1 (table):
- Lemma S closes at r_p = 0.142 (0.9942), fails at 0.143. D on the ray (kappa 0.3): R+ sin(pi/4-0.3) = 0.00941; real segment to 0.01426.
- Path in D: needs a steeper spiral as u* grows; c about 0.05 at 0.0095, 0.09 at 0.0100, 0.13-0.2 at 0.0105-0.0120. (r1 <= 0.0094.)
- B5(1)'s constants over the cells of the path (not the sector): R_Phi grows like |z|^k: 110 at 0.0092, about 150 at 0.0100, 250 at 0.0120. Small effect on ln n0.
- (H8)(ii) delta_Phi: 187.5 at 0.0092, 281 at 0.0093; remainder part x1.8 per 1e-4: about 700 at 0.0095, > 1e4 at 0.0100. The reference 200 is a choice (data enters B5(1)'s start vector linearly), the limit is whether B8 closes at all.
- J1 H2 closes up to about u* = 0.015 (growth e^{1/(2 s0) - 1/(2u*)} x 9.8e7 against pad); r_tot < 1 up to about 0.016.
- ln n0 forecast (pieces: 1/(2u*), (1-mu) ln u*, flow sum x1.3 per step in c): 0.0095: 77.6; 0.0100: 75.0; 0.0105: 72.5; 0.0110: 70; 0.0120: 66, if nothing fails. Expect B8/(H8) to be the first thing that fails, near 0.0100 to 0.0105.

## Forecast of ln n0(u*) from the pieces (written 07:5x, before any flow sum at a new u*)
ln n0 = ln C_E + 11.68 (the record: 79.55 - 67.93; review 79.40 - 67.72), ln C_E = 1/(2u*) + (1-mu_hi) ln u* + ln||V^-1|| + ln(sum x_Phi),
mu_hi = 1.7313, ln||V^-1|| = 0.393. Flow sum guess = 13791 (review) x u*/0.0092 x f(c) x (R_Phi path / 60)^0.6, f(c) from B_chain 17.3's c-scan.
| u* | 1/(2u*) | (1-mu) ln u* | sum x_Phi guess | ln C_E | ln n0 |
| 0.0095 | 52.63 | 3.41 | 22 000 | 66.4 | 78.1 |
| 0.0100 | 50.00 | 3.37 | 39 000 | 64.3 | 76.0 |
| 0.0105 | 47.62 | 3.33 | 52 000 | 62.2 | 73.9 |
| 0.0110 | 45.45 | 3.30 | 87 000 | 60.5 | 72.2 |
| 0.0120 | 41.67 | 3.23 | 250 000 | 57.7 | 69.4 |
Below e^73.89 the records are not certified (B8's L0, B5's n0exp), so the floor is 73.89 unless those are rerun at a lower L0.
Hypotheses forecast to fail first: (H8)(i) by B8's full mode at Z_B > 0.0093 (seen: fails at 0.0094); then nothing before the real segment
(R+/sqrt2 = 0.01426 at r_p = 0.142). I expect J1's H2 and r_tot to close up to 0.012.

## Scores of the step-1 forecast (08:40 UTC)
Flow sums (K_f, r_p = 0.142, c from the geometry, margin 0.985): 14 285, 21 841, 37 991, 67 575, 215 484 at 0.0095, 0.0100, 0.0105, 0.0110, 0.0120
against my guesses 22k, 39k, 52k, 87k, 250k (all too high, by 1.4x at most). ln n0 (B7, scan from 55): 77.65, 75.45, 73.60, 72.00, 69.35
against 78.1, 76.0, 73.9, 72.2, 69.4 (error <= 0.55, all high). B8's full mode: forecast "fails near 0.0100 to 0.0105", got closes to 0.0093, fails at
0.00935 (earlier than forecast). J1's H2 and r_tot "close up to 0.012": r_tot closes with G5 as written only for ln n >= 68.0, 72.5, 76.5, 83.5 at
0.0100, 0.0105, 0.0110, 0.0120 (missed: G5 uses the largest x of the gap over z1); with G5 split at s0 from 50.5 to 55.
Step 3 kappa: forecast "small gain": kappa 0.25 and 0.2 at u* = 0.0105 give 29 700 and 27 703 against 37 991 (-22 %, -27 %): ln n0 -0.25, -0.32.

## Forecast, 08:40, before the r_p scan (R_Phi of the path cells falls steeply with r_p: 278 at 0.142, 85 at 0.141, 55 at 0.140 for u* = 0.0105)
Flow sum at u* = 0.0105: r_p 0.140: 9 000 to 14 000 (forcing falls x5, c rises 0.067 -> 0.082); 0.139: about the same. At 0.01199: r_p 0.140: 40 000 (c 0.153), 0.139: 35 000.
ln n0: 0.0105 at r_p 0.140: 72.3; 0.01199 at r_p 0.139: 67.5. Whether J1 as written (needs ln n >= 83.5 at 0.0120) lets 0.012 stand: no; the split is needed.

## Scores, 10:10 UTC (chains)
r_p scan: forecast flow sum at u* = 0.0105, r_p 0.140: 9 000 to 14 000, got 9 092 (r_p 0.139: 8 978); at 0.01199, r_p 0.139: 35 000, got 22 235; r_p 0.140: 40 000, got 31 306 (too high).
ln n0 at the best r_p: forecast 72.3 (0.0105) and 67.5 (0.01199); got 72.15 and 67.10 (chain B, L0 = 67). Chain A needs G5 as written closed: forecast "no", got J1 from 73.0 (n0 = e^73.0, not B7's 72.15).
Estimate for chain C (u* = 0.012996, r_p 0.139; made after the r_p scan, before the chain): ln n0 about 64.8 from 1/(2u*) + 3.18 + 0.39 + ln 56 244 + 11.76; got 64.80.

## Forecast, 10:36 UTC, before the three final chains (b1_ustar_chain.sh at A, B, C, the committed records)
Time: 45 min each on a shared machine (about 35 CPU minutes). Result: the same n0 as the hand-run chains (73.0, 67.10, 64.80 -> L0 65) and ln C7 within 0.002 of 50.853, 45.819, 43.477; the records differ from the hand-run ones in the 5th digit
because b1_ustar_table.py's cells now go through la.py. Controls: all exit 1 as before.

## Scores of the final chains (11:15 UTC)
Time: 38 min each (35 to 40; forecast 45). Results: n0 equal to the hand runs (72.15 -> J1 73.0; 67.10; 64.80); ln C7 50.853, 45.819, 43.477 (hand runs 50.853, 45.819, 43.477: equal to 3 digits; forecast within 0.002: yes).
Chain B's flow sum 22 332.8 against the hand run's 22 329.4 (la.py cells: 1.5e-4 relative; forecast "5th digit": right). All controls exit 1. A control that exited 0 once (label sign, eps_flow = inf) was not forecast.

## Forecast, 11:25 UTC, chain D (u* = 0.00929296 = 0.0964^2, r_p 0.139, L0 = 78.5: B8's full mode at rho_max = 0.0093 covers it, no Lemma C and no (M) needed)
Flow sum 7 000 to 8 000 (c 0.024); ln C_E = 53.80 + 3.42 + 0.39 + ln(7 500) = 66.5; B7 n0 = ln C_E + 11.76 = 78.25 (range 78.1 to 78.4), C7 = e^56.4 +- 0.3; time 40 min.

## Scores, chain D (12:10 UTC)
Flow sum 6 823 (forecast 7 000 to 8 000: 3 % low); n0 (B7) 78.10 (forecast 78.25, range 78.1 to 78.4: at the edge); ln C7 56.833 (forecast 56.4 +- 0.3: 0.13 above the range); time 40 min (forecast 40: right).
A relative-path rerun of chain B (`outBtest`, `b1_ustar_chain.sh outBtest ...`, 36 min): every record equal to the committed B's except times and paths.
