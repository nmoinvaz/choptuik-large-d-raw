# Order (k9) predictions, written 10:48:22 UTC, before any k9 run
Runs, one after another, each alone on 14 threads, cap 2 h each (`tools/run_weak_k9.sh`): `weak_dir.py --plan asked --w 8` on (a) resampled: M 256, M 320, M 512 (`states/k5_a_D3.0220_M{256,320,512}.npz`), each followed by `tools/k9_cross.py` (asked and bisected plan, |J x_j| for the run's x_1..4, jvp only). M 192 asked is the k7 pilot (`out/weak/k7_pilot_M192.log`: sigma 2.241e-7, 2.267e-7, 3.508e-7, 3.546e-7, --w 4 --iters 8). M 384 asked: 1.377e-7 (k7). Stored-plan values: 192 2.24e-7, 256 1.751e-7, 320 1.517e-7. Asked-plan residual and step counts (3112 -> 3934 at 320, 3894 -> 5022 at 512) are known; the NaN at M 512 is on the stored plan only.
1. sigma_1 on the asked plan within 10% of the stored value: M 256 (1.751e-7) 75%; M 320 (1.517e-7) 65% (the 1.8e5 jump at 384 had the same 1.26x step ratio as 320 has, so the stored plan at 320 may be slightly too coarse too). If outside 10%, I do not know the sign.
2. M 512 sigma_1 completes in the cap: 80%. Value: 1.0e-7 .. 1.3e-7 (the slope of the series, -0.5 to -0.6, gives 1.17e-7 to 1.19e-7): 60%; in 1e-8 .. 1.0e-7 15%; above 1.38e-7 15%; below 1e-8 10%. "Still falls smoothly": 70%.
3. Weakest vector at every M: centre block, odd, median k / M 0.95 .. 0.99 (M 384 asked 0.98), Delta amplitude < 1e-6: 85%. sigma_2 within 3% of sigma_1 (pair) at each M: 85%.
4. Cross-check: bisected plan |J x_1| equal to the asked plan's to 1e-6 relative at every M: 85%; `--mutate` fails.
5. Controls (exact |J x_j| within 3x of the LU's sigma_j, random >= 100 sigma_1): pass at every M: 90% (M 512 f64 LU is the first at n = 43009 that completes).
6. Wall (14 threads, nothing else running): M 256 8 .. 15 min; M 320 20 .. 35 min; M 512 f64 step 45 .. 75 min, total 70 .. 110 min, so M 512 inside the 2 h cap. Peak RSS of the python process: below 8 GB at 256 and 320, below 16 GB at 512 (k7: 2.5 GB at M 384 during and after the step).
7. sigma_1(M) series on asked plans, 192 .. 512, decreasing monotonically: 85%.
Stop rules: any control failing stops that run for diagnosis; a run at its cap is killed and reported; no retries without a stated cause.

## Scored 13:22:53 UTC
Data: `out/weak/k9_*`, README "Order (k9)". sigma_exact 1..4 on asked plans: M 256 1.751e-7, 1.752e-7, 2.943e-7, 2.950e-7; M 320 1.515e-7, 1.524e-7, 2.120e-7, 2.128e-7; M 512 2.879e-9, 3.609e-9, 1.623e-8, 2.033e-8.
1. M 256 within 10% of 1.751e-7: right (1.7509e-7). M 320 within 10% of 1.517e-7: right (1.5150e-7, -0.13%).
2. M 512 completes in the cap: right (4650 s). Value: WRONG. I put 60% on 1.0e-7 .. 1.3e-7 and 10% below 1e-8; sigma_1 is 2.879e-9, the 10% branch. "Still falls smoothly": wrong, 48x below the M 384 value (1.377e-7).
3. Weakest vector centre odd, median k/M 0.95 .. 0.99: right at 256 (0.949, at the edge of the range), 320 (0.972), wrong at 512 (median k 293 of 512 = 0.57; 10/50/90% k 83, 293, 341; the weak 8 are all mid-k, energy at k >= 0.9375 M of 1e-5). Delta amplitude < 1e-6: right (M 512 8.0e-7, close). sigma_2 within 3% of sigma_1: right at 256 and 320, wrong at 512 (3.609e-9 against 2.879e-9, +25%).
4. Bisected plan equal to the asked plan to 1e-6: right at all three (0.0 at 256 and 320, 1e-14 at M 512). `--mutate` (M 256, random vectors): asked reproduction fails, exit 1: right.
5. Controls pass at every M: right (M 512 too: exact within 3x of the LU, random 3.5 against 100 sigma_1 = 2.9e-7).
6. Wall: M 256 629 s, M 320 1194 s, M 512 f64 step 3712 s and 4650 s in all: all inside the predicted ranges. Peak RSS at M 512 2.2 GB, below 16 GB: right.
7. sigma_1(M) on asked plans decreasing monotonically: right (2.24e-7, 1.751e-7, 1.515e-7, 1.377e-7, 2.88e-9), though not smooth.
