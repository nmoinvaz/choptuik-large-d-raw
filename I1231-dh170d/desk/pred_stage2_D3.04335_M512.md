# desk/pred_stage2_D3.04335_M512: D 3.04335 at M 512 on the tilted chart (written 2026-12-11 02:08 UTC, before the seed and any solve)

Order: t5 hc 02:07 UTC 11 Dec (reverses the 22:01 UTC order: M 512 is run here, from out/s384/pilot_D3.043350_M384.npz).
Same tools and options as the M 384 run (run_stage.sh: 8 threads, tol 1e-28, accept 1e-20, floor_ratio 0.1, floor_cut 10, floor_dz 1e-12,
it_max 8), plus `--replan` (mm5's flag for a seed whose stored plan is the M 384 one). Seed: mm5e's build_seed_tilt.py (exact resample,
selftest and `--mutate=1` first). Then tools/tails_pilot.py on the result, its control at ks 40. Output out/s512/. Cap: twice the central time.

## Basis
- mm5's D 3.04315 M 512 (I1231-mm5e, 10 threads, M5 Pro): start |F| 1.78e-6, 4 calls (2207, 2175, 2204, 2200 s), |F| after call 1 3.48e-12,
  replan 1512 -> 1384 steps, peak RSS 6.51 GB (dh610's M 384 3.19 GB: x2.04), Delta(512) - Delta(384) -9.044e-13, floor stop.
- Its per-call time was 0.87 of dh610's M 384 call (2.55 ks), not the x2.25 of the plain-chart Jacobian growth I used in the stage 1 estimate
  (18.6 ks per call). That estimate was wrong in the same way mm5's own prediction was: the tilted plan shrinks with the replan, and the
  M 384 -> 512 step cost grew little. It is replaced by this one.
- My M 384 here: 909 tilted steps, 8.3 s per step (7.5 ks per call, cpu 777 percent), peak RSS 3.08 GB, 3 calls, 22586 s.
- Plain M 320 -> 384 change at D 3.04335 is -9.636e-11, at D 3.04315 -1.008e-10 (ratio 0.956).

## Predictions
1. Replan: 909 -> about 830 tilted steps (mm5's ratio 1384/1512 = 0.915; range 760 to 909).
2. Start |F| of the seed: 2e-6 (5e-7 to 2e-5), as mm5's 1.78e-6 (same M 384 floor, same chart).
3. Calls: 4 (3 to 5). |F| after call 1: 3e-12 (1e-12 to 1e-9). No pivot collapse (line-search lam 1 in every call), 20 percent chance of one.
4. Wall per call: 8 ks (5.5 to 14 ks) at 8 threads: 830 steps x 8.3 s x 1.15 (a bigger Jacobian on an i7-7700's memory system; mm5's per-step
   ratio was 0.94 on a faster memory system). Whole run: seed 30 s + 4 calls = 32.5 ks (9.0 h; range 3 calls x 5.5 ks = 4.6 h to 5 calls x 14 ks = 19 h).
5. Cap: twice the central time = 65000 s (18.1 h). Memory kill at 16 GB as before.
6. Peak RSS: 6.3 GB (5 to 9; x2.04 of my 3.08 GB). cpu 700 to 800 percent.
7. Delta(512) - Delta(384): -8.7e-13 (-6e-13 to -1.3e-12). Basis: mm5's -9.044e-13 x 0.956. This is a change between resolution levels,
   not an error bar. Delta(384) here is 2.4332179889888022966582918131218386273683575214737.
8. Tails (D 3.04335 M 512): tail_c, tail_h below 1e-30 (as M 384: 3.3e-49, 1.8e-65); control ks 40 tail_h above 1e-12 (fires); |F| recomputed within a factor 2.

## Run notes (appended after the predictions, which stay as written)
- 02:09:24 UTC replan: 909 -> 1358 tilted steps (35 s). Prediction 1 (about 830, range 760 to 909) MISSED: the replan grew the plan by 1.49x
  where mm5's shrank it by 0.915 (1512 -> 1384). My M 384 plan (909, from the plain state's 7102 x-steps) was tighter than dh610's 1512, and the
  M 512 replan lands near mm5's 1384, so the M 384 step count was not the right base.
- Effect on prediction 4: 1358 steps x 8.3 s x 1.15 = 13 ks per call (range 9 to 20 ks), 4 calls = 52 ks (14.5 h), against the central 32.5 ks written
  above. The cap (65000 s, twice the written central) is then 1.25x the revised central: a fifth call or slow calls would hit it. The cap is
  t5's rule and stays; reported to t5 at 02:10 UTC.
- 02:10:24 start |F| inf (prediction 2 expected 2e-6): MISS, a control that fires on real data. The unit i1231d-s512 was stopped at 02:11 UTC
  (SIGTERM, no `end` line in out/s512_inf_start_stopped/run.log; its call 1 had run 30 s). Cause: the seed keeps the M 384 plan; the
  outer segments 13 to 19 (x from 0.4 to 0.975) have 27 to 88 steps, too coarse for M 512, and their residual (14336 of 45057 entries) is
  not finite. The seed's values are finite and the largest finite residual entry is 1.782e-6, mm5's 1.78e-6 to the digit. Planning every
  segment at the seed (Solver.plan, the call Chart.replan makes for the valley) gives 3272 steps in all (was 1897; valley 909 -> 1358,
  outer 27-88 -> 42-219) and a finite residual, max |F| 1.782e-06. mm5's D 3.04315 case did not hit it: dh610's plan had denser outer segments.
  Tool tools/replan_seed.py (exit 1 when the residual is not finite or |F| >= 1e-4), control `--mutate=1` keeps the stored plan: exit 1
  with 14336 non-finite entries; real run exit 0, desk/replan_seed_control.txt. New seed states/seed2_D3.043350_M512.npz,
  sha256 aaa017e30516bde0a9b4b9f8d9dfa427e0ddb7700e814ea0b267f28d64951a7b. pilot.py is unchanged; it gets --replan as before.
- Revised prediction 4: the call time follows the total steps, not the valley's. My M 384 call: 7.5 ks for 1897 steps = 4.0 s per step;
  at 3272 steps and x1.15 (x0.94 on mm5's ratio) a call is about 14 ks (10 to 20), 4 calls 56 ks (15.6 h). The cap 65000 s is then 1.16x
  the revised central: a fifth call would breach it. Peak RSS and Delta(512) - Delta(384) predictions stand; start |F| now 1.78e-6 (2e-6).
- 02:18 UTC t5: the cap is twice the new central, 112000 s, but only if it can be raised without restarting. The running unit's `timeout 65000`
  is in its own command and cannot be changed, so 65000 s stays (ends 20:21:29 UTC 11 Dec). If it is reached, resume from the run's last
  checkpoint (pilot_D3.043350_M512_ckpt.npz, same command) with the remaining 47000 s and say so.
- 02:20:27 state 0 on seed2: |F| 1.78e-06 (prediction 2e-6, range 5e-7 to 2e-5: hit; mm5's 1.78e-6), 1358 valley steps (replan changed nothing), Newton call 1 of at most 8 started 02:20:27.
- 08:19 UTC call 1 still running at 21.6 ks (cpu 780 percent, RSS 1.86 GB, load 8.1, nothing else on the machine): above the upper end of
  prediction 4's range (10 to 20 ks). Central 14 ks is already missed; a per-call time near 25 to 30 ks would put the 65000 s cap inside call 3.
- 09:29:08 UTC call 1 landed: |F| 1.78e-6 -> 3.28e-12 (prediction 3e-12, range 1e-12 to 1e-9: hit), lam 1, smallest pivot 4.27e-5, no collapse (as predicted),
  max|dz| 8.6e-3. Call wall 25.7 ks (wall_s 25838.6 minus the 117 s start row): MISS, 1.8x the central 14 ks and above its range (10 to 20 ks).
  cpu 780 percent (hit), pilot's peak RSS 3516 MB (sampler 3.38 GB): MISS, prediction 6.3 GB (5 to 9) was x2.04 of M 384; the 3.08 GB of M 384 was
  its peak and this call's is only 14 percent above it. Delta after call 1 2.4332179889886274633747128284312827755149160647400,
  Delta(call 1) - Delta(384) = -1.748e-13 (call 1 is not converged; the prediction -8.7e-13 is for the floor).
  Checkpoint pilot_D3.043350_M512_ckpt.npz written at 09:29. Call 2 started 09:29:08; at 25.7 ks it ends about 16:37 UTC, call 3 would end
  about 23:45 UTC, after the 65000 s cap (20:21:29 UTC): the cap would kill call 3 3.7 h in.
