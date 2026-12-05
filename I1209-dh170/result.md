# #1209 result (16:59 UTC 5 Dec 2026)

Status: numerical evidence. Pass rules, plants and two amendments: `criteria.md` (each written before the run it governs). Reader: `scripts/lib1209.py`, `plant1209.py`, `real1209.py`. The real read is `real1209.out` (= `scripts/real1209_run2.out`) and `scripts/real1209.json`. This file is written by `scripts/make_result1209.py` from that JSON.

## Verdict

Class by the rule written before the run: **CHARTS**. min c0 does not head to 0 near D 3.030. It is 9.9276e-03 at the lowest converged state, D 3.031, and all 21 fit variants extrapolate it to between 9.7700e-03 and 9.8476e-03 at D 3.030. min c0 stays at or above ~0.0098 down to D 3.030 (the wall is the chart's, not a sonic band reaching the centre).

| quantity | value |
|---|---|
| min c0 at D 3.031 (M 320), at tau 0.03088 | 9.927605e-03 |
| min c0 at D 3.05 (M 320), at tau 0.00613 | 1.234987e-02 |
| extrapolant at D 3.030, primary (12 variants), fit-choice spread | [9.775717e-03, 9.827405e-03] |
| extrapolant at D 3.030, secondary (9 variants), fit-choice spread | [9.770004e-03, 9.847642e-03] |
| zero of the extrapolant, primary, fit-choice spread | D0 in [2.95308, 2.99630]; none in the window [3.020, 3.031) |
| zero of the extrapolant, secondary, fit-choice spread | D0 in [2.95192, 2.99645]; none in the window |

Primary series (M 320, D 3.031 to 3.05, 8 states):

| family | variants | zero D0 (fit-choice spread) | extrapolant at D 3.030 (fit-choice spread) |
|--------|----------|-----------------------------|--------------------------------------------|
| lin    | 4        | [2.95308, 2.95678]          | [9.798890e-03, 9.827405e-03]               |
| sqrt   | 4        | [2.99581, 2.99630]          | [9.775717e-03, 9.784757e-03]               |
| quad   | 4        | [2.97276, 2.97605]          | [9.787216e-03, 9.791114e-03]               |
| all    | 12       | [2.95308, 2.99630]          | [9.775717e-03, 9.827405e-03]               |

Secondary series (M 384, D 3.033 to 3.05, 6 states):

| family | variants | zero D0 (fit-choice spread) | extrapolant at D 3.030 (fit-choice spread) |
|--------|----------|-----------------------------|--------------------------------------------|
| lin    | 3        | [2.95192, 2.95441]          | [9.822128e-03, 9.847642e-03]               |
| sqrt   | 3        | [2.99605, 2.99645]          | [9.770004e-03, 9.779666e-03]               |
| quad   | 3        | [2.97203, 2.97428]          | [9.790140e-03, 9.795681e-03]               |
| all    | 9        | [2.95192, 2.99645]          | [9.770004e-03, 9.847642e-03]               |

A spread over fit choices (3 families x windows of the lowest 4, 5, 6, 8 points) is not an error bar: all families can be wrong together. The slope dm/dD between neighbors falls from 0.1388 (D 3.031 to 3.0325) to 0.1202 (D 3.045 to 3.05), so m is concave and falls as D falls. Its zero, if the trend continued, lies 0.035 to 0.079 below the lowest state. I make no claim there.

Resolution (a pair at the same D, M 320 and M 384; the cap is 1e-3):

| D       | |m(M 320) - m(M 384)| / m |
|---------|---------------------------|
| 3.0425  | 3.129e-10                 |
| 3.043   | 6.837e-09                 |
| 3.04315 | 8.396e-09                 |
| 3.045   | 5.928e-09                 |
| 3.05    | 5.304e-09                 |

**No M pair exists below D 3.0425**, so resolution at D 3.031 to 3.040 is untested. The M 384 series (D 3.033 to 3.05) has its own extrapolant and spread (above), which overlap the M 320 one.

## Primary series, M 320

| D       | min c0       | tau_min | R (p, m) (window range) | R_C (window range)  | R / m  |
|---------|--------------|---------|-------------------------|---------------------|--------|
| 3.031   | 9.927605e-03 | 0.03088 | 1.578e-04 (1.3e-04)     | 5.554e-04 (6.6e-04) | 0.0159 |
| 3.0325  | 1.013586e-02 | 0.02868 | 1.645e-04 (2.7e-04)     | 6.179e-04 (6.8e-04) | 0.0162 |
| 3.035   | 1.047466e-02 | 0.02511 | 2.056e-04 (8.4e-04)     | 9.055e-04 (5.3e-04) | 0.0196 |
| 3.03875 | 1.096607e-02 | 0.02001 | 3.902e-04 (8.9e-04)     | 9.705e-04 (2.1e-05) | 0.0356 |
| 3.04    | 1.112596e-02 | 0.01836 | 4.934e-04 (9.8e-04)     | 9.904e-04 (2.6e-05) | 0.0443 |
| 3.0425  | 1.144059e-02 | 0.01515 | 4.839e-04 (1.0e-03)     | 1.031e-03 (2.2e-05) | 0.0423 |
| 3.045   | 1.174901e-02 | 0.01205 | 1.246e-03 (4.5e-04)     | 1.075e-03 (2.7e-05) | 0.1060 |
| 3.05    | 1.234987e-02 | 0.00613 | 1.326e-03 (4.2e-04)     | 1.171e-03 (2.7e-05) | 0.1074 |

## Secondary series, M 384

| D      | min c0       | tau_min | R (p, m) (window range) | R_C (window range)  | R / m  |
|--------|--------------|---------|-------------------------|---------------------|--------|
| 3.033  | 1.020442e-02 | 0.02795 | 1.568e-04 (6.9e-04)     | 8.032e-04 (7.8e-04) | 0.0154 |
| 3.036  | 1.060755e-02 | 0.02373 | 3.318e-04 (7.6e-04)     | 9.353e-04 (6.4e-04) | 0.0313 |
| 3.038  | 1.086924e-02 | 0.02101 | 6.234e-04 (7.9e-04)     | 9.856e-04 (6.7e-04) | 0.0574 |
| 3.0425 | 1.144059e-02 | 0.01515 | 9.109e-04 (9.1e-04)     | 1.133e-03 (2.0e-04) | 0.0796 |
| 3.045  | 1.174901e-02 | 0.01205 | 1.130e-03 (2.3e-04)     | 1.141e-03 (6.7e-05) | 0.0961 |
| 3.05   | 1.234987e-02 | 0.00613 | 1.206e-03 (1.9e-04)     | 1.166e-03 (2.1e-05) | 0.0976 |

R (p, m) and R_C are radii of the centre series in x (n_k = max(sup|p_k|, sup|m_k|), and n_k = sup|C_k|). The window range is the spread of the two-step ratio over the choice of k, not an error bar. R / m over the primary series runs from 0.0159 to 0.1074, max / min = 6.75.

## Centre radius trend

The rule of Amendment 2 gives **"not determined by this estimator"**. It needs all four ratios below 1/1.5 = 0.667 (or all above 1.5).

| estimator | primary R(3.031) / R(3.0425) | secondary R(3.033) / R(3.0425) |
|-----------|------------------------------|--------------------------------|
| p, m      | 0.326                        | 0.172                          |
| C         | 0.539                        | 0.709                          |

All four ratios are below 1, so R falls as D falls on each estimator, but the C estimator on the secondary series is above 0.667. The estimators are not reliable here:

- At D 3.031 R (p, m) is 1.578e-04 with window range 1.3e-04, close to the first node's x0 = 1.570e-04 (D 3.033, M 384: R 1.568e-04, x0 1.570e-04). I have no mechanism.
- R_C is 3.52 times R (p, m) at D 3.031.
- R and R_C between the M 320 and M 384 states at the same D:

| D      | R (M 320) | R (M 384) | ratio | R_C (M 320) | R_C (M 384) | ratio |
|--------|-----------|-----------|-------|-------------|-------------|-------|
| 3.0425 | 4.839e-04 | 9.109e-04 | 0.531 | 1.0311e-03  | 1.1327e-03  | 0.910 |
| 3.045  | 1.246e-03 | 1.130e-03 | 1.103 | 1.0751e-03  | 1.1411e-03  | 0.942 |
| 3.05   | 1.326e-03 | 1.206e-03 | 1.100 | 1.1705e-03  | 1.1659e-03  | 1.004 |

R (p, m) differs by a factor of 1.88 at D 3.0425. R_C differs by 9%, 6% and 0.4%.

The prediction "R / m stays within a factor 3 over the series" **missed**: max / min = 6.75. The predictions "the layout check holds on every converged state" (largest difference 2.27e-14 on 35 states, bound 1e-12) and "m falls as D falls over the lowest 6 primary points" held.

## Non-converged D 3.0300 states (14 files; consistency read, not fitted, not in the verdict)

| min c0        | files                                                                                 | layout check                                |
|---------------|---------------------------------------------------------------------------------------|---------------------------------------------|
| 9.7864790e-03 | p5x_D3.0300_M320_ckpt, p5x_D3.0300_M320_fail, p5xp_D3.0300_M320_fail                  | ok, ok, ok                                  |
| 9.7874930e-03 | cut1_p5x_D3.0300_M320_ckpt, cut1_p5x_D3.0300_M320_fail                                | fails 3.9e-08, fails 3.9e-08                |
| 9.7878010e-03 | probe030a_D3.0300_M320_fail, probe030b_D3.0300_M320_fail, probe030c_D3.0300_M320_fail | fails 4.6e-08, fails 4.6e-08, fails 4.6e-08 |
| 9.7881900e-03 | nonfinite_r2_q384_D3.0300_M384_fail, probeq384R_D3.0300_M384_fail                     | fails 5.9e-08, fails 5.9e-08                |
| 1.1425871e-02 | p5r_D3.0300_M320_ckpt, p5r_D3.0300_M320_fail                                          | fails 4.1e-06, fails 4.1e-06                |
| 1.1440592e-02 | probeR_D3.0300_M320_fail, probe_D3.0300_M320_fail                                     | fails 4.4e-06, fails 4.4e-06                |

The files with min c0 between 9.78648e-03 and 9.78819e-03 lie inside both extrapolants' fit-choice spreads (primary [9.77572e-03, 9.82741e-03], secondary [9.77000e-03, 9.84764e-03]). Files probeR_D3.0300_M320_fail.npz, probe_D3.0300_M320_fail.npz give min c0 equal to the D 3.0425 state's (1.144059e-02) to 6 digits; I infer they hold a state carried from higher D (the files' meta was not read for this) and they say nothing. The layout check holds on 3 of 14 of these files and fails by 3.9e-08 to 4.4e-06 on the others, as expected for an iterate that is not a solution; it sets no verdict.
dh610's smallest singular value, 1.39e-9, exists only at the D 3.0300 fail state (`I1153-dh610/pilot/README.md`, `i1153diag030.out`; not converged, not in any series). No value exists at a converged state, so none is used.

## What did not go as written

- **The layout bound in the first criteria was wrong.** The first real run (`scripts/real1209_run1.out`, kept) stopped because |c_node0 - c0| <= 10 x0^2 max|c0| failed on every state: the x^2 coefficient of the series is about 1e4 max|c0|, not 10. Amendment 2 replaced the bound by a comparison of node 0's c with the series sum (tolerance 1e-12 absolute), planted before the second run (plant items 4a, 4b, 4c). The first run had printed every state's min c0 before it stopped, so I had seen the m column when I wrote Amendment 2. The verdict rule was not touched.
- **The prediction R / m within a factor 3 missed** (6.75).
- **The plan-variant files add nothing on plan dependence.** The seven files (`scripts/plan_bits1209.out`, exit 0) have p1, c0 and Delta bit-equal to their chain files', so their min c0 equals the chain's and the plan-difference column is 0.
- **Power of the rule** (`criteria.md`, Plant result): a sqrt-type zero in the window gives PHYSICAL (P2), a flat curve CHART'S (P4), and a linear zero in the window only UNDECIDED (P1), because the sqrt family finds no zero below the data. P3 (positive, 0.06 at D 3.031) and P1b (zero at 3.015) give UNDECIDED. The real curve is near linear with its zeros at D 2.95 to 3.00, outside the window, which the rule calls CHART'S. No plant of that exact shape (a linear curve of slope 0.13 from 0.0099 at D 3.031) was run. So the CHART'S call says min c0 is not near 0 at D 3.030, not that it never reaches 0.
- Reader precision on plants: worst |m - m_true| 2.8e-15 (kappa 200, M 320), worst |theta_min - theta0| 2.4e-10 rad (`plant1209.out`). The five mutation controls (`scripts/plant1209_mut_*.out`) each fail the items they target. There is no second implementation of the minimum. The reader shares its loader with the layout check, which ties c0 to node 0's c to 2.3e-14 through the series.

## Files

`criteria.md`; `plant1209.out`, `plant1209.json` and the mutation controls `scripts/plant1209_mut_*.out`; `real1209.out`; `scripts/real1209.json`; `scripts/plan_bits1209.out`; `scripts/layout_cause1209*.py` and `.out`; `states.txt` and `states.json` (49 states); `scripts/step1_series.out` (the c0 factor of hp's centre series).
