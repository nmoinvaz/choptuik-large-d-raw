# Order (k3) predictions, written 06:13 UTC before any run (order start 06:12:34, cap 09:12, kill at the cap)

States (stored, no solve, extracted from origin/main; sha1 in inputs/k3/SHA1S.txt):
- D 3.0200: `I1153-dh610/march/mqfr_D3.0200_M320.npz` (converged, |F| 6e-28, replanned restart of the fail state)
- D 3.0150: `I1153-dh610/nh/D3.015/nh3150r_D3.0150_M320.npz` (|F| 1.6e-28)
- D 3.0115r: `I1153-dh610/nh/D3.0115/nh3115r_D3.0115_M320.npz` (|F| 6.4e-28)
Tool: `weak_dir.py --w 8 --threads 14`, sigma = exact |J x_j| (double-double jvp), no error bar (one state each; the LU agrees to 4 digits at M 320).
The fit points: these three, rn mq 3.0220 (1.516e-7), nh3140r 3.0140, nh3130r 3.0130, nh3125r 3.0125, nh3120r 3.0120 (order (h), same tool): 8 points.
t5 wrote "7 points"; I fit all 8 and the 7 without 3.0125 (the one not in the order's list) and say both.

## Predictions
1. sigma_1 at each D (exact):
   - 3.0200: 2.0e-7 (range 1.7..2.5e-7). dh610's jac_diag at the 3.0200 fail state: 2.106e-7; the converged state differs a little.
   - 3.0150: 5.0e-7 (range 4.2..5.8e-7). Band-edge family, rises toward lower D by 8..12% per 0.0005 (order (h)).
   - 3.0115r: 7.8e-7 (range 7.0..8.4e-7). dh610's value at this state is 7.793e-7.
2. sigma_1 does not keep falling below 3.022: at M 320 it rises as D falls, from 1.5e-7 at 3.0220 to about 8e-7 at 3.0120, and turns at about 3.012 when the low-k family takes over (falls toward lower D).
3. Weakest vector: 3.0200 and 3.0150 band-edge centre p-field harmonics (k 285..317, Delta part < 1e-7); at 3.0115r the low-k vector (median k about 60..80, Delta part about 5e-6).
4. Law, fitted through `solver/proof/la.py` lstsq, log10 sigma against log10(D-3) (power) and against 1/(D-3) (exp(-c/(D-3)); c comes out negative since sigma rises): over 3.022..3.012 the two are nearly equally good (the range of D-3 is only a factor 1.8), so neither wins by more than 0.02 in rms of log10; both have rms above 0.03 over all 8 points because of the turn at 3.0120/3.0115 (65%). Power exponent about -2.5..-3.5. A law that "falls" (positive c, positive exponent) does not fit: 95%.
5. The weakest vector at 3.0115r is the same as dh610's p1 k 63 (Delta 5e-6): cosine of the two vectors' centre-p1 harmonic profile above 0.9 (60%). Normalizations differ, so the comparison is of directions: the profile |x_k| over k of the centre p1 field after unit normalization of each, and the Delta part relative to the centre part.
Falsified if: any sigma_1 outside 2x of its point value; sigma_1 at 3.0200 or 3.0150 below the 3.0220 value 1.5e-7; the weakest vector at 3.0115r has median k above 200; a falling law fits all points with rms below 0.03.

## Scored 06:58 UTC (runs 06:14..06:51, 3 states, all controls pass)
1. sigma_1: 3.0200 2.134e-7 (pred 2.0e-7, range 1.7..2.5): in range. 3.0150 5.100e-7 (pred 5.0e-7, range 4.2..5.8): in range. 3.0115r 7.793e-7 (pred 7.8e-7, range 7.0..8.4): in range; equal to dh610's 7.7934e-7 to 1e-12.
2. sigma_1 does not keep falling, it rises to 8.2e-7 at 3.0120 and turns at 3.0115r: right.
3. Vectors: 3.0200 and 3.0150 band-edge centre (median k 307, 309; Delta amplitude 5e-12, 1e-10), 3.0115r low-k (median 77, Delta 5.24e-6): right.
4. Law: power rms 0.038 dex, exp 0.058 dex over the 8 points (both above 0.03; difference 0.0199, under the 0.02 I allowed by 0.0001); power exponent -2.67 in 2.5..3.5: right. No falling law fits sigma_1: right.
5. Same vector as dh610's: |cos| 1 - 7e-15 (pred above 0.9): right, but not independent (see README).
