# ks probe at nh310875_it2_D3.010875_M384.npz (M 384, horizon block 21, plan of the state)

14:21:40 ks_probe nh310875_it2_D3.010875_M384.npz: M 384, ks 250, kc 100, kt 36, threads 4
14:22:44 ks: ks 250, kc 100, |F|max 1.159549e-02, |F|_2 3.089257e-02, horizon block max 1.1595e-02, centre block max 4.3296e-04, steps 2541
14:23:51 ks_1.5x: ks 375, kc 100, |F|max 1.171947e-02, |F|_2 2.994014e-02, horizon block max 1.1719e-02, centre block max 4.3296e-04, steps 2541
14:24:43 ks_0.5x: ks 125, kc 100, |F|max 3.451437e-01, |F|_2 4.304602e-01, horizon block max 3.4514e-01, centre block max 4.3296e-04, steps 2541
14:26:09 ks_again: ks 250, kc 100, |F|max 1.159549e-02, |F|_2 3.089257e-02, horizon block max 1.1595e-02, centre block max 4.3296e-04, steps 2541
14:27:26 kc_1.5x: ks 250, kc 150, |F|max 1.159549e-02, |F|_2 3.089257e-02, horizon block max 1.1595e-02, centre block max 4.3296e-04, steps 2541

| setting | |F|max | |F|_2 | horizon max | horizon |F|_2 | share of |F|^2 | others max change vs ks | others |F|_2 change vs ks |
|---|---|---|---|---|---|---|---|
| ks | 1.1595e-02 | 3.0893e-02 | 1.1595e-02 | 2.0477e-02 | 0.4394 | 0.000e+00 | 0.000e+00 |
| ks_1.5x | 1.1719e-02 | 2.9940e-02 | 1.1719e-02 | 1.9010e-02 | 0.4031 | 0.000e+00 | 0.000e+00 |
| ks_0.5x | 3.4514e-01 | 4.3046e-01 | 3.4514e-01 | 4.2984e-01 | 0.9971 | 0.000e+00 | 0.000e+00 |
| ks_again | 1.1595e-02 | 3.0893e-02 | 1.1595e-02 | 2.0477e-02 | 0.4394 | 0.000e+00 | 0.000e+00 |
| kc_1.5x | 1.1595e-02 | 3.0893e-02 | 1.1595e-02 | 2.0477e-02 | 0.4394 | 0.000e+00 | 0.000e+00 |

r = horizon max(1.5 ks)/max(ks) = 1.01069; in |F|_2 0.92835; others' largest relative change 0.000e+00; ks 0.5x / ks: 29.76535 (max), 20.99088 (|F|_2)
kc 1.5x: block 0 max 1.00000 of ks's, largest change among blocks other than 0: 0.000e+00
checks: ks 0.5x changes the horizon block (wired): True; ks twice bit-equal: True; bit-equal to jac_diag's F: None

**verdict: NO**
