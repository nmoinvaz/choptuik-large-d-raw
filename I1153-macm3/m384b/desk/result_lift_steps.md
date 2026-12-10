# desk/result_lift_steps: per-block residual at each step of the lift (#1153, t5 06:20 UTC; 2026-12-10 06:42 UTC)

Residual only (jac_diag --blocks_only, 2 threads, A 1.45e-3), no solve. Sources: I1153-dh610/m317/D3.016/m317_D3.0160_M320.npz and I1153-dh610/march/mq_D3.0280_M320.npz. Predictions: desk/predict_lift_steps.md (with two addenda). Scripts: run_lift_steps.sh; outputs lift3016/, lift3028/, lift3016m352/ (failed: not a kernel size), lift3016m512/, blk320_3016/, blk3018/, diag3016/.

| D | step | total |F| | centre block | worst block (index) |
|---|---|---|---|---|
| 3.016 | S1 source, M 320 | 7.7e-21 | 7.7e-21 | 0 centre |
| 3.016 | S2 identity 320 -> 320 | 2.7e-13 | 1.1e-16 | 21 phase row (2.7e-13) |
| 3.016 | S3 seed M 384, source plan (as made) | 2.58 | 2.58 | 0 centre |
| 3.016 | S4 as S3, every segment replanned at M 384 | 2.58 | 2.58 | 0 centre |
| 3.016 | S3 at M 512, source plan | nan | 13.7 | outer blocks 13 and up nan (source plan at M 512) |
| 3.018 | S3 seed M 384 | 1.1e-3 | 1.1e-3 | 0 centre |
| 3.020 | S3 seed M 384 (diag3020) | 5.4e-4 | 7.1e-5 | 5 (node 4 to 5) |
| 3.028 | S1 source, M 320 | 1.4e-15 | 9.6e-18 | 6 (node 5 to 6) |
| 3.028 | S2 identity 320 -> 320 | 2.0e-13 | 1.1e-16 | 21 phase row |
| 3.028 | S3 seed M 384 | 1.25e-4 | 1.2e-5 | 5 (node 4 to 5) |

Findings.
1. The resample call is not the cause: the identity gives 1e-16 in the centre block and 2.7e-13 in the phase row at both D (the exact resample drops the double-double low words of z, so the bits are the f64 roundings of the source, not 1e-20 as I predicted; no jump).
2. The plan is not the cause: replanning every segment at M 384 (valley 1619 -> 2421 steps) leaves the centre block at 2.582 to four digits. The lift keeps the source's plan (build_seed_rn.py changes nothing but z, h, hp, M).
3. The jump appears with the change of M 320 -> 384: centre 2.58 at 3.016 (7.7e-21 at M 320), and it grows with M, 13.7 at M 512. Its place is the same at M 384: field a, theta index 18, k 63 (at 3.018 too). At M 512: a at theta index 21, k 0, share k<=8 0.36 (a different place). The centre residual also grows as D falls: 1.2e-5 (3.028), 7.1e-5 (3.020), 1.1e-3 (3.018), 2.58 (3.016).
4. I do not have the cause. My alias story (the M 320 solution's quadratic terms alias on its own grid; the exact resample onto a finer grid removes the aliasing and shows the residual) predicts saturation with M above the product bandwidth; the M 512 value (5x the M 384 one) does not fit saturation, so it is not supported (prediction: within a factor 3 of 2.58, 60 percent: miss). Not tested: where the centre block's equations use M (a division by a Fourier-weighted quantity, a k-dependent factor, or a regularity condition at the axis, hp/src/model.rs).
5. M 352 is not a kernel size (M must be one of 8 ... 320, 384, 512), so the follow-on ran at M 512. At M 512 the outer node blocks (13 to 19) are nan on the source's plan (the integration with M 320's steps is unstable at M 512), so the total |F| there is nan; the centre block is finite.
6. A check in build_seed_rn.py's trig() overwrites harmonics when it downsamples from m larger than mn by 2x the band (512 -> 320): its round-trip assertion fails at 512 (1.2e-8), upsampled h, hp and z are untouched. desk/build_seed_rn_minrange.py limits the loop to min(m, mn); the 384 seed it makes is bit for bit the old one (z and h compared), and the 512 round trip is then 1e-18.
