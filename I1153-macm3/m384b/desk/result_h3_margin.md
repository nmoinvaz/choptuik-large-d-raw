# desk/result_h3_margin: H3 (the tilted chart's margin closes at the jump's theta index) against the nine M 384 seeds (#1153; 2026-12-10 07:25 UTC)

Prediction and rules: desk/predict_h3_margin.md (pushed 4310aedba before the table was built; it discloses that the margin fields were seen
when I listed the JSON keys earlier). Script desk/h3_margin.py, outputs desk/h3_margin.out, desk/h3_idx18.py and .out. No solve, nothing rerun:
the stored seed outputs come from jac_diag.py --blocks_only (3.020, 3.018, 3.016 with the Jacobian too) on exactly these seeds, and
the residual peaks were recomputed from each stored F.npz.

Table. Grid: theta_j = pi j / 384 on every row. min(c-x) is the profile's gap_min over the valley segment (segment 5 at every D); margin is
min(c - x + omega x_theta). Residual: largest |F| of the seed's centre block, field and theta index of it. Pivot: the Newton step's
smallest pivot on the seed (only the first iteration of a solve call or a diag run has one; blank = no Jacobian was built).
| D | min(c-x) | idx | margin | idx | centre residual | peak (field @ idx) | pivot | a tail | residual / tail |
|---|---|---|---|---|---|---|---|---|---|
| 3.028 | -9.30e-4 | 32 | 5.48e-4 | 63 | 1.22e-5 | a @ 231 | 4.2e-5 | 1.78e-6 | 6.8 |
| 3.024 | -1.21e-3 | 34 | 5.45e-4 | 68 | 2.88e-5 | a @ 236 | 3.8e-5 | 3.10e-6 | 9.3 |
| 3.022 | -1.36e-3 | 35 | 5.54e-4 | 71 | 4.49e-5 | a @ 237 | | 4.14e-6 | 10.8 |
| 3.020 | -1.52e-3 | 36 | 5.62e-4 | 73 | 7.09e-5 | a @ 237 | 1.7e-8 | 5.63e-6 | 12.6 |
| 3.019 | -1.60e-3 | 36 | 5.65e-4 | 75 | 8.90e-5 | a @ 237 | | 6.60e-6 | 13.5 |
| 3.018 | -1.68e-3 | 37 | 5.68e-4 | 76 | 1.10e-3 | a @ 18 | 3.1e-11 | 7.77e-6 | 142 |
| 3.017 | -1.77e-3 | 37 | 5.74e-4 | 78 | 2.55e-2 | a @ 18 | | 9.21e-6 | 2.8e3 |
| 3.016 | -1.86e-3 | 38 | 5.76e-4 | 79 | 2.58 | a @ 18 | 4.2e-13 | 1.10e-5 | 2.4e5 |
| 3.0155 | -1.91e-3 | 38 | 5.82e-4 | 80 | 2.07e2 | a @ 18 | | 1.20e-5 | 1.7e7 |
(3.028 and 3.024 pivots from the solve calls rn384_D3.0280, rn384_D3.0240 at iteration 1, I1153-macm3/rn.)

Verdict: H3 is rejected, on both of t5's rules, with either margin.
1. Rule 2 (margin shrinks by less than 10x from 3.028 to 3.0155): |min(c-x)| goes 9.30e-4 to 1.91e-3, a factor 0.49, so it grows;
   the chart margin goes 5.48e-4 to 5.82e-4, a factor 0.94. Neither closes. Rejected.
2. Rule 1 (peak more than 3 indices from the margin's at two or more of 3.018, 3.017, 3.016, 3.0155): the peak (idx 18) is 19, 19, 20, 20
   indices from min(c-x)'s (37, 37, 38, 38) and 58, 60, 61, 62 from the chart margin's. Four of four. Rejected. The margin's index drifts
   32 to 38 (min(c-x)) and 63 to 80 (margin) as D falls; the residual's peak does not follow it.
3. Control 1 holds (peak index and size from F.npz equal the JSON's at all nine D); the planted peak at idx 37 is found, and 12 is not reported.
4. The power fit (D at or below 3.020, six points) is meaningless: 1/|margin| falls as D falls (spans a factor 1.26 for min(c-x), 1.03 for the
   chart margin) while residual/tail rises by 1.4e6, so p = -61 +- 11 for min(c-x) (standard error of the least-squares fit; leave-one-out
   -77 to -49) and -430 +- 53 for the chart margin (-480 to -383). The sign is the opposite of H3's and the spread is of the fit, not of a
   physical error. My forecast said p of 20 or larger: the size is a miss and the sign was wrong, because I took the margin to shrink.
Forecast scores: rule 2 reject: hit. Rule 1 reject at all four D, peak at idx 17-21: hit (18 at all four; 17 or 21 for some other fields).
Weak directions: partial miss, see below.

What the table does show (not asked, from desk/h3_idx18.out; I record it because it separates the two regimes):
- Above 3.019 the centre block's largest residual sits at idx 231-237 (theta about 0.6 pi), grows smoothly from 1.0e-5 (3.028) to
  2.0e-4 (3.0155), x19 in all, and is the residual that tracks the a-tail (residual/tail 6.8 at 3.028 to 13.5 at 3.019).
- The idx 18 residual is a separate feature: 1.1e-9 (3.028), 2.6e-9 (3.024), 1.9e-9 (3.022), then 1.8e-6 at 3.020 (x935 in 0.002), 4.5e-5
  (3.019), 1.1e-3, 2.6e-2, 2.6, 2.1e2: x25, x24, x23 per 0.001 from 3.020 to 3.017, then x101 per 0.001 and x80 per 0.0005 (about x6000 per 0.001).
  It overtakes the idx 237 residual between 3.019 and 3.018. This is the "blow-up". Its onset between 3.022 and 3.020 is the same range in
  which the seed's pivot collapses from 3.8e-5 (3.024) to 1.7e-8 (3.020).
- So the blow-up is a localized feature at theta about 0.047 pi that turns on near D 3.021 and then grows faster than any power of the chart's
  margin, which does not change by even a factor of 2. Neither H (tails of M 320 grow by 3 to 10) nor H3 (margin) accounts for it. H2 is untested.

Weak directions (the saved _weak.npz; centre data p1 = x[0:384], c0 = x[384:768]; largest |value|, then next two; p1 holds
the direction's centre data (p1^2 plus c0^2, from desk/weak_shares_*.out: 0.9999 in p1), so c0 indices carry no weight):
| D | dir | sigma | p1 peak idx (next two) | c0 peak idx |
|---|---|---|---|---|
| 3.018 | 0 | 3.96e-18 | 26 (43, 24) | 15 |
| 3.018 | 1 | 6.35e-18 | 41 (37, 46) | 36 |
| 3.018 | 2 | 1.01e-15 | 43 (40, 32) | 30 |
| 3.018 | 3 | 1.25e-15 | 15 (14, 43) | 5 |
| 3.016 | 0 | 4.85e-19 | 237 (46, 43) | 39 |
| 3.016 | 1 | 4.05e-18 | 46 (49, 237) | 40 |
| 3.016 | 2 | 7.91e-18 | 36 (39, 35) | 36 |
| 3.016 | 3 | 2.40e-17 | 19 (20, 21) | 10 |
The peaks are scattered over idx 15-49 and 237; none sits at the residual's idx 18 except 3.016 direction 3 (19, 20, 21) and 3.018 direction 3
(15, 14). One p1 peak is within 3 of the margin's min(c-x) index: 3.016 direction 2 (36 against 38; at 3.018 the nearest are 41 and the second-ranked 37 of direction 1).
These are peaks of near-null directions of a seed whose residual is not small, so they say where the Jacobian's weakness sits at that point and not where
the solution's content is. My forecast (broad, no single index) holds for six of eight; directions 3 at both D sit within 3 of idx 18 to 21: a miss on those two.
