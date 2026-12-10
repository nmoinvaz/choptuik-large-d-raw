# desk/result_tail_m320: theta-spectrum tails of the stored M 320 states against the seed jump (#1153; 2026-12-10 07:18 UTC)

Prediction and rules: desk/predict_tail_m320.md (pushed before the computation). Script desk/tail_m320.py, outputs desk/tail_m320.out, desk/tail_vs_jump.out, desk/jump_over_tail.out. Seeds: seedjumps/ (build_seed_rn_minrange.py = build_seed_rn.py with only the round-trip helper's loop range limited to min(m, mn), identical output when upsampling, bit-checked at 3.016 M 384). States: 3.028, 3.024, 3.022 mq; 3.020 mqf (converged on the floor rule); 3.019 m319; 3.018 m318b; 3.017, 3.016, 3.0155 m317 (raw I1153-dh610). Residual only, no solve.

Table (tails of the M 320 state's theta spectrum, k > 0.9 M = 288, Gaussian window sigma 5 grid points for the local ones):
| D | seed centre block (M 384) | seed total | node 0 a: global tail, absolute | a local idx 18 | a local idx 21 | centre p1 tail, relative | p1 local idx 18 | c0 tail |
|---|---|---|---|---|---|---|---|---|
| 3.028  |  1.22e-05  |  1.25e-04  |  1.780e-06  |  1.194e-09  |  1.227e-09  |  1.271e-04  |  4.678e-06  |  2.052e-07 |
| 3.024  |  2.88e-05  |  2.49e-04  |  3.097e-06  |  2.626e-09  |  2.685e-09  |  2.132e-04  |  9.591e-06  |  2.972e-07 |
| 3.022  |  4.49e-05  |  3.58e-04  |  4.144e-06  |  3.885e-09  |  3.961e-09  |  2.784e-04  |  1.433e-05  |  3.598e-07 |
| 3.02  |  7.09e-05  |  5.41e-04  |  5.625e-06  |  5.444e-09  |  5.543e-09  |  3.725e-04  |  1.888e-05  |  4.382e-07 |
| 3.019  |  8.90e-05  |  6.50e-04  |  6.596e-06  |  6.393e-09  |  6.507e-09  |  4.357e-04  |  2.073e-05  |  4.846e-07 |
| 3.018  |  1.10e-03  |  1.10e-03  |  7.772e-06  |  7.566e-09  |  7.699e-09  |  5.119e-04  |  2.222e-05  |  5.371e-07 |
| 3.017  |  2.55e-02  |  2.55e-02  |  9.210e-06  |  9.047e-09  |  9.203e-09  |  6.037e-04  |  2.286e-05  |  5.976e-07 |
| 3.016  |  2.58e+00  |  2.58e+00  |  1.098e-05  |  1.186e-08  |  1.199e-08  |  7.092e-04  |  2.894e-05  |  6.681e-07 |
| 3.0155  |  2.07e+02  |  2.07e+02  |  1.202e-05  |  1.339e-08  |  1.347e-08  |  7.529e-04  |  4.703e-05  |  7.074e-07 |
Note: "global tail" of a is absolute (max |c_k| at k > 288; a is about 1.0 + small, so relative to its max is the same number); a's variation part has tail about 1e-3 of itself. The seed's worst block is 5 for D 3.028 to 3.019 and the centre block (0) from 3.018.
Seed centre jump divided by a's global tail: 6.9 (3.028), 9.3, 10.8, 12.6, 13.5 (3.019), then 142 (3.018), 2.8e3, 2.35e5, 1.7e7 (3.0155).

Findings, scored against the rules written before.
1. H is not rejected: the tails are at or far above 1e-9 at every D and no state's spectrum reaches 1e-14 below k 319 (k14 = 319, k10 = 319 everywhere). The M 320 states are truncated in theta at every D, including 3.028.
2. The tails grow slowly: 3.016/3.028 is 6.2 (a, global), 9.9 (a, idx 18), 9.8 (idx 21), 5.6 (p1), 3.3 (c0); the seed centre jump grows 2.1e5 over the same range (1.7e7 to 3.0155). By my rule (flat within a factor 10 while the jump grows by 1e5) H is weakened as the cause of the D dependence. The support rule (tail ratio at least 100) is not met.
3. The rank order matches (Spearman 1.00 for every column over 9 D) but that carries no information: both series are monotone in D.
4. Two regimes in the jump: for D from 3.028 to 3.019 the centre jump is 7 to 14 times the a tail (1.2e-5, 2.9e-5, 4.5e-5, 7.1e-5, 8.9e-5), a smooth trend that H fits to within an order; from 3.018 down it leaves the tail: 1.1e-3, 2.5e-2, 2.6, 207 (factors 12, 23, 100, 80 per 0.001 and per 0.0005 at the last step), the worst block switches from node 4 to 5 to the centre at 3.018, and log10 of the jump rises at an accelerating rate (1.0, 1.4, 2.0 per 0.001, then 1.9 in 0.0005). The M 320 tails do not show a feature at 3.018 to 3.017. So under-resolution at M 320 can account for the seed's smooth part at D at or above 3.019, not for the blow-up below.
5. Control that fired: the check that the wrong parity class's tail is at least 10 times the right class's. It holds for every field and D except the centre p1 at 3.018 (ratio 9.3), 3.017 (8.0), 3.016 (6.9), 3.0155 (6.5) and node 0 p at 3.0155 (9.9); at 3.028 the p1 ratio is 36. I did not loosen it. The wrong class's tail is flat (4.6e-3 to 4.9e-3); the right class's p1 tail rises from 1.3e-4 to 7.5e-4, so the ratio falls because p1's own truncation grows, not because the class identification is unclear (p1 odd, c0 even are near_null's conventions; the node fields were identified at 3.028, where all ratios are above 30).
6. 3.018 diag (--w 4, seed centre residual 1.10e-3 = its total |F|): f64 step 3888 s, pivots 3.06e-11 .. 12.5; sigma 0-3 = 3.96e-18, 6.35e-18, 1.01e-15, 1.25e-15, all p1 (0.9999); p1 weight k10/mean/k90 113/163/277, 101/228/309, 103/199/317, 107/164/269; share above k 251 0.212, 0.598, 0.392, 0.157; above k 329 0.011, 0.026, 0.051, 0.016 (desk/weak_shares_3018.out). Pivots of the M 384 seeds by D: 3.028 4e-5, 3.024 4e-5, 3.020 1.7e-8, 3.018 3.1e-11, 3.016 4.2e-13; the centre residual rises with them in the opposite sense.
Scoring of predict_diag3016_3018: sigma_min at 3.018 between those of 3.016 and 3.020 and below 1e-10: hit (3.96e-18; 3.016 4.9e-19, 3.020 1.6e-15). Wall: 3888 s against my corrected 3250 s (1772 steps) and the first 4640 s: both miss.
Reading for t5's rule: sigma_min at seeds that are far from their solution (3.018 centre 1.1e-3, 3.016 2.6) falls to 1e-18; they are not M 384's own Jacobian. H2 (the centre equation depending on M at fixed content) is not tested here.
