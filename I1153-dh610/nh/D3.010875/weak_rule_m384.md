# weak-vector rule: nh310875_it2_D3.010875_M384.npz -> nh310875m384_D3.010875_M384_ckpt.npz, lam 0.0078125, edge 0.9 M, M 384

max|dz| 33.85150867 against the logged 33.85150867: ok
sigma_0..3: 5.2075e-07, 7.1790e-07, 8.9267e-07, 9.2381e-07 (M 320, start: 7.249e-07, 8.199e-07, 8.258e-07, 1.290e-06)

span share |P_X dz|^2/|dz|^2 over the 8 weakest: **0.6024** (norm 0.7761)
vectors' high-order share (p1 energy at k >= 0.9 M, pooled): **0.6076**; each: 0.470, 0.025, 0.893, 0.670, 0.707, 0.820, 0.612, 0.663
harmonic coverage of each vector's p1 piece (1 = parity right; 0 = no p1): 1.000, 1.000, 1.000, 1.000, 1.000, 1.000, 1.000, 1.000
F's p1 energy (first M entries) at k >= 0.9 M: **0.0150**; harmonic coverage 1.0000; these entries hold 0.0000 of |F|^2

**verdict: AMPLIFICATION**

F's p1 energy by order bin:

| k range | share |
|---|---|
| 0-37 | 0.0000 |
| 38-75 | 0.0000 |
| 76-114 | 0.0000 |
| 115-152 | 0.0000 |
| 153-191 | 0.0001 |
| 192-229 | 0.0003 |
| 230-267 | 0.0018 |
| 268-306 | 0.0136 |
| 307-344 | 0.9673 |
| 345-383 | 0.0168 |

Addendum (not part of the rule): all of F, every block and field, rfft energy by fifth of the rfft index (low to high): 0.0366, 0.1462, 0.1958, 0.2232, 0.3982

F's squared norm by block (block 0 centre, block 21 horizon): largest block 21 0.439, block 6 0.418, block 7 0.071, block 5 0.039, block 8 0.013
