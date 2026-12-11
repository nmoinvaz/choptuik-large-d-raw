# weak-vector rule: nh310875s_D3.010875_M320.npz -> nh310875_it1_D3.010875_M320.npz, lam 0.125, edge 0.9 M, M 320

max|dz| 1.163053715 against the logged 1.163053715: ok
sigma_0..3: 7.2488e-07, 8.1988e-07, 8.2584e-07, 1.2902e-06 (M 320, start: 7.249e-07, 8.199e-07, 8.258e-07, 1.290e-06)

span share |P_X dz|^2/|dz|^2 over the 8 weakest: **0.1021** (norm 0.3195)
vectors' high-order share (p1 energy at k >= 0.9 M, pooled): **0.5588**; each: 0.000, 0.959, 0.958, 0.576, 0.567, 0.492, 0.500, 0.418
harmonic coverage of each vector's p1 piece (1 = parity right; 0 = no p1): 1.000, 1.000, 1.000, 1.000, 1.000, 1.000, 1.000, 1.000
F's p1 energy (first M entries) at k >= 0.9 M: **0.0421**; harmonic coverage 1.0000; these entries hold 0.0000 of |F|^2

**verdict: MIXED**

F's p1 energy by order bin:

| k range | share |
|---|---|
| 0-31 | 0.0006 |
| 32-63 | 0.2358 |
| 64-95 | 0.1664 |
| 96-127 | 0.1366 |
| 128-159 | 0.1180 |
| 160-191 | 0.0975 |
| 192-223 | 0.0779 |
| 224-255 | 0.0722 |
| 256-287 | 0.0531 |
| 288-319 | 0.0421 |

Addendum (not part of the rule): all of F, every block and field, rfft energy by fifth of the rfft index (low to high): 0.0268, 0.0279, 0.0912, 0.2476, 0.6065

F's squared norm by block (block 0 centre, block 21 horizon): largest block 21 0.882, block 7 0.026, block 6 0.024, block 18 0.010, block 17 0.010
