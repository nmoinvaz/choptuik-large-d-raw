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
