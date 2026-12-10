# D 3.0145: horizon-harmonic variants of the predicted start (desk check, no solve)

Order: t5, 10 Dec 14:30 UTC. Each variant replaces the high harmonics of `a_h` and `m_h` of the predicted start `nh3145s`
(a parabola through 3.0150, 3.0155, 3.0160) and evaluates the residual block by block on the same plan (1684 steps).
Z1 = nh3150r (3.0150), Z2 = nhr 3.0155. The bar is a start |F| of 1.5e-2.

| variant | high harmonics of a_h, m_h |
|---|---|
| H0 | k >= 60 held at Z1 |
| H1 | k >= 60 extrapolated linearly, 2 Z1 - Z2 |
| H2 | k >= 40 held at Z1 |
| H3 (extra, mine) | H0, and the same k >= 60 hold on the fields of node 20 (p, m, a, c) |

## Predictions (written 14:3x UTC, before any variant is evaluated and before the signed coefficients are read)

Seen so far: |coefficient| of a_h at k 80 is 3.3e-7, 3.9e-7, 4.3e-7 at 3.0160, 3.0155, 3.0150 and 8.8e-7 in the prediction;
the k >= 200 floor of a_h is 1.9e-7 to 3.0e-7 (a flat floor, not a decaying tail); node 20's a shows the same.

1. The predicted k 80 magnitude is not what a parabola through three smooth signed values gives (about 4.7e-7), so the signed
   coefficients (cos and sin) rotate or change sign between the three D. I expect they do not change sign smoothly.
2. H0: the horizon block falls by a large factor but stays above the bar: 0.3 to 5 (my point value 1). Reason: the horizon block
   amplifies a k 80 error of about 5e-7 by about 3e7; holding at Z1 leaves the D-to-D change of the floor, 1e-7 or so.
   t5's reading (below 1e-2) would need the floor to be smooth in D, which the doubling of the magnitude argues against.
3. H1: worse than H0 or equal (1 to 20), since linear extrapolation doubles whatever changes between Z1 and Z2.
4. H2: close to H0 (within a factor 2), since the amplification is at k 70 to 85.
5. H3: below H0 if node 20 feeds the horizon block's high harmonics: 0.05 to 2.
6. In every variant the largest other block is the same node block as now (5->6, 3.8e-3) to within 5%, and the overall max
   is the horizon block.
7. No variant passes the bar (the start stays above 1.5e-2): confidence 65%.

## Result (14:35 UTC; `desk_h.py make`, `run_desk_h.sh`, `desk_h.py table`; control `selftest --mutate low` exits 1)

Same plan (1684 steps) in every row. Unchanged elsewhere: the largest block outside the horizon is block 6, 3.838e-3.

| state | overall max abs F | horizon block 21 | largest other block | passes 1.5e-2 |
|---|---|---|---|---|
| predicted | 1.5504e+01 | 1.5504e+01 | 3.8381e-03 (block 6, x 0.0025-0.005) | no |
| H0 | 4.1246e-03 | 4.1246e-03 | 3.8381e-03 (block 6) | yes |
| H1 | 3.8381e-03 | 2.6652e-03 | 3.8381e-03 (block 6) | yes |
| H2 | 4.1257e-03 | 4.1257e-03 | 3.8381e-03 (block 6) | yes |
| H3 | 4.1128e-03 | 2.4094e-05 | 4.1128e-03 (block 20, x 0.95-0.975) | yes |

The K3 x P3 prediction for the start was 4.1e-3: H0 and H2 give 4.12e-3.

Signed coefficients (`desk_h/signed.md`): they are not smooth in D. a_h k 78 cos: +6.7e-8, -2.2e-7, -2.5e-7 at 3.0160, 3.0155, 3.0150
(sign change); k 78 sin: +2.7e-7, +1.7e-7, -1.8e-7 (sign change); k 80 cos: -2.9e-7, -2.6e-8, +3.5e-7 (sign change).
m_h k 79 sin: -1.2e-5, -1.3e-5, +4.0e-6. The parabola carries them to 8.5e-7 (a_h k 80 cos), 4.0e-5 (m_h k 79 sin).

Band maxima of |harmonic| (m_h): k 60-100: 2.2e-5, 2.4e-5, 2.4e-5 at 3.0160, 3.0155, 3.0150, predicted 6.6e-5;
k 240-320: 4.6e-5, 5.2e-5, 5.8e-5, predicted 3.4e-4 (5.9x the last). a_h k 100-160: 2.9e-7, 3.2e-7, 3.7e-7, predicted 1.5e-6 (4x).
The three states' high harmonics behave as uncorrelated values; the parabola's weights at 3.0145 (3, -3, 1) multiply an
uncorrelated amplitude by sqrt(19) = 4.4.

## Scores of the predictions

| # | prediction | outcome |
|---|---|---|
| 1 | signed coefficients rotate or change sign | hit |
| 2 | H0 horizon 0.3 to 5 (point 1), above the bar | miss: 4.1e-3, below the bar (t5's reading held) |
| 3 | H1 worse than or equal to H0 | miss: better, horizon 2.7e-3 |
| 4 | H2 within a factor 2 of H0 | hit: 4.1257e-3 vs 4.1246e-3 |
| 5 | H3 horizon 0.05 to 2 | miss: 2.4e-5 (the residual moves to block 20, 4.1e-3) |
| 6 | largest other block is block 6 to 5%, overall max is horizon | hit for H0, H1 (overall max is block 6), H2; H3 differs |
| 7 | no variant passes | miss: all four pass |
I underrated how much the amplitude of the high harmonics alone set the residual: its size was set by the 4-6x growth of the
noise-like floor under the parabola, and the signed values' rotation did not matter beyond it.
