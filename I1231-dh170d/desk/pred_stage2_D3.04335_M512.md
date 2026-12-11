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
