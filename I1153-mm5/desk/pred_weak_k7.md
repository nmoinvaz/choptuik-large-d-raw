# Order (k7) predictions, written 08:40:27 UTC, before any k7 run (cap: launch + 90 min)
Runs (`weak_dir.py --w 8 --plan asked`, every segment on `Solver.plan` tol 1e-30, hmax 0.05; the state of k5 unchanged):
lane A (7 threads): M 384 = inputs/spectra/rn384_D3.0220_M384.npz (the converged (a)), then M 320 = states/k5_a_D3.0220_M320.npz if the cap allows; lane B (11 threads): M 512 = states/k5_a_D3.0220_M512.npz.
Reference on the stored plan (k5): sigma_exact M 320 1.517e-7; M 384 8.33e-13, 8.25e-13, 5.11e-11, 5.13e-11.

1. M 384 asked plan, residual of (a): the stored-plan |F|_2 is 9.9e-13 (converged); on the asked plan 1e-13 .. 1e-8, central 1e-11 (the residual of the unconverged seed agreed to 4 digits across plans at 1.7e-3, so the plan difference is below 1e-7 relative).
2. sigma_1 at M 384 on the asked plan: within a factor 3 of 8.33e-13 (2.8e-13 .. 2.5e-12): 55%; at or above 1e-8, the "near 1e-7" branch: 15%; in between: 30%. (The cliff-from-plan mechanism is possible but the residual does not see the plan.) sigma_2 within 10% of sigma_1, sigma_3,4 within 20% of 5.1e-11 if sigma_1 stays.
3. Weakest vector (if sigma_1 < 1e-9): centre block, odd, median k/M 0.93 .. 0.98, Delta amplitude < 1e-6; if sigma_1 rises to the 1e-8 region: the same band-edge location (kept) 60%.
4. M 320 asked plan (if run): sigma_1 within 10% of 1.517e-7: 85%; its residual on the stored and asked plan equal to 4 digits (k6): 90%.
5. M 512 asked plan: residual finite, |F|_2 4.444e-4 (k6) on the asked plan, 0 non-finite, stored plan 14336 non-finite (the new log line prints both): 95%. Completion inside the cap: 40% (step 50 .. 90 min from t_call 171, 347, 673, 999 s at M 192, 256, 320, 384 and the asked plan's 1.3 .. 1.8 times the stored plan's steps; plus 10 min for the exact sigma). If it completes: sigma_1 <= 8.3e-13 at the band edge: 65%.
6. Controls: (a) exact |J x_j| within 3x of the LU's sigma_j passes if sigma_1 > 1e-14: 90% at 384, 99% at 320; (b) passes. The pilot of the new code path at M 192 (08:35 .. 08:39, `out/weak/k7_pilot_M192.log`): both residuals equal (2.7786e-2), steps 2477 -> 2754, controls ok, so the option runs; `--mutate` of the unchanged control path exits 1 as in k5.
7. Peak RSS of one lane: 384 8 .. 14 GB, 512 15 .. 30 GB (a dense f64 J is 8.3 and 14.8 GB); the 2.1 GB of the failed k6 run was before the matrix existed (it died in the step's first part). Wall 384: 22 .. 35 min with 7 threads x2 slower than the 14-thread runs: 45 .. 70 min.
Falsification: item 2 fails if sigma_1 at 384 lies outside 2.8e-13 .. 2.5e-12. Reading of t5: near 8e-13 -> cliff is M's, F532/F534 stand; near 1e-7 -> a correction of F532/F534.

## Scored 10:15:03 UTC
1. |F|_2 of (a) at M 384 on the asked plan 9.966e-13 (stored 9.894e-13): inside 1e-13 .. 1e-8; my centre 1e-11 was 10x high.
2. sigma_1 at M 384 on the asked plan 1.377e-7: WRONG for the 55% branch (within a factor 3 of 8.33e-13); it is the 15% "at or above 1e-8" branch. sigma_2 1.393e-7 (within 10% of sigma_1, right); sigma_3,4 1.697e-7, 1.701e-7 (the clause assumed sigma_1 stays, void).
3. Weakest vector: centre block, odd, median k 377 of 384 = 0.982 (predicted 0.93 .. 0.98, at the edge), Delta amplitude 3.7e-13 (< 1e-6, right); band-edge location kept (right).
4. M 320 asked plan: NOT scored, killed at the cap (exit 124) in its step; its asked-plan residual 1.6289e-3 equals the stored plan's (right, 3112 -> 3934 steps).
5. M 512: residual line right (asked 4.4445e-4, 0 non-finite; stored 14336 non-finite); completion inside the cap: did not complete (40% predicted): killed at 10:10:37 after 87 min still in the f64 step, no sigma.
6. Controls at M 384 passed (a) and (b), as predicted. The new cross-check tool `k7_cross.py` reproduces both runs' sigma to 1e-3 and its mutation (random vectors in place of the stored run's) fails, exit 1.
7. Peak RSS: wrong. The largest total of all weak_dir processes was 4.63 GB (M 384 2.55 GB, M 512 2.1 GB), not 8 .. 30 GB. Wall at M 384 3515 s (58.6 min, f64 step 2826 s) inside 45 .. 70 min; the step at 7 threads was 2.8x the 14-thread stored-plan step (999 s), with 1.26x the steps.
