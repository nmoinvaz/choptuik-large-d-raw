# forecast (written 2026-12-23 ~12:50 UTC)
- rebuild N0=99, Lmax=2910, --crude53: about 10-15 min; table equals the author's exf99_2910.pkl bit for bit (worst relative difference 0).
- rebuild N0=21, Lmax=6000 (--crude53): about 2-3 min.  N0=41, Lmax=6000: about 8-10 min.  No author table for N0=41; N0=21 compared with exf21_6000.pkl.
- (12:55) `--all` unmutated: about 5 min, exit 0, every gate passes; the three mutations (order, weight, lapse) each exit 1 (order and weight at the weights/direct steps, lapse at series/lemma).
- rebuild N0=99 L=2910 took 596 s (forecast 10-15 min: hit) and is byte-identical to the author's pickle; N0=21 L=6000 took ~2 min, identical bytes (hit).
- (13:15) direct run with the cut: nu = 409, L = 741 about 30 min; nu = 553, L = 1001 about 2 h.  Forecast result: direct/B2 below 1 everywhere, as at nu = 205 (<= 3.5e-4 at l = 0, <= 1e-21 beyond l = 50); the pointwise cut > slot_m failure (first l = 251 at m = 101) shows nowhere in the totals.
- (14:10) --all now includes the group lemma with cut tails (cut_groups, ~5 s); final logs rerun for none, order, weight, lapse, cut; forecast: none exit 0, the four mutations exit 1.
