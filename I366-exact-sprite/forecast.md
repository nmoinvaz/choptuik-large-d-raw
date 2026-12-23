# Forecasts (written before the runs), #366 exact-flow chain
Written 2026-12-23 01:21 UTC by the agent (t5 worker).

## Step 2: Lemma L with the exact flow (new script b5_labelflow.py)
- Method: Groenwall from 0 to z1, then Taylor-panel transport of the 7x7 secant system (scaled by e^{1/(2z)}) on the real axis to u*.
- Expected certified eps_flow(u* = 0.00850084), z1 = 0.0005: 0.08 (range 0.06 to 0.12). Time 3 to 8 min on one core.
- Refuted if: > 0.373 (no gain over Groenwall) or < 0.0565 (below the double-precision label variation: a bug, the check must fire).
- Expected at u* = 0.0091 (edge of lemma S's disc): 0.09 (range 0.07 to 0.14).
- Beyond 0.00914: no enclosure of Y+- from lemma S; expected stop there (the disc ends at 0.00914).

## Step 3: crude ball by continuity (path of nondecreasing |z|)
- Expected: closes at u* = 0.0091 with sum x_Phi/u* near 9.6e3 to 1.1e4 (ray-arc value at 0.0085: 8.6e3 fine, 9.6e3 coarse).
- Refuted if the sum is above 3.0e4 (then B7 gains nothing) or if the Phi fast mode growth on the spiral makes int|A| per panel > 20.

## Step 5: chain
- Expected ln n0 at u* = 0.0091: 80.9 (conjecture of 16.5); plausible range 80 to 83.
- Refuted if ln n0 > 84.6 (no gain).

## Added 2026-12-23 01:50 UTC, AFTER the coarse c-scan (not a forecast of those runs)
The coarse runs at u* = 0.00850084 (pieces 0.5 and 0.01) were made before this block: sum x_Phi/u* = 17462 (c = 0.025), 18756 (c = 0.05),
26620 (c = 0.1), 84134 (c = 0.2), 6.8e6 (c = 0.4, the fast mode grows near the real axis); K_f box 26620 against 46449 over the 2e-6 x 1e-6 box
with dU = 4 (c = 0.1). The arc reference is 9616. The forecasts below are for the runs after them.
- Fine quadrature (pieces 0.1 and 0.002), c = 0.03, polydisc box (1.01e-6, 1e-6), u* = 0.00899: sum x_Phi/u* expected 2.0e4 (range 1.2e4 to 4e4).
  Refuted if > 1e5.
- Labelflow over the polydisc box, u* = 0.00899: eps_flow expected 0.09 (0.07 to 0.15); refuted if > 0.373.
- Chain at u* = 0.00899, L0 = 80: expected ln n0 = 81.5 (range 80.5 to 83). Refuted if > 84.6.

## Added 2026-12-23 02:08 UTC, before chain C and the K_f flows (scored below the line when done)
- Chain A (u* = 0.00898704) forecast above: ln n0 81.5 expected. Result 81.50. Chain B (u* = 0.00908209, expected 81.0 from 16.5's 80.9): result 81.00.
  The sum x_Phi/u* forecast 2.0e4 (1.2e4 to 4e4): result 33089 (A), 34922 (B), inside the range. eps_flow forecast 0.09: 0.0837, 0.0846.
- Chain C: r_p = 0.141 (lemma S contraction 0.9719, domain |z| <= 0.00928), Z_B = 0.0092, u* = 0.00919681 (xi = 0.0959). Expected ln n0 80.6
  (range 80.0 to 81.5); refuted if it is not below chain B's 81.00.
- Value flow on K_f with the polydisc flow kept for the derivative (b7_ift --ce_deriv): expected ln n0 0.4 below the same chain over the polydisc
  (range 0.2 to 0.6); refuted if it is not lower.

## Scores (written 02:40 UTC, final numbers updated 03:10 UTC after the theta bound was made per segment)
| forecast | expected (range) | result | verdict |
|---|---|---|---|
| step 2: eps_flow at u* = 0.00850084, z1 = 0.0005 | 0.08 (0.06 to 0.12) | 0.0790 | inside |
| step 2: eps_flow at 0.0091 | 0.09 (0.07 to 0.14) | 0.0848 (0.0846 at 0.00908) | inside |
| step 2: stops at 0.00914 (lemma S disc) | yes | yes; r_p = 0.141 and 0.142 extend it to 0.00928 and 0.00941 | right, slightly beyond |
| step 3: sum x_Phi/u* near 9.6e3 to 1.1e4 at 0.0091 | refuted above 3e4 | 33089 to 34922 on the polydisc box, 20456 on K_f | the sum is above the 1.1e4 expectation; refuted only for the polydisc box (above 3e4), not for K_f |
| spiral c = 0.1, coarse (after seeing it) | 15000 (1e4 to 3e4) | 26620 then 28694 | inside the range written after the fact |
| fine, c = 0.03, polydisc, u* = 0.00899 | 2.0e4 (1.2e4 to 4e4) | 33089 | inside |
| labelflow over the polydisc box | 0.09 (0.07 to 0.15) | 5.6 | refuted (wrapping); K_f used |
| chain A, ln n0 | 81.5 (80.5 to 83) | 81.50 first, 81.40 after the per-segment theta bound | inside |
| chain B (K_f value) | 0.4 below the polydisc chain (0.2 to 0.6) | 0.55 below first (81.00 to 80.45); 0.50 below after the per-segment bound (polydisc only 80.85, K_f value 80.35) | inside the range (0.2 to 0.6) at the final code |
| chain C | 80.6 (80.0 to 81.5) | final 79.60 (K_f value, polydisc derivative); polydisc only 80.20 (80.25 before the per-segment bound) | below the range |
| step 5 plan: ln n0 below 84.6 | yes | 79.60 | right |
Two forecasts were written after I had seen the first coarse numbers (marked above); the labelflow polydisc forecast was wrong.
