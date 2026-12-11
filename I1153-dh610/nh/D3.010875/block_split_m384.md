# block split of the step at nh310875_it2_D3.010875_M384.npz (M 384, ks 250, block 21 of 21, edge 0.9 M)

14:52:12 block_split nh310875_it2_D3.010875_M384.npz: M 384, ks 250, kc 100, threads 10, hp rev 50a92af3
17:19:26 f64 step: |F| 1.1595e-02, |dz| 3.3852e+01, pivots 2.56e-05..1.80e+01 (8834 s)
17:19:27 solves done (8834 s)

max|dz| 33.85150867; max|dz_h + dz_r - dz| 3.553e-15 (ok, bar 1e-6 max|dz|)
the call's step (post - start)/lam: max|dz| 33.85150867; |dz_call - dz|/|dz| 0.000e+00 (ok)
against the logged max|dz| 33.85150867: ok

p1 energy at k >= 0.9 M (sum of squared harmonic amplitudes): dz 2.3923e+01, dz_h 1.2493e-02, dz_r 2.3104e+01
**share of dz_h: 0.0005; share of dz_r: 0.9658**
norms |dz_h|_2 2.7992e+00, |dz_r|_2 1.4241e+02, |dz|_2 1.4345e+02; cross term 2<dz_h,dz_r>/|dz|^2 0.0142; max|dz_h| 7.4204e-01, max|dz_r| 3.3109e+01

p1 energy of dz_h, dz_r and dz by order bin (10 bins of M/10):

| k range | dz_h | dz_r | dz |
|---|---|---|---|
| 0-37 | 1.643e-06 | 7.911e-01 | 7.909e-01 |
| 38-75 | 7.048e-04 | 1.355e+01 | 1.360e+01 |
| 76-114 | 2.044e-03 | 7.495e+00 | 7.492e+00 |
| 115-152 | 2.469e-03 | 8.123e+00 | 8.065e+00 |
| 153-191 | 3.072e-03 | 5.159e+00 | 5.086e+00 |
| 192-229 | 3.933e-03 | 8.069e+00 | 8.039e+00 |
| 230-267 | 2.343e-03 | 5.305e+00 | 5.320e+00 |
| 268-306 | 2.963e-03 | 1.110e+01 | 1.117e+01 |
| 307-344 | 1.035e-02 | 2.193e+01 | 2.266e+01 |
| 345-383 | 1.292e-02 | 2.410e+01 | 2.496e+01 |

**verdict: NOT HORIZON-DRIVEN**
