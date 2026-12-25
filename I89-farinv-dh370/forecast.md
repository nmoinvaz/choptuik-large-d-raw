# Forecasts (written before the numbers they name; scored below each)

## F1, 2026-12-25 02:23 UTC: step 1, before any number of this task

Setting: the far operator K = d Phi on powers q >= J+2 (J 90), odd harmonics, weighted l1 (the arrays of low_symbol.py hold
coefficient x r^p, so the norm is the plain l1 norm of the array). The u-direction is a one-sided Toeplitz operator with symbol
s = e c^2 / u (e = 1/(D-2)), 1 - s = (1 - u_h/u) k(u), so (I - K)^-1 is T(k^-1) T((1 - u_h/u)^-1) up to the (q, mu) dependence.
Norm estimate: ||(1 - u_h/u)^-1|| = 1/(1 - |u_h|/r) with |u_h| about e sup|c|^2 (the cone ratio of F1's table); ||k^-1|| 1.5 to 2.

| D | r | cone ratio e sup|c|^2 / r (measured, e1.py) | ||(I-K)^-1||_l1 forecast (N 60, L 14) |
|---|---|---|---|
| 60 | 0.055 | 0.50 | 5 (3 to 10) |
| 50 | 0.055 | 0.61 | 8 (4 to 15) |
| 40 | 0.055 | 0.77 | 15 (6 to 40) |

Bounded as N grows: yes at D 60 and 50 (the finite section of a Wiener-Hopf operator with winding 0 is stable); at D 40,
r 0.04 (cone ratio 0.96) the norm is large and may not settle at N 60 (70% sure it does at r 0.055).

Defect max column of I - A_far (I - K), J 90, r 0.055, D 60:
- A_far = I: 1.2 (section 2 of A_FINITE_D_LOW.md: exact l1 column 1.22).
- kappa = e at every harmonic: 0.3 (0.1 to 0.8); the phase exp(-i phi) with tan phi = mu w/(2q) is up to 0.27 rad at mu 13,
  so the frozen symbol is wrong by 27% in direction at the top harmonic, and it enters through ||(I-K)^-1|| (about 5).
- kappa(q, mu): 0.08 (0.03 to 0.2), the commutator of 1/J: ||r c'|| (about 1 to 3) / (2 J) times e/r times ||k^-1|| ...
- u_h moved by 10%: defect grows to above 0.3 (the control must show it).
Expected verdict: the defect with kappa(q, mu) is below 0.5 at D 60 and D 50, and the idea works down to D 50; at D 40 the
inverse norm (15) makes the defect 0.3 to 1 and it does not close at J 90.

## F1 score (2026-12-25 02:50 UTC)
Measured at r 0.055, J 90, N 60, L 14 (k/rep_D*_r055_N60.log): |(I-K)^-1| D60 3.37 (fc 5, 3-10: in range, low), D50 4.59 (fc 8, 4-15: in range), D40 10.52 (fc 15, 6-40: in range).
Defect D60: A=I 1.21 (fc 1.2 ok); V1 kappa=e 0.640 (fc 0.3, 0.1-0.8: in range, high); V2c kappa(q,mu) 0.090 (fc 0.08 ok); V3 frozen inverse 0.015.
kappa x1.1 control at D40: V1 1.94, V2c 5.6, V3 1.94 (grew from 0.087): fires. Verdict forecast "works to about D 50, D 40 not at J 90": D40 V3 defect 0.087 so far says even D 40 closes for the far space alone.

## F2 (2026-12-25 02:52 UTC): convergence scans with K0 (K - K0 ~ 1e-2), D 60, three jobs
a) N 90 L 14, b) N 60 L 22, c) r 0.04 N 60 L 14. Each about 15-25 min (dense K0 builds were ~20 min at N 60 for K).
Expect: |(I-K)^-1| moves by under 5%, V3 defect stays under 0.03; r 0.04 gives a smaller K (1.1) and a similar V3 defect.

## F2 score (02:54 UTC)
K0 scans took ~1 min, not 20 (K0 is the pure multiplier model; the 1313 s was Far.K's iteration). N 90: |(I-K)^-1| 3.363 vs 3.374 (N 60), V2c 0.0858 vs 0.0898: converged. L 22: 3.3705, V2c 0.0882. r 0.04: inv 5.35, V2c 0.134, V3 0.0335. As forecast except r 0.04 is worse (inv 5.3 vs 3.4), not similar.

## F3 (02:55 UTC): defect vs J, K0, N 30, nc 10, J = 60, 90, 150, 250, 400, D 60 and D 40, r 0.055, one background loop, ~10-30 min
Expect: V1 defect falls like 1/J (0.64 at J 90 -> ~0.15 at J 400); V2c and V3 stay under 0.1 at all J; |A| falls toward 1/(1 - e*55) = 18 at D 60 as J grows? (no: |A| rises with J because the symbol's e*55 = 0.945 is nearer 1 than e*55 + 0.3 ... check).

## F2 final (02:53 UTC)
V3: N 90 0.0133, L 22 0.0167 (N 60, L 14: 0.0154): converged to 20%. 

## F4 (02:54 UTC): centre at D 60 with more harmonics, chain M 21, 33, 45 at J 90 rho 0.05 from u_13_90_60.npz
At D 100 M 21 took 145 s and M 33 251 s. Forecast: M 21 3 min, M 33 6 min, M 45 15 min (+-50%); each converges to |R| < 1e-12 with the same Delta as the M 13 state to 1e-9.
Step 4 will need M of about 45 to 61 at D 60 (the err of the D 100 M 33 centre was 1.9e-2, too large; D 60 has a larger e, so I expect to need M 45 or more).

## F4 score (02:57 UTC)
M 21 77 s (fc 3 min), M 33 186 s (fc 6 min): faster than forecast. Delta(D 60) 1.8098894599750 (M 21 and M 33 agree to 2e-13). M 45 pending.

## F5 (02:58 UTC): baseline whole bound of the present form at D 60, M 33 centre, J 84, M2 61, same arguments as fc100 (nk_forecast.py)
Time 27 +- 5 min, 1.3 GB. Forecast: high ~ 1.2-1.3 (fails, > 0.9), next column > 1, wide(M2 61) > 1e3; err of the centre about 1e-2 as at D 100. This is the baseline for the A_far version.

## F6 (03:05 UTC): far_inverse_table.sh, 18 scans of K0 (D 60/50/40 x J 60..400 at N 30, plus N 90, L 22, r 0.04 at D 60)
Time 12 +- 6 min on one process (the earlier 10-scan loop took ~6 min). Expect the numbers of jscan.csv again: V3 defect at D 60 0.033, 0.013, 0.0045, 0.0017, 0.0007 for J 60..400; at D 50 between D 60 and D 40 (0.02-0.1 at J 90 for V3).

## F7 (03:10 UTC): Lscan, V2c and V3 at D 60, r 0.04, J 90, N 30, nc 10, K0, L 30 / 60 / 100 (csv Lscan.csv)
Question: do the defects hold when the far space has the harmonics up to about 1.5 x 2q/w (about 80)? Forecast: V2c 0.13 +- 0.05 and V3 0.04 +- 0.02 at every L (L 14 gave 0.134 / 0.0335 at N 60); the first sign of trouble would be a defect that grows with L past 60. Time 15 +- 10 min for the three (V3 dense inverse of n = 3000 at L 100).

## F5 scored (03:23 UTC): baseline D 60, M 33, J 84, M2 61, rho 41/1024 took 1513 s (25 min; fc 27 +- 5), result far worse than forecast
|X'| 1.73e10 (D 100: 1.55e8), block 13825.7, next 9.2e5 (cuts 9.2e5), high 8.28 (fc 1.2-1.3), wide(M2 61) 1.06e8, M2 141 662, err 7.30 (fc 1e-2), w column 23.3. The inverse of the block is 100 times worse than at D 100, and X'A 5.3e8 turns the 2e-9 rounding of the matrices into err and high. So the M 33 centre does not serve at D 60 whatever the far operator does.

## F8 (03:25 UTC): the same at M 45 (states/m60_45_90_60.npz, Mc 45)
Question: does |X'| fall with M? Forecast: |X'| 1e8 to 1e10, block 0.3 to 30, high 1.3 to 8 (the identity far operator at D 60 is above 1 whatever the centre), next above 1e3 (cut term), wide(M2 141) above 1. Time 40 +- 10 min, 2 GB.

## F8 replaced (03:30 UTC): F5's err 7.3 is rounding times |X'A| (err = errf + errV, errV = gV*XA*Op), not the centre
nk_forecast.py has --exact_rounding=1 (U = 2^-110) for exactly this read. F8 = the M 33 run with it, saving V (far_whole.py save, unit i89wh-fc60x).
Forecast: err below 1e-3; block 0.2 to 1 (D 100: 0.20); high 1.2 to 8, i.e. about D 100's 0.954 raised by the cone ratio, above 1; next below 1e3; wide(M2 141) near 1 to 10.
Time 27 +- 5 min, peak memory 1.5 to 2.5 GB (D 100: 1.27 GB).

## F7 scored (03:26 UTC): L scan, D 60, r 0.04, J 90, N 30, nc 10, K0 (scans/Lscan.csv)
V2c 0.13158 at L 30, 60 and 100; V3 0.034191, 0.034194, 0.034194 (change 3e-6 from L 30 to 100). The harmonic range L 14 already holds the defects of the table; the far space needs no harmonics up to 80 for the defect (V3 inverse is the same 5.3456). Forecast "converged by L 30": right.

## F3, F6 scored (03:30 UTC): table script finished in 16 min (fc 25 +- 10), 90 rows far_inverse.csv, 6 rows far_inverse_factors.csv
Defects as in the J scan; N 90 and L 22 change V3 at D 60 J 90 from 0.0133 (N 30) to 0.0133 (N 90) and 0.0167 (N 60, L 22, nc 30): no more than 25% (nc 30 includes later columns). r 0.04: V3 0.0335, V2c 0.134, inverse 5.35.

## F8 scored (03:46 UTC) and found: the block, not the far operator, fails the whole bound at D 60 (rho 41/1024)
exact_rounding changed nothing (err 6.96 vs 7.30, block 13825.4 vs 13825.7): err is X'A (5.3e8) times the 2e-9 tol of Matrices and block is X' (1.7e10) times the float64 rounding of V. Forecast "err below 1e-3, high 1.2 to 8, wide(141) 1 to 10, block 0.2 to 1": wrong on err and block, right on high (8.28) and wide (661 at M2 141, not near 1). Time 1225 s (fc 27 min: right); the centre took 34 Newton steps (|F| 8e-15).
The true float64 residual X'V of the saved matrices is small: median column sum 3e-10, max 8e-5 outside the (0,1) column. The cause is in X': two singular values of the block Jacobian near 1e-11 (below).
Measured (V_D60_M33.npz, svd of X'): top singular values 2.1e10 and 6.9e9, then 8.1e4. In conv.py's own Jacobian the two smallest singular values are 9.3e-9 and 2.8e-8 at rho 0.05, the same for M 13, 21, 33 and J 30 to 90, so they belong to the radius, not the truncation: rho 0.035/0.04/0.05/0.06 give 7.7e-14/1.5e-11/9.3e-9/2.3e-7 at D 60.
F9 (forecast, before data/far_inverse_svmin.csv): at rho 0.065 the smallest singular value at D 60 is above 1e-7, at D 40 above 1e-9, i.e. the block inverse at D 60 is better than D 200's at rho 0.04 (6e-8 from the same table). And the far defects at r 0.065 stay below 0.2 for V2c at D 60 and 50.

F10 (04:08 UTC): nk_forecast at D 60, M 33, J 84, rho 67/1024 (0.0654), --tol=1e-14 --exact_rounding=1, M2 61. Forecast: |X'| below 1e8 (sv_min 5.8e-7 at 0.065 gives about 2e6 if X' follows sv_min as at 0.04: 1/1.5e-11 = 7e10 against X' 1.7e10), err below 1e-3 (X'A times 1e-14), block below 1, next below 10 (cut term), high above 1 (identity far operator), wide(M2 141) below 1. Time 25 +- 8 min. Unit i89wh-fc60r.

## F9 scored (04:14 UTC): svmin and radius scan took 9 min 51 s
Right on both: sv_min 5.8e-7 (D 60) and 1.3e-8 (D 40) at rho 0.065; V2c 0.177 (D 60) and 0.193 (D 50) at r 0.065, V3 0.029. r 0.075 fails (inverse 7.5, V2c 3.2): the window is rho 0.055 to 0.065 for both the block and the far operator.

## F10 scored (04:36 UTC): failed at once, rho 67/1024 is outside the machinery
State's contraction number of the E equation (q = 1.02 e1 rho (...), needs q < 0.9, nk_point.py State.__init__) is 88.8 at rho 0.0654 (M 33), and for the M 13 centre at D 60: 51/1024 1.06, 56/1024 2.15, 61/1024 5.5, with 46/1024 and 41/1024 passing. So the usable window of the present machinery at D 60 is rho at most about 0.048, below the 0.055 to 0.065 where the far operator and the block both do better. A second wall, separate from the far symbol.
F11 (04:40): the whole bound at D 60, M 33, rho 48/1024 (0.0469), --tol=1e-14 --exact_rounding=1. sv_min at 0.0469 is about 1.6e-9 by interpolation of the table, X' about 6e8 (1.7e10 at 41/1024). Forecast: |X'| 2e8 to 2e9, err 1e-4 to 1, block 0.2 to 50, next 10 to 1e4, high 2 to 8, wide(M2 141) 1 to 100. Time 20 +- 5 min. Unit i89wh-fc60s.

## F11 scored (05:02 UTC): rho 48/1024 whole bound, 1563 s (fc 20 +- 5 min: slow by 2 min, outside the band)
|X'| 2.77e8 (fc 2e8 to 2e9: right), err 0.347 (fc 1e-4 to 1: right), high 1.937 (fc 2 to 8: at the edge), wide(M2 141) 6.8e7 (fc 1 to 100: wrong), block inf, next inf, w inf (fc finite: wrong). Op 983 against 281 at rho 41/1024.
"inf" is Norms.q at or above 1: at rho 0.047 the norms machinery contracts no more (Op_eff grows with rho; A_FINITE_D_LOW.md section 1 puts the best rho at 0.040). So three separate walls in the present machinery fix rho near 0.04: Op_eff (this), State q (0.048), and what the far inverse cannot move. At rho 0.04 the block inverse is 1.7e10 (D 60).
F12 (05:05): far defect of the full K (not K0) at r 0.04, D 60 and D 50, J 90, N 60, L 14, nc 30. Forecast: V2c 0.14 (D 60) and 0.40 (D 50), V3 0.04 and 0.10; K - K0 adds at most 0.02 to each. Time 25 +- 5 min each, in parallel. Units i89wh-k60r04, i89wh-k50r04.

## F12 scored (05:22 UTC): full K at r 0.04
D 60: V2c 0.1351 (fc 0.14), V3 0.0354 (fc 0.04): right. D 50: V2c 0.5746 (fc 0.40), V3 0.1275 (fc 0.10): too optimistic by 40% and 27%. |K - K0| 2.96e-3 and 2.90e-3 (fc at most 0.02): right. Time 2 and 6 min (fc 25 +- 5): wrong, the 1313 s of the r 0.055 runs was contention, not work.
F13: the control of far_whole.py q. --mutate=e (e x 0.1) still failed 61/1024 (q 1.10) and x 2, x 10 crashed Newton with OverflowError (the state is far from the centre at another e). Replaced by --mutate=rho (rho 21 to 31/1024), exit 1 as designed.

## F14 (05:40 UTC, t5's request): D 60, rho 41/1024, M 33, J 84, M2 61, --exact_rounding=1 --tol=1e-14, parts of every bound named
Earlier runs (fc60_x33) had exact_rounding but the default tol 2e-9, so err 6.96 = XA 5.3e8 x (rem <= 2e-9) x back, not rounding of float64. Forecast for the run with tol 1e-14:
err 0.015 to 0.1, largest part the hard-wired 1e-13 in errf (XA x Op x 1e-13 = 0.015) or |big.op - b0.op|; |X'| 1.73e10 and |X'A| 5.3e8 unchanged.
block 1.3e4 to 1.4e4 (errf gone, so a change below 0.1%), its largest part the cut term XA x Op x exp(-g k) (first power of |X'|); |H| (X'V - 1) at most 1e-4. next 9.2e5 likewise. high 8.2 (far operator with A = I, cone ratio; errf is the smaller part). wide(M2 61) 1e8 and wide(M2 141) 650: largest part the far-symbol term g x c^2/rho with the identity far operator, or Af x moved.
So block and next stay above 1 for a reason other than rounding. Time 20 +- 5 min on 6 threads (1225 s on one), peak memory 2 GB.

## F14 scored (06:12 UTC): k/fc60_p.log, 1783 s (fc 20 +- 5 min: slow, the parts and 6 threads gave no gain)
err 0.01517 (fc 0.015 to 0.1: right; largest part 0.01492 = XA*Op*1e-13). block 13818.4 (fc 1.3e4 to 1.4e4: right), next 921475 (fc 9.2e5: right), both the term XA*moved(2Lm+2-m-M), linear in |X'A|, sigma 0.15. high 1.3402 (fc 8.2: wrong: the 8.28 was err 6.96; now far operator with A = I, 0.0231 x 57.4). wide(M2 61) 1.06e8, wide(M2 141) 654 (fc 650: right), largest part land. Rounding is not the cause of block/next/wide.
