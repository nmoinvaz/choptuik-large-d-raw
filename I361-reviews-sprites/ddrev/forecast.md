# Forecast (written 2026-12-25, before any run of the code)

Margin to remember: the block class is 0.395322 and Z 0.634530; the rounding part is 2.5e-6. A constant in the
rounding bound that is wrong by 10x moves nothing. Only an error of order 1e5 in the rounding part, or an error in what
R is the residual OF, can flip the verdict. So I rank by damage, not by likelihood alone.

1. DF is not the derivative the proof needs (most damaging). A is the inverse of whatever DF the code forms, so R is
   small for a DF with a wrong entry. Only `check_dd` (exact_column, same author's reading of the equations, but a
   different route: acb_poly) and the probe (float operators, tolerance ~1e-14 against columns of A up to 7.5e13) see
   it. Candidates: the omega column (Gw, the derivative of A and B in omega), the gauge row (2.0), the c rows' 0.5 and
   0.25, a missed term in the Y rows from c columns (Z direct term), the scaling by rho^j (B and C have 1/rho and rho).
   Effect on the block class: none visible (R stays ~1e-9); the claim would be false and nothing in the block class
   shows it. My step 4 (arb DF from the equations of A_all.md section 2, own code) is the test.
2. The real-form column norm (Coords.norms / bound, mu = 0 columns doubled, omega, weights kappa). Too small by a
   constant factor (e.g. 1/2 on the mu = 0 columns) would scale the whole block class at those columns: the class is
   dominated by `leave` (0.395), not by R, so the verdict would barely move, but the error term and R would be under-
   counted for those columns. Effect: err, colR too small by 2 on mu = 0 columns; invisible at present sizes.
3. Rounding of the product R = I - A DF: the splitting (beta = 18 at n = 16464, 2*18 + 14 = 50 <= 53 bits: exact, so
   three parts of the six are exact) and gam(n + 8); the Al term only counted at i0 == 0; the dropped Al Dl; the
   two-sum chain; and the DF error form (row maxima times column sums, with EPS_OP = 2^-98). I expect these to be
   right to within a small factor. Effect on the block class: the rounding part is 2.5e-6 against a margin of 0.37, so a
   wrong constant by 100x still closes. I would call a smaller-than-mine constant a finding only if it is larger than
   a factor ~2 or breaks a stated assumption (n just above a power of two: n = 16464 > 2^14 gives ceil(log2 n) = 15).
Not forecast as likely: the leave term, the window sums and far classes (reviewed on the float64 path; the dd path
only changes v, the column sums of |A|, which come from A and Al with an INF factor).
Also to check: the refined A is not symmetric-structured; v = column norms of A feed every other class, so a v too small
(for example Al left out of v, or the 8U slack of norms) lowers win_Y, win_c by the same factor.

## Run forecasts (07:52 UTC)
- compare (30,21,20) all columns: forecast ~10 min, passes, my R norms ~1e-11, program above mine by up to its rounding part 1.1e-7.
  Result: 9 min (522 s), passes; R mine max not printed that run; program's - mine max 1.078e-07; v ratio 0.999999999. Scored: right.
- compare (60,31,30), 60 sampled reps + edges: forecast 15-20 min, peak ~4 GB, passes, excess <= 8e-7.
- 08:20 UTC: three compares in parallel: (30,21,20) all columns again with slack stats (~10 min), (45,21,20) 100 reps (~10 min),
  rho 1/36 centre (30,21,20) 60 reps (~4 min). Forecast: all pass; slack ~6e3 at (30,21,20); maxdiff ~2e-12 at 1/48.
  For 1/36 |A| ~ 7e10, forecast maxdiff ~1e-15 and passes. (60,31,30) scored: passed in 320 s, slack 1.6e4, maxdiff 3.2e-12 -> right.
- Faults (30,21,20), forecast before running (written 07:58): splitpart, df_factor, cdirect seen; others unseen by check_dd.
  Scored: also seen: mu0_norm and gauge and omega_sign only by compare (not forecast: I expected check_dd to see gauge). 
