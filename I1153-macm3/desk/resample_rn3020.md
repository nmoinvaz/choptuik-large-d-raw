# desk/resample_rn3020: the re-noded M 320 -> M 384 seed at D 3.020 (#1153, t5's order after 3.024; written 2026-12-09 00:29 UTC, before any solver run on this seed)

Machine macm3. Code: main cb6c9ab96 (hp rev), venv-macm3-i1153b, the same `desk/build_seed_rn.py` as at 3.028 and 3.024. Budget: ends 03:45 UTC 9 Dec; no call starts if its predicted end is after it.

## Premise
Input: raw I1153-dh610/march/mqf_D3.0200_M320.npz, git blob b30d57aa69764afc945ff7b1224443b2da307573 (at origin/main when read), sha256 9c279faf552cbfa87fe74cbe5ec5f0f6d29464efe3918348ab11ff63419b97e2.
It is the converged state of dh610's solve mqf_D3.0200_M320 (json: converged, reason floor, |F| 9.27e-28, 5 Newton steps, 1889 tilted steps, margin 5.609e-4, rev b9810d80),
Delta 2.2033045297805868301101566011983051689466395504310. Same chart as at 3.028 and 3.024 (K 20 nodes, designed h). The guard reference 2.2033045297805868301 is this Delta.
I use mqf and not mqfr_D3.0200_M320.npz (blob e65154077572aa6d368f3a22613c94ce19592e01: the replan to the state's own plan, 1778 steps, one more Newton step, |F| 6.09e-28,
Delta 2.2033045297805868301101566011986256...; the two Delta differ by 3.2e-31). As at 3.024, M 384 needs more steps than M 320's own plan: its own plan was 1.137x (3.028) and 1.174x (3.024)
the M 320 own plan, which would put it near 2090 here. mqf's 1889 steps are the most dh610 stored (the original mq_D3.0200_M320.npz failed: floor_cut at |F| 1.14e-5, not converged).
So 1889 is about 10 percent below that estimate (3.024: 2.4 percent below, and it converged). The probe (end rel, margin) is compared with the 3.024 probe (end rel 9.41e-6, margin 5.449e-4)
before call 1; a probe far outside that stops the run for t5's answer, since the plan is not mine to change.
Seed (rn/seed384_from320_D3.0200.npz, 821678 bytes): resample_z exact, K 20; h and hp resampled by zero-padded FFT as before, band-limit tails 9.83e-17 and 9.63e-17,
round trip M 320 -> 384 -> 320 3.25e-19 and 1.30e-18 (3.024: 8.8e-17, 1.1e-16, 1.6e-19, 4.3e-19).

## Two measured points and the tails (desk/tails_rn3020.py; block 0; geometric mean of the |c_k| growth at k = 241, 289, 313 of dh610's M 320 states)
| D | dDelta(M 384 - M 320) | tail growth per 0.004 into this D |
|---|---|---|
| 3.028 | -3.974e-9 | |
| 3.024 | -1.3795e-08 | 1.744 (from 3.028) |
| 3.020 | to predict | 1.812 (from 3.024; measured, the M 320 state is in hand) |
The change grew G = 3.471x from 3.028 to 3.024; the csv sigma grows 2.485x over that step and over the next.

## Predictions (written before the probe and before call 1)
1. dDelta(M 384 - M 320) at D 3.020: **central -5.0e-08, range -(3.4 to 8)e-8** (negative; the range is for the magnitude).
   Scalings, all from the two measured points; the tail growth into 3.020 is measured, not guessed:
   (A) log-linear in D, the measured growth G per 0.004 again: -4.789e-08 (0.814 of the 3x bar of sigma 5.881883e-8).
   (B) |dDelta| proportional to tail^p, with p = ln G / ln g1 = 2.24 calibrated on the 3.028 to 3.024 pair and the measured tail growth 1.812 into 3.020: -5.213e-08 (0.886 of the bar).
       With p = 2: -4.528e-08; with p = 3: -8.204e-08 (1.39 of the bar). The p rests on one pair of one chart.
   (C) the model3x exponent (x2.485 from the 3.024 measurement): -3.428e-08 (0.583 of the bar). This is the low edge: the measured growth has been above it (3.47x against 2.49x).
   Central = the geometric mean of (A) and (B). The weak points: two measured dDelta, one pair for p, and the growth rate itself may change. My earlier misses: 7x at 3.028 (tail scaling alone), 1.25x at 3.024.
2. Start |F| of the resampled seed (the probe): central 5.2e-04, range 3e-4 to 1.5e-3. Basis: the starts were 1.247e-04 (3.028) and 2.486e-04 (3.024), which grow as tail^1.24;
   with the measured growth 1.812 into 3.020 that gives the central value.
3. Time per call: 1889 steps x 1.82 to 2.05 s per step (3.028: 1.82 and 1.94; 3.024: 1.97 and 2.01) = 3440 to 3870 s, central 3800 s (63 min); the finalizer 26 s.
   Calls: with c1 1.36 to 1.46 and c2 2.41 to 2.77 (3.028 and 3.024), F1 = 3.9e-07 and F2 = 4.3e-13 at the central F0; F2 spans 3.6e-14 (F0 3e-4, low c) to 3.0e-11 (F0 1.5e-3, high c) against tol 1e-12.
   Two Newton calls are likely, and a third is possible (about 20 percent, when F0 is above about 6e-4).
   Timeline from a start near 00:50 UTC: call 1 ends about 01:55, call 2 about 03:00. A third call would end after 03:45 and does not start; then I stop and report the last state.

## What each outcome of dDelta means for the model3x row at D 3.020
The csv row (march/delta_tilted.csv, kind model3x): sigma 5.881883e-8 = 3 x 1.960628e-08. Measured |dDelta| is Delta(M 384) - Delta(M 320), Delta(M 320) = 2.2033045297805868301.
- |dDelta| <= 1.9606e-08: bin 1, sigma holds at 3.020 and overstates the change by 5.881883e-8 / |dDelta| (3 or more); the model's 1-sigma overstates it by 1.9606e-08 / |dDelta|. My estimate 3 percent.
- 1.9606e-08 < |dDelta| <= 5.881883e-8: bin 2, inside the 3x bar, the model's 1-sigma is low by |dDelta| / 1.9606e-08 (1 to 3). My estimate 70 percent; the central prediction is at 2.55.
- |dDelta| > 5.881883e-8: bin 3, sigma understated by |dDelta| / 5.881883e-8; the csv sigma is not usable at 3.020 and below. My estimate 27 percent.
The Newton convergence error of dDelta is stated as before (the last step's Delta move per unit |F| times the final |F|; an extrapolation, not an enclosure), and dDelta is the resolution change,
not an error bar on Delta(M 384). The Delta move per unit |F| of the previous state, by step, is reported with each call (3.028: -6.57e-6, -0.149; 3.024: -6.03e-6, -0.137);
the step-1 value does not predict the final dDelta.

## Stop rules (as at 3.024)
floor, cut with min_cut 2, two lam at or below 0.125, gate (3 calls, |F| 1e-3), feeder tol 1e-12 and no replan, the branch guard |Delta - 2.2033045297805868301| > 1e-6,
and no call starts if its predicted end (start + 4100 s) is after 03:45 UTC 9 Dec. If the budget ends before convergence: stop and report the last state, no extension.


## Probe (written 2026-12-09 00:30 UTC, rn/rn384p_D3.0200_M384.*, one residual, 39 s)
Start |F| 5.41e-4 against the central 5.2e-4 (range 3e-4 to 1.5e-3): inside, 1.04x the central value. Margin 5.623e-4 (dh610's M 320: 5.609e-4), 1889 tilted steps, end rel 2.09e-5.
End rel is 2.2x the 3.024 probe's (9.41e-6), as is |F| (5.41e-4 against 2.49e-4: 2.2x), so end rel / |F| is 0.039 in both (3.024: 0.038): the 1889 steps are no worse resolved than 2051 were. The run goes ahead.

## Call 1 (written 2026-12-09 01:36 UTC, rn/rn384_D3.0200_M384.{jsonl,json,log,_ckpt,_fail}): STOPPED by the floor/cut rule
Newton call 1 (lam 1.0, 3847 s wall, 3752 s in the call, 1889 steps): |F| 5.408e-4 -> 4.412e-4, a cut of 1.23 (the rule needs 2). dz 2.443. Delta - Delta(M 320) = +1.2267e-8.
Pivots of the linear solve: 1.715e-8 and 20.9. At 3.028 and 3.024 the smallest was 4.18e-5 and 3.81e-5 at M 384, and 4.08e-5 at dh610's M 320 at 3.020 (every step of mqf). It is 2200x smaller here.
Move of Delta per unit |F|: +2.27e-5 (3.028: -6.57e-6; 3.024: -6.03e-6). F1 / F0^2 = 1509 (3.028: 1.36; 3.024: 1.46): the step is not in the quadratic regime.
Against the predictions: start |F| 5.41e-4 held (central 5.2e-4); time 3847 s wall held (3440 to 3870 s); the cut did not: I expected F1 = 3.9e-7. No dDelta can be quoted: the state is not converged,
and the first-step Delta move has the opposite sign to the predictions. Raw state of the stop: rn/rn384_D3.0200_M384_ckpt.npz (state 1).
Precedent at M 320: dh610's mq_D3.0200_M320 stopped the same way (floor_cut at |F| 1.14e-5, cut 1.51 at its 3rd step), and mqf, restarted from its _fail state, converged in 5 steps. That Jacobian's smallest pivot stayed at 4.1e-5.

## Replan of the seed to M 384's own plan, and a prediction for the call (written 2026-12-09 01:39 UTC, before the call; t5's order 01:36 UTC)
Check of the option (no code change): `pilot.py --replan` (cb6c9ab9, `Chart.replan`, line 291) replans the valley segment at the start state with `ch.s.plan(zh, zl, --tol_step, --hmax)`.
That is the same call the pilot makes for "the converged state's own plan" at M 384 (3.024: 2102 steps), so M 384 is accepted. Defaults tol_step 1e-30 and hmax 0.05 are dh610's mqfr values (json). Fresh runs only; tag rn384r (new files).
Replan probe (rn/rn384rp_D3.0200_M384.*, seed rn/seed384_from320_D3.0200.npz, the exact resample of mqf, 75 s): 1889 -> **2566** tilted steps (my estimate 2090; the 3.024 seed's build-script plan was 2813 against 2102 for its converged state, so
a seed's plan is not the converged state's). The probe's max |F| 5.4077e-4 and end rel 2.0928e-5 are bit-identical to the 1889-step probe (margin differs in the 9th digit): the max |F| is not set by the valley segment,
so the residual probe cannot tell the plans apart; the Jacobian can.
Prediction for the one Newton call (--replan, --it_max 1, the cut rule 2 kept, no other change), by the smallest pivot of its first Jacobian (reported in the jsonl row after the call; the pilot prints nothing before):
- under (b), a short plan: about 4e-5 (3.8e-5 to 4.2e-5, as everywhere else), the first Delta move about -3e-9 (-6e-6 per unit |F|), |F| cut by 100 or more;
- under (a), a fold: about 1.7e-8 again, Delta +1.2e-8, cut near 1.2.
My own weights: 50 percent (b), 45 percent (a), 5 percent something else (a pivot between 1e-7 and 1e-5 would be neither). A result near 1.7e-8 with 2566 steps also says the plan is not the cause.
Time: 2566 steps x 1.97 to 2.05 s = 5050 to 5260 s, central 87 min. A start near 01:43 UTC ends near 03:10, inside 03:45; a second call does not fit.

## Result of the replanned call (written 2026-12-09 03:01 UTC; run 01:39:34 to 03:00:56 UTC, 4911 s, 2566 steps)
Smallest pivot of the first Jacobian: **1.71549e-8** (rn/rn384r_D3.0200_M384.jsonl, field piv; 1.7154870e-8 against 1.7154860e-8 on the 1889-step plan, the same to 6 digits; pivot ratio 20.949402045609226 in both).
Prediction (b), about 4e-5: **failed**. Prediction (a), about 1e-8: held (the number is the same one, not just near it).
Other values: |F| 5.4077e-4 -> 4.4126e-4 (cut 1.23; the 1889 plan: 4.4119e-4), last step dDelta +1.23e-8 (Delta - M 320's: +1.227e-8, as before), lam 1.0, end rel 8.47e-9 in both. Rule: floor_cut (cut 1.23 < 2), not converged.
Delta of state 1: 2.20330454204759087 (replan) against 2.20330454204767348 (1889 plan): they differ by 8.3e-14, so the plan changes the Newton step by that much and no more.
What this shows: the plan length is not the cause of the near-null mode. The M 384 Jacobian at the M 320 solution's resample has a pivot of 1.7e-8 on both plans, against 4e-5 at M 320 and at every other M 384 start. It does not say what the mode is: a fold of the M 384 family, a branch point, a defect of the resample at this D (the resample of mqf only, state 1 not being a seed here), or the mode of the 4e-5 pivot sitting differently at this M. It is a measurement of one Jacobian, not of the family.
No second call: it would end after 03:45 (4911 s from 03:02 is 04:24).
