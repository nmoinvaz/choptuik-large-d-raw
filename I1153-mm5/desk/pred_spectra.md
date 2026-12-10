# desk/pred_spectra: band-edge content of the M 320 march states (written 2026-12-10 23:03 UTC, before any spectrum was computed)

## Units (a correction to my 22:59 report)
My `diag_seed.py` took rfft of the M-point block, so its "q 158-163 of the 768-point grid" were indices of an M-point transform, not harmonics. The kernel's own
transform (`resample_z`) extends each M-point block by parity to 2M points (theta_j = pi j / M, blocks odd, even, then odd, odd, even, even per node, then odd, even) and
the band is the harmonics k = 0 ... M, with the edge k = M (320 at M 320, 384 at M 384). Here q is that k. t5's "q 150-160" becomes k in [0.9375 M, M] = [300, 320]
(the same 6% window below the edge; at M 384 [360, 384]). The F residual's peak I read as "158-163" is then at k about 316-326 by doubling, the M 320 edge:
the conclusion stands, the unit label was wrong. Also the F blocks: F block b is the segment from node b-1 to node b, so the valley segment [0.005, 0.02] (segs[6]) is F block 7;
the 2e-3 sat at blocks 5-7 (x from 0.0013 to 0.02), block 6 = [0.0025, 0.005], not at the valley segment alone.
Layout of z: centre data 2M, then node i at 2M + 4M i (4 components of M each; component 3 is c), horizon data 2M, Delta.

## What is measured (no Newton, no solve)
Per node block (and the valley pair, nodes 6 and 7 = x 0.005 and 0.02, the segment's two ends): the amplitudes a_k = |rfft(parity extension)|_k for each component.
- P = the largest a_k over the block's four components (the segment's largest mode), T = the largest a_k over k in [0.9375 M, M] over the components. Tail ratio R = T / P.
- Decay rate alpha: least-squares slope of ln(env_k) against k over k in [M/2, 0.9375 M], env = running maximum over 8 harmonics (the spectra of even and odd blocks have zeros);
  reported in e-folds per harmonic, and as the drop of amplitude per 10 harmonics. A fit with env below 1e-26 (arithmetic floor) is flagged and not used.
- Planted control, before real states: a block with amplitudes exp(-0.05 k) must give alpha 0.05 and R = exp(-0.05 x 0.9375 M) (to 1e-3 relative); with `--mutate` (alpha 0.06 planted)
  the same check must fail.
- At D 3.022 (rn rows, four D: 3.0220, 3.0240, 3.0260, 3.0280, both M 320 and the M 384 solution): the M 320 R and alpha next to the measured Delta(384) - Delta(320)
  (-2.735e-8, -1.380e-8, -7.26e-9, -3.97e-9); fit Delta(384) - Delta(320) = rho * R^gamma (log-log over the four D), and the M 384 states' own content at k in [300, 320]
  against the M 320's at the same k (what M 320 has at its edge against what the finer solution has there).
- Projection to the nh states (3.0150, 3.0145, 3.0140, 3.0135, 3.0130, 3.0125): Delta(384) - Delta(320) = rho * R^gamma, then L by the midpoint formula. This is an ESTIMATE, not a bound: it
  carries the rn calibration to another chart (half-node, designed h), four calibration points, and one exponent; no rigorous bound follows from a spectrum. The march row's stated
  err is the csv's spread column (an estimator range across runs of the same point), not a truncation error.

## Predictions
| D | valley tail ratio R (k in [300, 320]) | alpha per harmonic | Delta(384) - Delta(320), projected |
|---|---|---|---|
| 3.022 rn (M 320) | 1e-8 (1e-11 to 1e-5) | 0.06 (0.03 to 0.12) | measured -2.7e-8 (calibration) |
| 3.028 rn (M 320) | 1e-9 (1e-12 to 1e-6) | 0.07 | measured -4.0e-9 |
| 3.0150 nh | 3e-4 (3e-6 to 1e-2) | 0.027 (0.012 to 0.06) | -6e-4 (1e-5 to 1e-2) |
| 3.0140 nh | 1e-3 (1e-5 to 3e-2) | 0.023 (0.010 to 0.05) | -2e-3 (3e-5 to 5e-2) |
| 3.0125 nh | 4e-3 (3e-5 to 1e-1) | 0.018 (0.008 to 0.045) | -8e-3 (1e-4 to 0.1) |
Basis: the M 320 -> 384 start |F| of 2e-3 (the correction M 384 asks of the M 320 state is 1e-3 relative, so the edge content cannot be much below that), and rho of order 1
from Delta(384) - Delta(320) / (R Delta) at 3.022 if R there is 1e-8. Alpha from R = exp(-alpha 300). The tail grows toward 3.0125: factor 5 from 3.0150 to 3.0125 (range 2 to 30):
the nearest complex singularity in theta approaches the real axis as D falls, alpha falls about as (D - 3)^2 (from 0.06 at 3.022 to 0.023 at 3.0140, a ratio 2.6 for a (D - 3) ratio 1.6).
The M truncation of L between neighbouring points: delta L = 13 (dDD(D+) - dDD(D-)) per point pair; with Delta(384) - Delta(320) of 2e-3 changing by about 30% over 0.001 in D,
delta L about 1e-2, so a size comparable to or above the 3.6e-3 gap of the claim. If instead R at 3.0140 is below 1e-5, delta L falls below 1e-4 and the claim stands.
