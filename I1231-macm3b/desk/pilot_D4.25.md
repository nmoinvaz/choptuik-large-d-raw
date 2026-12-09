# Pilot: D 4.25 at M 96 alone (LANES 1, THREADS 6); written 2026-12-09 19:49 UTC, before the run

Start: I775-win/m64_D4.2500.npz (M 64; its change from M 48 is -5.173e-9, delta_dd_lowD.csv). Build: hp low-memory recipe (LTO off, 16 codegen units), the same bits as fat LTO (#600).

## Premise check
D 4.0 (hp/data/lowD_highM/lift_D4.jsonl, 6 threads, host not recorded; lifted from M 80) changed by 1.8e-9 for M 64 to 80, 1.3e-11 for 80 to 96, 9e-14 for 96 to 128, 2.8e-18 for 128 to 160 (t5).
D 4.0's change from M 48 to 64 is -2.575e-7; D 4.25's is -5.17e-9, 2.0e-2 of it; D 4.5 is 1.8e-2, D 4.75 1.2e-3 of it.

## Predictions (seconds per lift, wall, one lift of the ladder)
D 4.0's walls: M 96 65.8 s (from M 80), M 128 135 s (from 96), M 160 307 s (from 128), at 6 threads. macm3's own lifts of D 3.6-3.8 at 4 threads (I1231-macm3): M 128 from M 80 194-282 s, M 160 from 128 476-689 s, which is about 1.6-2.2x D 4.0's walls at 4 threads. The host of D 4.0's timings is not recorded, so this is a rough scale.
- M 96 from M 64 (a larger jump than D 4.0's 80 to 96): 100 s (60 to 250), THREADS 6, LANES 1.
- M 128 from 96: 200 s (120 to 400); M 160 from 128: 460 s (300 to 800), at THREADS 6. At LANES 2 THREADS 3 each lift is slower, by about 1.4x or less each, so two run in about 0.7x the time of one after the other.
- Peak RSS below 2 GB (D 4.0: 1.2 GB at M 96, 2.1 GB at M 128).

## Predicted M 96 change (Delta(M 96) - Delta(M 64)) at D 4.25
5e-11 in magnitude, range 1e-11 to 2e-10. This is below t5's range (1e-10 to 5e-9): scaling D 4.0's change from M 64 to 96 (about 1.8e-9) by D 4.25's 2.0e-2 ratio of the M 48 to 64 steps gives 3.6e-11. Sign negative (the M 64 value is above the converged one at every D listed). Not an error bar: an extrapolation from one D.
Predicted M 96 |F| at the end: below 1e-25 (the accept bar), tails as D 4.0 (tail_c 1e-49 at M 96).

## Build and tools (written 2026-12-09 19:59 UTC)
- hp build, main b99932915, low-memory recipe (LTO off, 16 codegen units), dependency crates cached: 500.85 s wall (build.log), largest process 8347090944 B (7.77 GiB), `hpkernel neon multidouble neon`.
- DISCREPANCY: `I1231-dh370/tools/lowd_lift.sh` on raw main does not use `lowD_dd.dname` (t5 said it does). Commit 22b96a7f3 put dname in; the next push of that folder (1a2158c55, "D 3.075 lifted") put the four-decimal rule back. `tools/test_lowd_lift_names.sh` run on my copy fails on D 3.06875 ("mutation did not apply"). `I1231-dh370b/tools/lowd_lift.sh` has dname (md5 b480c2ac5c8a13e75312bdf3a812eed3 against 10fe8d92d9b2df88a466171dcc9246a0 of the other copies). Not needed here: every D of this task has at most 4 decimals, where the two rules agree. I used the copy as ordered, unchanged.
- Pilot started 19:59 UTC by `run_pilot.sh` (list.txt holds the D 4.25 line with M 96 only; the full list is list_full.txt).

## Result (written 2026-12-09 20:00 UTC)
D 4.25 at M 96 did NOT converge: pass 1 (the resampled start on its own plan, 250 steps, tol1 1e-14), start |F| 1.1e-5, Newton call 1 of 14: no decrease along the f64-Jacobian step, none with the exact Jacobian, "no decrease along the Newton step, giving up", |F| 1.0645e-5 after 1 iteration, 73.2 s, rc 1, ladder ended by the script (19:58:44 to 19:59:58 UTC). Per t5's rule at |F| above 1e-20: no retry. State kept: states/lift1231_p1_D4.2500_M96_fail.npz; records out/lift_D4.25.log, out/lift_D4.25_points.jsonl (`failed: line search`).
- Seconds per lift and the M 96 change: not measured (no converged lift). Both predictions are untested.
- Prediction check: I predicted convergence (|F| below 1e-25 at the end); that failed.
- What differs from D 4.0's successful M 96 lift (read from the records, no run): the start's own meta, which the lift passes on unchanged, is kt 36, kc 60, ks 100 and 10 nodes (0.02 to 0.7) for all of m64_D4.25 and m64_D4.5, and D 4.0's lift ran at kc 80, ks 200 with 11 nodes (0.01 to 0.7). `lift` takes kt/kc/ks only from the start's meta (highm_check.py:624-628 and the `ns` namespace); it has no option for them. Hypothesis, not tested: kc 60, ks 100 are too coarse at M 96. A test would be a copy of the start with kc 80, ks 200 in its meta, which changes the input, so I did not run it.
- Nothing else ran. list.txt still holds the pilot's single line; list_full.txt has all six.
