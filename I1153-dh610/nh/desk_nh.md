# desk: D 3.0150 at M 320 from the nh states (t5's order, 2026-12-10 08:23 UTC; predictions written 2026-12-10 11:22 UTC, before the first call)

Inputs: `nhr_D3.0155_M320.npz`, `nhr_D3.0160_M320.npz`, `nhr_D3.0170_M320.npz` (the converged nh states, replanned at tol 1e-20, zero Newton calls). 21 nodes, the first at 7.85e-05.
Build: `D3.015/run_nh4_build.sh`, `--delta0 quad`; sign and zero controls exit 1; B1 pass (model margin 5.7995e-04), B2 pass (kernel 5.7995e-04, difference 5.93e-10).

## Gate (measured, not predicted)

K3 x P3 check: P3 = |(3.0150-3.0155)(3.0150-3.0160)(3.0150-3.0170)| = 1.0e-9. Start |F| 5.006e-03 (the same to four digits as the old chart's start), K3 = 5.006e6; the rule's bar is 1.5e-2, so it passes and the call goes on.
Delta0 (quad) = 2.1386239083547875 (the old chart's start: 2.13862390880475; the shift is 4.5e-10, the size of the nh shifts at 3.0155 and 3.016).

## Command and stop rules

`pilot.py nh3150s_D3.0150_M320.npz D3.015 --tag nh3150 --threads 10 --it_max 8 --tol 1e-20 --start_max 0.4 --min_cut 2 --gate_calls 3 --gate_F 1e-3`, nice 10, hard stop 14:30 UTC (cap 15:00). Its own floor rule: a call that cuts |F| by less than 10x while |F| >= 1e-20 stops it.

## Predictions (guesses from the three nh solves; their c = F_next / F^2 was 2.6 at 3.0155, 4.6 at 3.016, 0.79 at 3.017, against 3e5 to 4e5 on the old chart at 3.0155)

1. Call 1 cuts |F| by at least 10 (t5's test; below 10 refutes the centre series as the cause): p 0.75.
2. |F| after call 1: 1e-4 (2e-5 to 1e-2), from c 3 to 30 at F 5.0e-3, full step. Call 2: 1e-7 (1e-8 to 1e-5). Call 3: 1e-13 (1e-16 to 1e-9). Call 4 or 5 below 1e-20: p 0.60 within 5 calls, p 0.80 within 8.
3. The first call's step: lam 1 (full) p 0.65; |dz| 0.4 to 0.5 (the same size as at the old 3.0155 and 3.0150 starts).
4. Converged Delta (if it converges) 2.138619 (2.138617 to 2.138621): Delta0 plus the cubic correction from f[3.0155, 3.016, 3.017, 3.018] = 3322, -3.3e-6 to -6.6e-6.
5. margin_min within 1e-5 of the start's 5.7995e-04.
6. Time: 1150 s per call plus 13 s per state at 10 threads, so 4 to 5 calls end 1.3 to 1.6 h after the start.
7. Delta error from the centre series (t5, F509): at 3.0155, 3.016 and 3.017 the shift of Delta was 0.017 to 0.029 of the block ending at x0 the old chart left (3.71e-10 of 2.13e-8, 2.70e-10 of 1.29e-8, 1.57e-13 of 5.37e-12). The block ending at x0 of the old-chart solve grew by 1.65 and 2400 per step in D, so at 3.0150 it would be about 4e-8 to 1e-6 and the old chart's Delta would carry 1e-9 to 3e-8 of that error. The nh solve leaves no block at x0 (it is solved to below 1e-20), so I expect no error of this kind in its Delta. I cannot test that by a comparison here, because no old-chart 3.0150 solve converged.

## Call 1 and the resume (t5's order, 2026-12-10 11:42 UTC; written 2026-12-10 11:42 UTC, before the resume)

Call 1 (11:23:20 to 11:41:33 UTC, 1081 s): |F| 5.01e-03 -> 2.94e-03 (cut 1.7), lam 1, |dz| 0.443, dDelta -4.17e-06, Delta 2.1386197412874842588512699092347719395576779345177, margin 5.801e-04. The pilot's floor_cut 10 rule stopped it. Scored: call-1 cut of 10 or more missed; |F| after call 1 2.94e-03 inside my range (2e-5 to 1e-2), 30x above my 1e-4 centre; lam 1, |dz|, Delta, margin and s/call hit. The old chart's start (|F| 5.006e-3, |dz| 0.443) needed lam 0.125 and its full step gave |F| 296; the nh start's full step gives 0.59 x |F|. c = F1 / F0^2 = 117.

Resume (`run_nh4_resume.sh`, unit `i1153nh4r`, 10 threads, nice 10; the two jac_diag units `i1153nhd1`, `i1153nhd2` run beside it on 10 threads): `pilot.py` as before with `--floor_cut 1.5` (the resume applies the rule to the recorded call 1, cut 1.7) and `--it_max 8` (seven more calls). The stop rules replace floor_cut 10 until |F| < 1e-20:
1. A call k >= 2 that cuts |F| by less than 2 while |F| >= 1e-20 stops it (guard in the script; the checkpoint holds the state after that call).
2. c_k = F_k / F_(k-1)^2 above 1170 (10 x 117) while |F| >= 1e-20 stops it: the model is failing.
3. Below 1e-20 the pilot's floor rule applies (a cut under 10 is the floor, accepted).
4. Hard stop 14:30 UTC.
The guard reads |F| to three digits from the log, so a c is good to about 1%.

Predictions (if c holds at 117): |F| after calls 2 to 7 of 1.0e-3, 1.2e-4, 1.7e-6, 3e-10, 1e-17, 1e-32; Delta within 2.138617 to 2.138621; margin_min within 1e-5 of 5.80e-4. I report after the call that first goes below 1e-6 and at the end.

## Result (written 2026-12-10 14:17 UTC; the jac_diag of the start, unit `i1153nhd1`, is still running and is read below when it ends)

D 3.0150 at M 320 on the nh states converged. Calls (pilot, 10 threads): |F| 5.006e-03 -> 2.94e-03 -> 2.03e-08 -> 4.58e-16 -> 3.85e-26 (stop by tol 1e-20 at call 4, 6507 s of pilot time; per call 1081, 3455, 1711, 1262 s, the diag units ran beside calls 2 and 3 and part of 4). Every step lam 1; |dz| 0.443, 6.84e-2, 5.00e-5, 9.52e-11; dDelta -4.17e-06, +6.16e-07, +2.09e-11, +2.64e-17. c_k = F_k / F_(k-1)^2: 117, 2.35e-3, 1.11 (call 4 ends on the residual floor of the chain, so its ratio is not a model reading). The guard passed every call.
Delta = 2.1386203576293861000513361743284145139337257934202 (call 4's own plan: 1601 tilted steps, 1589 used).
Last-D replan (`run_nh4_replan.sh`, the march's own step, `pilot.py --replan --tag nh3150r`, default tol 1e-28): plan 1589 -> 1601 steps, |F| 3.85e-26 -> 1.75e-28 -> 1.57e-28 (the second call's cut is under 10 below 1e-20: the floor, accepted), 2684 s. Delta = 2.1386203576293861000513361746711930661797215403357, margin_min 5.8005e-04, plan 1601 used of 1601. This is the state to quote (`nh3150r_D3.0150_M320.npz`).

### Scores
| Prediction | Result | Score |
|---|---|---|
| 1. call 1 cuts |F| by 10 or more (p 0.75) | cut 1.7 | miss |
| 2. |F| after call 1 in 2e-5 to 1e-2, centre 1e-4 | 2.94e-3 | inside range, 30x above centre |
| 2. after call 2: 1e-7 (1e-8 to 1e-5) | 2.03e-8 | inside range |
| 2. after call 3: 1e-13 (1e-16 to 1e-9) | 4.58e-16 | inside range |
| 2. below 1e-20 within 5 calls (p 0.60) | at call 4 | hit |
| the resume's c = 117 set: 1.0e-3, 1.2e-4, 1.7e-6, 3e-10, 1e-17, 1e-32 after calls 2 to 7 | 2.03e-8, 4.58e-16, 3.85e-26 | miss, c fell from 117 to 2.35e-3 and 1.11 and the series ended at call 4 |
| 3. first step lam 1 (p 0.65), |dz| 0.4 to 0.5 | lam 1, 0.443 | hit |
| 4. Delta 2.138619 (2.138617 to 2.138621); Delta - Delta0 -3.3e-6 to -6.6e-6 | 2.1386204; -3.55e-6 | hit |
| 5. margin_min within 1e-5 of 5.7995e-04 | 5.8005e-04 | hit |
| 6. 4 to 5 calls end 1.3 to 1.6 h after the start; 1150 s per call | 4 calls, 2.2 h wall (6507 s of pilot time), 1081 to 3455 s per call | calls hit; time miss (the diag units, and the pause between the first call and the resume) |
| 7. the old chart's Delta error | no old-chart solve at 3.0150 exists to compare | not scored |

Reading: t5's test is answered the other way round from the prediction: call 1 cut |F| by only 1.7, yet the full step was a contraction and the quadratic regime then set in at once (c 117 at call 1, 2.35e-3 at call 2). The old chart's start needed lam 0.125 and its full step gave |F| 296. The nh start at the same |F| lets the full Newton step through.

## Rule for the next D (t5, 2026-12-10 14:33 UTC)

The predictor holds the horizon data's harmonics k >= 60 (a_h and m_h) at the last converged state: the parabola for everything else
(`march_rn.py --build ... --hold_k 60`). Reason: these harmonics are noise-like in D, and the parabola's weights at the next D
(3, -3, 1) multiply their amplitude by sqrt(19) = 4.4; with them plain, the start of D 3.0145 had |F| 15.5 (horizon block 15.5) instead
of the 4.1e-3 that K3 x P3 predicted. Desk check: `D3.0145/desk_h.md`.

Rule for the c-rule (t5, 2026-12-10 15:36 UTC): the guard "c_k above 10 c_1" holds only while the steps are quadratic, that is while the cut
grows from call to call. Once the f64-LU steps are linear (a fixed cut per call, here about 1.4e7), c_k = |F_k| / |F_(k-1)|^2 grows as |F_(k-1)|
falls, whatever else happens. Compare c_k only while the cut is growing; below that use the floor rule (a cut under 10x ends the run).
At 3.0150 the growth fell below the 1e-20 exemption; at 3.0145 c_1 was small (call 1 cut 445x) and the guard fired at |F| 1.07e-17.

Correction (16:17 UTC, after call 4 of 3.0145): the steps were not a fixed linear 1.4e7 per call: the cuts were 445, 6.0e4, 1.4e7, 1.34e10 and c rose
0.55, 1.8, 451, 6.95e6. The c rule fails because c_k itself grows once the f64 solve error limits the step, not because the cut is fixed. The
floor rule (a call that cuts |F| by under 10x ends the run) stands in its place.
