# I1189-win2: part 1 (the fit window to D 67.77): criteria, written before any plant ran

Written 2026-12-05 03:11 UTC, before `planted_dinf.py` was run at the new window and before the 48 fits were run at its upper ends. Known at this point: the 24 real fits at D <= 67.7671 span 2.3e-9 (from #1178's step 3, run with upper ends 45, 60.1, 61.03, 67.7671); nothing of the real data at upper end 65.0, nothing of any plant.

**Window.** The double-double rows of `hp/data/delta_dd.csv` with D 8.25 to 67.767091: 1199 rows, grid fingerprint (1199, 7edbd6897b64b019) (`planted_dinf.grid_fingerprint`). The cleaning drops 27 of them, as at the old window. The real degree-18 1/D fit to the cleaned rows has residual 4.37e-15 and limit 1.64389374533288.

**The 48 fits.** `dinf_budget.grid` unchanged except its upper ends: D <= 65.0 and D <= 67.767091 (the old ones were 60.1 and 61.03). Lower ends 10, 12, 15; cleaning on and off; models 1/D and 1/(D-2); the two lowest degrees within 2.5 times the best floor: 2 upper ends x 3 lower ends x 2 cleanings x 2 models x 2 degrees = 48. The 65.0 is fixed here and not varied afterwards; its neighbours are reported as information only.

**Plants.** T1 to T6 exactly as `planted_dinf.py` has them (frozen), the base the degree-18 1/D fit to the cleaned real rows of the new window, its limit L = 1.64389374533288. Noise Gaussian, sigma 1e-16 for D <= 60.1 and 7e-16 above it, to D = 67.767091 (the old rule, extended unchanged; the real residual rms above 61.03 is 6.5e-17, so this is 10 times the real scatter). Junk: 20 points in D 27 to 36 offset by +-(1 to 9)e-15, as before. Seeds: 1 (calibration), 2 and 3 (held out).

**Calibration (seed 1, T1 to T5).** The offset of plant p is o_p = (centre of its 48 limits) - L. The correction is o = the mean of o_p. The bar is B = the largest of: half the range of the real 48 fits, and max over p of |o_p - o|, rounded up to one significant figure.

**Grading (seeds 2 and 3, T1 to T5, ten runs; o and B fixed by the calibration).**
- G1: L lies inside [min, max] of the plant's 48 limits.
- G2: |centre - o - L| <= B.
- Reported and not graded: T6 (non-analytic t^{5/2}, outside the fitted class); the junk criterion (the cleaning drops every junk point), which failed at the old window in every plant because one junk point sits at the cleaning's threshold; the 24-fit spreads at each upper end.

**Verdict.** PASS: G1 and G2 hold in all ten held-out runs and B <= 7.5e-9 (half the old bar 1.5e-8). PARTIAL: G1 and G2 hold in all ten and 7.5e-9 < B < 1.5e-8. FAIL: a held-out run breaks G1 or G2, or B >= 1.5e-8.

**Controls, each must fail (otherwise the verdict is void).**
- K1: the ten held-out runs graded against L + 2B: G1 or G2 must fail in at least one.
- K2: graded with B / 10: G2 must fail in at least one run.
- K3: the grid selftest at the new window: its fingerprint is the logged one, one row more, one row less and the whole uncut table each change it, a row above the snapshot's end does not; at the old window the old fingerprint (857, 65abd232eda986b8) is unchanged.
- K4: T6 at |s h(0.1)| = 1e-3 instead of 1e-6, seed 2: G2 must fail.

**What the bar is.** If it passes: an estimator range, not a bound and not a calibrated error: the spread of 48 fit choices, its centre corrected by the planted offset, its half-width fixed by the planted tests. Conditional on Delta being analytic in 1/D. Under the README's wording for the old one: "an estimator range, not a calibrated error".

## Addendum, 03:13 UTC 5 Dec, before any plant ran (the runs started 03:13:16)

K3 as written listed "the whole uncut table changes the grid fingerprint". The new window is the whole table (the last dd row is D 67.767091), so that control cannot fire. It is replaced, before any plant ran, by "the old window's rows (D <= 61.03) give another fingerprint", which can. Nothing else changed.
