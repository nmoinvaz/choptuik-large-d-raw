# I1192 plan 4: the cause of the B3 miss at kf 13, S = 1e-18, then the two variants (written 08:22 UTC 5 Dec, before the diagnostic)

t5's request (hc, after report 5): find the cause of the miss first, before any variant; then run S = 1e-17 and 5e-15 at kf 13 with
B3's criterion unchanged; mark the checks out of the plan's scope; run the other err readers; list track C's new README values.

## What the logs of the 1e-18 run say (read before the diagnostic)

rec_pl13_1e-18_D40.jsonl, two steps, no step accepted at the third:

| step | max abs F | max abs dz | dDelta | lam | max abs F after | note |
|---|---|---|---|---|---|---|
| 0 | 1.873e-16 | 5.524e-18 | -1.000e-18 | 0.5 | 9.365e-17 | lam 1 was rejected, 1/2 accepted |
| 1 | 9.365e-17 | 1.376e-18 | -5.0e-19 | 0 | | all nine trials (1 to 1/256) rejected, run stops "no trial step accepted" |

Facts: F after the half step is F/2 to 16 digits (F is linear over the step); the applied dDelta is lam x (-1e-18) = -5e-19, so the miss of
5.0e-19 is the half of the plant the line search did not remove. It is not a floor in Delta. The acceptance rule of newton_qd (driver.py:
a trial is accepted if the Newton correction at the trial point, with its own Jacobian, is smaller in max norm than dz, or max abs F <= 1e-50;
a Jacobian that is not finite or is singular rejects the trial silently) is what stopped the run. dz is 5.5e-18 at S 1e-18 and 1.376e-18
(a quarter, not a half) after the half step; at S 1e-21 it is 8.55e-21, the size of the unplanted reload's own 8.9e-21 (r3_13_D40).

## Hypotheses for why the full step (lam 1) at S = 1e-18 is rejected

- H1: the trial's Jacobian raises ValueError (non-finite or singular), so the trial is rejected without a number.
- H2: the trial's F is at the floor but its correction dz_new is not smaller than dz (a weak direction turning between iterates).
- H3: the trial's F is not small (the response of F to the step is not linear over the full step).

## Diagnostic (b3_diag.py, a copy of newton_qd's first step; no polish; nothing it writes enters a table)

State: states_kf/k13_D40/up7_D40.0201_full.npz, kfreeze 13, plant 1e-18, the same plan as the run. For lam = 1, 1/2, 1/4: max abs F
(residual only), then the Newton correction at the trial (its own Jacobian): max abs dz, the Delta part of it, the index of the largest
component of dz, the pivot range, and any exception. Also for the base point: the index of the largest component of dz, and the Delta
component. Pass criteria written now, per hypothesis:

- H1 holds if the lam = 1 trial raises ValueError.
- H2 holds if the lam = 1 trial has max abs F <= 1e-30 and max abs dz_new >= 5.524e-18.
- H3 holds if the lam = 1 trial has max abs F > 1e-30.
- The lam = 1/2 trial must reproduce the run (F 9.365e-17, dz 1.376e-18); if it does not, the diagnostic is not the run and its
  reading stops there.

## Variants (after the diagnostic; criteria unchanged from B3 in plan 1)

kf 13 at D 40.0201, plants S = 1e-17 and 5e-15, same flags as pl13 (extras.sh p13): recovered iff B0 (converged, max abs F <= 1e-50) and
|Delta(planted polish) - Delta(polished state)| <= 1e-24 (an absolute bar). Not recovered is a failure; the cause is read from the same
fields as above. No threshold changes.

## Addendum at 08:31 UTC 5 Dec: the diagnostic's result and the variants' prediction rule (written before the variants and their previews run)

Plant 1e-18, kf 13, D 40.0201 (diag_pl13_1e-18_D40.json, diag2_pl13_1e-18_D40.json):

| trial | max abs F | max abs dz_new | dz_new / dz_base | verdict of the rule |
|---|---|---|---|---|
| step 1 base | 1.873e-16 | 5.524220e-18 (index 7) | | |
| step 1, lam 1 | 8.796e-32 | 5.531727e-18 | 1.0014 | rejected |
| step 1, lam 1/2 | 9.365e-17 | 1.375857e-18 | 0.249 | accepted (the run's second state) |
| step 2 base | 9.365e-17 | 1.375857e-18 | | |
| step 2, lam 1 | 2.199e-32 | 1.3938e-18 | 1.013 | rejected |
| step 2, lam 1/2, 1/4, 1/8 | 4.7e-17, 7.0e-17, 8.2e-17 | 1.73e-18, 1.64e-18, 1.53e-18 | 1.26, 1.19, 1.11 | rejected |

H1 (ValueError) fails: no exception. H3 fails: F at the full step is 8.8e-32. H2 holds: F <= 1e-30 and dz_new 5.5317e-18 >= 5.524e-18. The
lam 1/2 trial reproduces the run (9.365e-17, 1.376e-18). Cause: newton_qd (hp/python/hpkernel/driver.py ls="dz") accepts a trial iff the
correction at the trial is smaller than the current one in max norm, or max abs F <= tol (1e-50). The near-null junk direction (Delta-free,
sigma about 1.6e-14) carries the max norm of dz; the full step lands at F 1e-32 but the correction at the landing point is that direction's
Newton 2-cycle image (the full step's correction is -dz with 0.14% more magnitude), so the rule rejects it. It is an acceptance artifact of
the line search, not a floor in Delta. The full-step trial's own dDelta is +2.9e-24 (step 1) and +7.2e-25 (step 2): the planted Delta
is recovered to the bar at the rejected full step.

Rule for the variants, from the mechanism: a plant S is recovered by the polish iff the lam 1 trial of step 1 satisfies the acceptance rule
(ratio dz_new/dz_base < 1); otherwise the polish stops after the half step with Delta missed by S/2. Evidence for the rule: S = 1e-15 recovered (ratio just below 1), 1e-18 not (1.0014), 1e-21 recovered (6.5e-4).
There is no trend in S, so the outcome of S = 1e-17 and 5e-15 is not predicted by size. Prediction = the lam 1 ratio of a first-step
preview (b3_diag.py, lam 1 only, no polish): ratio < 1 predicts recovered (B0 and |diff| <= 1e-24); ratio >= 1 predicts a stop after step
1 with |diff| = S/2 (5.0e-18 for S = 1e-17, 2.5e-15 for S = 5e-15). The polish runs follow the previews and their criteria are unchanged
from B3: recovered iff B0 and |Delta(planted polish) - Delta(polished state)| <= 1e-24. A prediction that the polish contradicts is
reported as such. Neither variant changes a threshold.

## Addendum at 08:34 UTC 5 Dec: previews done, predictions for the variants (written before the two polishes start)

Previews (run_preview_variants.log, b3_diag.py, kf 13, D 40.0201, lam 1 of step 1, no polish):

| S | base max abs dz | lam 1: max abs F | lam 1: max abs dz_new | dz_new / dz | rule at lam 1 |
|---|---|---|---|---|---|
| 1e-17 | 5.297521e-16 | 8.80e-30 | 5.297517e-16 | 0.9999993 | accepted |
| 5e-15 | 7.328302e-10 | 6.44e-21 | 7.328302e-10 | 1 + 3.5e-11 | rejected |

Predictions (a prediction is a statement the polish can contradict):

- S = 1e-17: step 1 is accepted at lam 1 (a hair-pass, like 1e-15, whose ratio is 1 - 1e-8 or less). Predicted recovered: B0 and
  |diff| <= 1e-24. The risk is step 2: the carried correction is again the junk direction's; at 1e-15 it collapsed (dz 1.06e-11 to 6.8e-24).
  If step 2 is rejected the polish stops at |F| 8.8e-30 (B0 fails) with |diff| about 2.9e-22.
- S = 5e-15: lam 1 is rejected (the ratio exceeds 1 by 3.5e-11), so the polish takes a smaller trial first. Predicted not recovered, the
  1e-18 pattern: it stops with |diff| of the order S/2 = 2.5e-15 and B0 failing, unless a smaller lam accepts and step 2 passes.

Criteria unchanged from B3: recovered iff B0 and |Delta(planted polish) - Delta(polished state)| <= 1e-24. Both polishes (pl13_1e-17_D40,
pl13_5e-15_D40) run as extras.sh p13 runs them: run_kf.sh with ../states_kf/k13_D40/up7_D40.0201_full.npz, kf 13, 2 threads each, nice 10.

## Addendum at 08:41 UTC 5 Dec: the two variants, against the predictions above

| S | prediction | result | B3 (B0 and |diff| <= 1e-24) | steps, lam | |F| | |diff| |
|---|---|---|---|---|---|---|
| 1e-17 | recovered | recovered | met | 4, lam 1 at every step (ratio 0.9999993 at step 1, then dz 5.3e-16 to 4.9e-32 to 1.7e-47) | 2.2e-58 | 5.37e-29 |
| 5e-15 | NOT recovered (stop with |diff| of order S/2) | recovered | met | 6, lam 1/2 at step 1 (lam 1 rejected, ratio 1 + 3.5e-11), lam 1 after | 2.6e-58 | 1.76e-27 |

The 1e-17 prediction held. The 5e-15 prediction was wrong: the half step it allowed for in its closing clause was taken at step 1 and step 2
then ran at lam 1 (dz_new/dz 0.506), where the 1e-18 plant's step 2 failed at every lam (ratios 1.013, 1.26, 1.19, 1.11, ...). The
rejection of lam 1 at step 1 does not predict a stall: it predicts only a half step. What decides the stall is the state after the half step.

The five sizes at kf 13: 5e-15, 1e-15, 1e-17 and 1e-21 recovered, 1e-18 not. No size between recovers or fails by a trend (1e-17 recovers, 1e-18
does not, 1e-21 does). B3's bar is unchanged and not met for 1e-18 at kf 13. Both variants are reported as extra plants in
freezing_cut_dd.py --checks (kf 13 only); only 1e-18 gates.

## Correction at 08:47 UTC 5 Dec (to the 08:31 addendum)

The sentence "the planted Delta is recovered to the bar at the rejected full step" is wrong as written. The full-step trial's dDelta (+2.9e-24 at
step 1, diag_pl13_1e-18_D40.json) is the Delta part of the Newton correction at that trial: the Delta still to be removed after the full step.
It exceeds B3's 1e-24, so the bar is not met at the rejected full step; it is met only if a following step is taken. The cause (the acceptance rule
rejects the full step and then every trial of step 2) does not change.
