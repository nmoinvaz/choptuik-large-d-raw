# block split of the step at nh310875_it2_D3.010875_M384.npz (M 384, ks 250, blocks [6, 7, 21] of 21, edge 0.9 M, under 0.8 M)

17:25:03 block_multi nh310875_it2_D3.010875_M384.npz: M 384, ks 250, kc 100, threads 8, hp rev 50a92af3
19:28:49 f64 step: |F| 1.1595e-02, |dz| 3.3852e+01, pivots 2.56e-05..1.80e+01 (7426 s)
19:28:49 solve 1 of 4 done (7426 s)
19:28:49 solve 2 of 4 done (7426 s)
19:28:49 solve 3 of 4 done (7426 s)
19:28:50 solve 4 of 4 done (7426 s)

max|dz| 33.85150867; max|sum of parts - dz| 3.553e-15 (ok, bar 1e-6 max|dz|)
the call's step (post - start)/lam: max|dz| 33.85150867; |dz_call - dz|/|dz| 0.000e+00 (ok)
against the logged max|dz| 33.85150867: ok
the earlier run (block_split_m384_dz.npz): |dz - dz_ref|/|dz| 0.000e+00; part of block 21 against its dz_h 0.000e+00 (ok)

p1 energy of dz at k >= 0.9 M (sum of squared harmonic amplitudes) 2.3923e+01; at 0.8 M <= k < 0.9 M 2.3029e+01

| part | |.|_2 | max abs | share of the edge energy (k >= 0.9 M) | share of the under band | max abs F of the block |
|---|---|---|---|---|---|
| block 6 | 8.2988e+01 | 1.4753e+01 | 0.2351 | 0.3221 | 4.791e-03 |
| block 7 | 1.5766e+02 | 4.6120e+01 | 1.8766 | 1.6415 | 1.614e-03 |
| block 21 | 2.7992e+00 | 7.4204e-01 | 0.0005 | 0.0005 | 1.160e-02 |
| rest | 1.8358e+01 | 4.5289e+00 | 0.0115 | 0.0202 |  |

|dz|_2 1.4345e+02; cross terms sum_(i != j) <dz_i, dz_j> / |dz|^2 -0.5593

p1 energy by order bin (10 bins of M/10):

| k range | block 6 | block 7 | block 21 | rest | dz |
|---|---|---|---|---|---|
| 0-37 | 3.363e-02 | 5.440e-01 | 1.643e-06 | 9.709e-04 | 7.909e-01 |
| 38-75 | 3.115e+00 | 8.182e+00 | 7.048e-04 | 2.711e-02 | 1.360e+01 |
| 76-114 | 3.512e+00 | 5.373e+00 | 2.044e-03 | 3.438e-02 | 7.492e+00 |
| 115-152 | 4.006e+00 | 6.015e+00 | 2.469e-03 | 4.188e-02 | 8.065e+00 |
| 153-191 | 3.831e+00 | 5.008e+00 | 3.072e-03 | 9.856e-02 | 5.086e+00 |
| 192-229 | 2.977e+00 | 6.946e+00 | 3.933e-03 | 2.323e-01 | 8.039e+00 |
| 230-267 | 2.321e+00 | 6.309e+00 | 2.343e-03 | 2.312e-01 | 5.320e+00 |
| 268-306 | 2.668e+00 | 7.642e+00 | 2.963e-03 | 3.223e-01 | 1.117e+01 |
| 307-344 | 7.389e+00 | 3.655e+01 | 1.035e-02 | 4.662e-01 | 2.266e+01 |
| 345-383 | 6.016e+00 | 4.688e+01 | 1.292e-02 | 3.004e-01 | 2.496e+01 |

**edge mode driven by: block 7**
