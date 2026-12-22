# Forecast (#89 border), written 2026-12-22 before any bordered number

Baseline (13.8.4, to be reproduced first): largest column of G at weight 0.51 = 3.0e13 (X, sample 0, order 19); at 0.54 = 2.1e14;
through Y the 10 join unknowns move by 1.3e15. Impulse at order 28: 1.0e8 (0.51), at 24: 2.6e12, at 12: 6.2e11, at 4: 1.7e5.

By hand. (a) Causality: an impulse at order j >= 28 never reaches L_27 (nor any border order <= 27). Its column is the same
bordered or not: 1.0e8 at order 28 and 1.4e5 at 32 at weight 0.51. So no border at orders <= 27 can bring the column maximum below the
largest of those, and an impulse at the orders 20 to 27 passes at most the borders after it. (b) At each border order k the division by
sigma_min(L_k) (1.37, 0.865, 0.379, 0.0595, 0.482, 0.933, 1.42 for k = 24..30) is replaced by a division by the next singular value
(order 1 for these L_k), so one order gives at most 1/sigma_min = 17 at k = 27 and the product over 24..30 at most 59.
(c) The columns at orders 4 to 12 (1.7e5 to 6e11) pass the window too, so they fall by at most the same factor.

Forecast, columns of G_b (numbers):
| quantity | forecast |
|---|---|
| border {27}: largest column at weight 0.51 | 3e12 (range 1.8e12 to 2.9e13) |
| border {27}: largest column at 0.54 | 2e13 (range 1.2e13 to 2.1e14) |
| border {24..30}: largest column at 0.51 | 1e12 (range 5e11 to 2.9e13) |
| border {24..30}: largest column at 0.54 | 8e12 (range 3e12 to 2.1e14) |
| bordered join inverse ||Y_b|| (scaled rows/unknowns of 13.4 and s rho^k) | 1e6 for {27} (1.1e5 now; range 1e5 to 1e8), 1e7 for {24..30} |
| move of the join unknowns (z and s) by the worst column at 0.54, {27} | 1e14 (range 1e13 to 1.3e15) |
| move, {24..30} | 5e13 (range 1e12 to 1.3e15) |
| orders >= 28 columns (j = 28) | unchanged: 1.0e8 at 0.51 |
Verdict forecast: ||A|| stays above 1e12 (the idea fails the bar) with 95% confidence; below 1e9 impossible by (a):
1e8 at order 28 alone gives about 3e8 at 0.54 and about 2e9 through Y.
Newton at D*: bordered converges at 50.2759 (F_b to 1e-200 within 8 steps, from the solution predicted by the D line); the unbordered
does not (3.6e-4). This I forecast with 80% confidence: the pole is removed from det J_b; Y_b stays finite (~1e7).

Where the growth comes from (hypotheses of step 5, with what each predicts):
 H1 product of inverses along the recurrence: the columns grow by a factor of ~4 per order from order 0 (17) to 19 (3e13) because
    each order multiplies by ~n/(N - k) (n = 48, N = 24; 47^19/19! ~ 4e14). Prediction: the growth of the column in the impulse order
    k0 (1.7e5, 1.9e9, 6.2e11, 1.5e13, 3e13 for k0 = 4, 8, 12, 16, 19) is matched by the product of ||L_k^-1||
    and the stated couplings to within a factor of 1e3, and not by the sigma_min of any single order.
 H2 non-normal L_k: kappa(L_k) = 1 to 3 (Do antisymmetric, the diagonal real): not the cause. Prediction: the best
    diagonal scaling of one L_k changes its norm by < 2x.
 H3 the weight: the response is read at weight 0.51 divided by 0.51^k0. Prediction: at weight 0.1 the largest column is below 1e6 and
    it grows by about 10 per 0.1 in weight, i.e. the weight is a main cause (7 times from 0.51 to 0.54 already).
 Best diagonal scaling per (order, field): the finite G is unit lower triangular in order, all its eigenvalues are 1, so the best
    diagonal scaling brings its norm to about 1; that is a statement about G, not about a norm usable for the radii polynomial
    (the weights must be geometric to keep ||ab|| <= ||a|| ||b||). Prediction: after scaling by d_k = e^(-c k), the norm falls by 1e10 or more.

## Score (2026-12-22 21:58 UTC, from measure.csv; D 50, ks 320, 1700 bits, X/Q/P/c comp 0, orders 12 16 19 20 24 27)

| quantity | forecast | measured |
|---|---|---|
| border {27}: largest column at 0.51 | 3e12 (1.8e12 to 2.9e13) | 1.48e11 (order 19, X). WRONG, 20x below the range |
| border {27}: at 0.54 | 2e13 (1.2e13 to 2.1e14) | 1.02e12. WRONG, 12x below |
| border {24..30}: at 0.51 | 1e12 (5e11 to 2.9e13) | 1.27e9 (order 20). WRONG, 400x below |
| border {24..30}: at 0.54 | 8e12 | 8.96e9. WRONG |
| ||Y_b|| for {27} | 1e6 (1e5 to 1e8) | 4.7e9. WRONG, 50x above |
| ||Y_b|| for {24..30} | 1e7 | 3.4e12. WRONG |
| move of the join unknowns, {27} and {24..30} | 1e14 and 5e13 (1e12 to 1.3e15) | 1.30e15 for both and for no border: identical to 4 digits. WRONG for the borders, right on the ceiling |
| orders >= 28 columns unchanged | 1.0e8 | not measured (orders listed stop at 27) |
| ||A|| above 1e12 | 95% | yes: 1.3e15. RIGHT |
| bordered Newton converges at D* | 80% | see newton.csv |
The error in (b): a division by the small number is a division once per pass, but the response passes order 27 many times (the impulse's
effect on order 27 feeds every later order), so bordering one order removed a factor 200, not 17. The error in the join move: bordering
changes the unknowns, not the solution, so the zero's response to a perturbation is the same (this was the missing argument).
