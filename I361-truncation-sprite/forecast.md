# Forecast (written 2026-12-24 ~16:05 UTC, before any bound is evaluated)

Step 3, the least odd M0 of the truncation theorem with the logged D = infinity certificate (J 60, M 31, rho 41/1024, Z 0.5203,
|X'A| 5.95e4 in the log, the task text says 7e4):

- Direct bound for columns beyond a harmonic m0 needs a = (m0 - s) w of about 1000 (Op of the M-model is about 3 times the logged 214
  because the linearized exponential is bounded by its propagator): m0 - s about 220.
- Columns up to m0 are compared with the full certificate's bounds. The value difference carries e^(-sigma (M + 1 - m0)) times a
  constant of about 3e8 at sigma 0.3 (weighted norms blow up above sigma 0.45: the center's norm at 0.5 is 120 against 12.9).
  That needs M + 1 - m0 about 75, and s about 65.
- Forecast: M0 = 360 (range 250 to 500). |X'A| matters little: block rows get a shift of 2 (M + 1) - 31 - m.
- Stated result: for every odd M >= M0 one zero of F_M in the ball of the certificate, and Y_M -> Y in norm, no rate.
- Compute cost forecast: the norms of the center's fields at sigma 0 take about 2 minutes, the bound table seconds.

## Forecast 2 (16:20 UTC): the cut-M pilot
`nk_point.py START_m31.npz inf 50 19 --Jc=90 --Mc=31 --cut=31 --M2=31` (block 50, 19; box ends at 32): forecast 10 to 20 minutes on this machine, memory under 2 GB, and a verdict
DOES NOT CLOSE with Z between 1 and 3, because the near columns next to M = 31 have 1/|A| gains too small (the F certificate needed M2 = 101 and a block of 31). A closing run needs a larger block, M_b near 27, and a wider margin M2 - M_b; this pilot only measures the cost.

## Forecast 3 (16:56 UTC): pilot 2, the center of the full run read at M_c = 31
`nk_point.py inf130.json inf 60 19 --Jc=130 --Mc=31 --cut=31 --M2=65 --goal=1e-20` (block 60, 19; columns to 65 = 2M + 3, so `wide` is 0). Forecast: 4 to 8 minutes, 1 GB, R near 10^-15, Z about 0.95 (the first pilot with J_c 90 gave Z 0.9511), and so CLOSES with r near 4e-14.

## Scores (written 2026-12-24 ~17:10 UTC)
- Forecast 1, M0 = 360 (range 250 to 500): got 261 (zcap 0.95; 255 at 0.99). In range, 27% below. The bound program took 2 s.
- Forecast 2, pilot at M = 31 (block 50, 19, Jc 90, M2 31): 10 to 20 min, under 2 GB, Z between 1 and 3. Got 441 s, 0.33 GB, Z = 1.7e15: wrong. The cause was a defect of cut_exponential (error summed through the Picard steps, powers above N dropped without a bound). Corrected; the pilot then gave Z 0.951 (213 s, J_c 90, R 8.5e-12, not closing for R).
- Forecast 3, pilot 2 (block 60, 19, Jc 130, M2 65): 4 to 8 min, 1 GB, Z about 0.95, closes. Got 520 s (8.7 min), 0.81 GB, Z = 0.7775, R 1.16e-15, r 1.04e-14, CLOSES. Time was 9% over the range, Z better than forecast.
