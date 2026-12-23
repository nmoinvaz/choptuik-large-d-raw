# Forecast (written before steps 3 and 4)

Written at the time of the date line in start.txt + about 35 min.

Step 3 (my transport of the 7x7 secant system z1 = 0.0005 -> u* = 0.00919681, own series, flint at 160 bits, midpoint only):
- Runtime: series 1-3 min, transport under 2 min per setting. Result: ||R~(u*)||_inf between 0.05 and 0.07, taken as
  the numerical variation 0.0600 at 0.0091 scaled up a little to 0.00919681 (about 0.0605). Ratio to eps_flow = 0.0857:
  0.70 (range 0.6 to 0.8). The mutation dropP (P <- Phi coupling dropped) must change the number by more than 20%.
Step 4 (majorant and linearized flow):
- Sum of x_Phi over mu at u* with my sampled constants: between 3000 and 17405 (my sampled sup is not a rigorous sup, so
  below theirs); true linearized flow at n = e^80 stays below the majorant at all sampled points, ratio of the
  true |V_Phi| to x_Phi between 0.05 and 0.5 (their own note says x >= actual |Z1| by at least 1.17x in the quoted
  checks, so I expect a ratio of at most 0.85 there).
- Most likely failure: a mistake of mine in the exact eps-system; I expect two or three iterations on that.
Step 5: ln n0 = 79.60 and ln C7 = 58.301 reproduced to 0.01; the split 5.00 = 4.45 + 0.06 - 0.70 ... to check (the text
  gives -4.45, -0.06, +0.70, -1.20: sum = -5.01, not 5.00 exactly; I forecast a rounding gap of 0.01).
Verdict forecast: holds with gaps (the 2 eps0 vt_lip term lacking 1/sin(phi) on the spiral; lemma S domain across
arg z = 0; "every n" from one L0).

## Scoring (written at 04:08 UTC)
- Step 3: forecast ||R~|| about 0.0605, ratio 0.70 (0.6-0.8), dropP changes it by over 20%. Got 0.0608 +- 0.0003, ratio 0.71; dropP gives
  0.101 (+67%). Hit. Runtime forecast 3 min per setting: right (80 s per z0 = 1e-4; 15 min for z0 = 1e-5).
- Step 4: forecast my sum between 3000 and 17405: WRONG, my entrywise majorant gives 46794 (cruder than theirs by 2.7). True flow
  ratio forecast 0.05-0.5: Phi at 0.04-0.09 is below the range, P and C inside. Two or three iterations on the eps-system: needed
  about five (series truncation, P(0) = -+ iA, Laurent worry, BDF complex, corner spline).
- Step 5: forecast reproduction to 0.01 and a 0.01 gap: right (79.564 -> 79.60, 58.301; split -5.018 against -5.01 quoted).
- Verdict: forecast "holds with gaps": the vt_lip slip (right), lemma S domain (right, and stronger: a disc cannot even contain
  panel 96), "every n" (wrong: no gap found).
