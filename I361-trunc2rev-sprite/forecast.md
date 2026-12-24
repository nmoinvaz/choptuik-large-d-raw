# Forecast (written 2026-12-24 about 21:03 UTC (clock at the next command: 21:09), before reading sections 2-4 of A_all_truncation2.md)

Inputs: sha256 of ~/in361/inf130.{log,json} match the raw-data repository (cc5dcaee..., b8c874d4...).

Where an error is most likely, in order:

1. Lemma N' at the shifted complex point Y + t e (|t| = tau e^(-sigma|mu|)). The integral norm <E> of the
   shifted point must add <Y e> and <e^2>: with e at power j the product has power l + j, so (I2) holds, but
   the weight e^(sigma|mu|) of e and the power scaling rho^j must both go into ||e||, and the shifted
   Theta must use the shifted <E>, gamma-hat and y at once. Likely slip: <E> or gamma-hat taken at the
   center instead of at the shifted point in one of the pieces (a_c, a_W, Z, Phi). Probability 25%.
2. The class boundaries at m0 = M2 = 101: a column with |mu| = 101 or 103 in no class (Z_A's definition in
   nk_point `bounds` may stop at M2 - something, or Z_hi may cover j >= 62 only up to M2), or Lemma D'
   with m1 = 103 at M = 135 needing M_b < m1 - s and the near-chain tail e^(-sigma s) with sigma_d.
   Probability 20%.
3. A term that does not fall with M (n_c, n_Z, Omega_sigma, D_sigma at sigma_d = 0.425 involve y_sigma
   at a large weight: not M-dependent but large), or the one-factor-C-hat vs two-factor use in a_W, Theta.
   Probability 10%.

Forecast verdict: T' stands from 135 on (65%); from 137 or 139 (20%); from a larger M (10%); fails (5%).
Forecast of norms: <E>_sigma, <Y>_sigma agree with the note to 8 digits or better (their program is in
balls, mine too); Z_M, R_M, r_M agree to 6+ digits.
Forecast of "how low": about 125 is right to within +-6.

## Run: current nk_point.py at the log's arguments (the log's code hashes 2e56cf44b967 / 710f8e20c944 are in no commit)
Written 2026-12-24 21:25 UTC. Command (from solver/inner_conv, input the center file, no --cut, no --save):
  nk_point.py ~/in361/inf130.json inf 60 31 --Jc=130 --Mc=71 --M2=101 --goal=1e-20 --rho=41/1024
Forecast: 12 to 25 minutes (the log says 824 s on the author's machine; this sprite is shared), peak memory 2 to 3.5 GB.
Result: CLOSES with the same constants as the log to the printed digits (R 5.14e-16, |X'A| 5.95e4, block 0.0944, next 0.5203,
j > 61 0.5000, |mu| > 101 0.4342, w 1.1e-04, C 2.42e8); 75% they agree to every printed digit, 25% a few differ in the last digit
(different BLAS summation order), none larger than the logged one by more than 2%.

## Scored (2026-12-24, end of the work)
- Verdict: "T' stands from 135" (65%): right. No error in N' or at the class boundary (25% and 20% for an error there): none found.
- The shifted point of N' is right (a planted Y = 0 instance shows why the shift is needed); the empty class is right, but at m0 = M2 the
  note leaves a gain unused (m0 below M2 gives 123): my third guess, "a term that does not fall", was wrong too, all fall.
- Norms: forecast 8 digits or better, got 16 digits (sigma 0, 0.3) and 9 to 10 digits (0.425, the file counts the fixed-point rounding).
  Z_M, R_M, r_M: forecast 6+ digits, got 8, 12, 7.
- "How low": forecast "about 125 right to within +-6". The number 123 is within 2 of 125, but the reason differs: 125 was said to need
  Theta' / 100, and a change of the search grid alone gives 123.
- Run of the current nk_point.py: forecast 12 to 25 minutes, 2 to 3.5 GB, same constants. Took 501 s, 1.7 GB; R and XA to the printed
  digits, every class below or equal to the log (block 0.0940 against 0.0944, next 0.5199 against 0.5203): inside the 75% case.
