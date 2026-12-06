# #1230 step 2: amendment to criteria_step2.md, written 2026-12-06 00:11 UTC, before the fit runs on the real coordinates

Ordered by t5 (hc to mm5, #1230). Nothing has been run on the real coordinates' fit yet (`fit_real.py` has not run on them).

## The planted test, as registered

FAIL on rule 3 (detection). Rules 1 and 2 pass. Scored by `score_planted.py` on `planted_fit_v22v23_t21.json` (`score_planted_t21.txt`).

- Rule 3 fails in 4 of the 6 noise-limited cells: poly6 at 1e-16, pole_far at 1e-16, asym at 1e-20 and 1e-16.
- Cause for pole_far and asym: the degree that leave-one-out picks is 8 to 14 of 21 fitted D, and a fit that flexible absorbs a
  10 eps shift at one D. (poly6 at 1e-16 picks degree 6, caught 0.85 against 0.90 and false flags 0.12 against 0.10: a marginal miss
  that this cause does not explain.)
- Two runs are kept. `planted_fit_v22v23.json` (15 trials) has a defect: the mutation cycled through the 15 smallest fitted D and never
  shifted the 6 largest, against the criteria's "every fitted D". `planted_fit_v22v23_t21.json` (21 trials, same seeds for the first
  15) is the scored one. The 15-trial run fails rule 3 the same way (`score_planted_t15.txt`).

## Amendment

Rule 3 becomes **reported, not scored**. The real run claims no outlier detection and uses no LOO flag. Its output is used only for
what passed on planted truth: the leave-one-out accuracy and the error bars loo_rms, spread and loo_nbr (rule 2: each covers in at
least 90% of trials in every full cell; loo_nbr at 0.905, at the edge). This narrows the claim; no threshold moves, and rules 1 and 2
are unchanged.

## What the real run reports (v22 and v23 only), fixed now

Per coordinate: the degree chosen (of 21 fitted D, D 1000 left out); D 1000's held-out prediction minus its stored value (a);
the leave-one-out error at every fitted D; the three error bars (loo_rms, spread, loo_nbr). Each is set against
2.7e-22 = 1e-26 / |w_23| with |w_23| = 3.724e-5 (the error v23 may have for 1e-26 in Delta), and for v22 against 1.4e-21
(= 1e-26 / 7.0e-6, alone). Also w.a over the two. The three bars are different things and none is a rigorous enclosure.

**Stop rule.** If the leave-one-out errors exceed 1e-20 at more than half of the fitted D (11 or more of 21), or the chosen degree is
8 or more, the report says "the fit does not reach the 1e-26 level" for that coordinate and stops there: no prediction is quoted as
a start. The other 22 coordinates (3 points each) are reported as stored values only, with no fit claim.

## Not run

R_B at D 250, 300 and 1291 (t5: no go, K is stored only at D 1000; revisit only if this fit reaches 1e-22).
