# Order (j): the M 384 weak direction and Delta; tilted chart or M 384? Predictions, written 2026-12-11 04:20 UTC, before any run of this order.

Tool and settings as (f)-(i): `tools/weak_dir.py --w 8 --threads 14`, f64 LU of one newton_step, 24 iterations, exact |J x| in double-double. No Newton. Cap 90 min from 04:20 (05:50).

## 1. Delta, k profile, fields and nodes of v_1..v_4 at rn M 384 and nh M 384 seed (no new run: the stored `out/weak/*_X.npz`, `.json`)
States: rn D 3.0220 M 384 seed and converged (`rn_seed_D3.0220_M384`, `rn_conv_D3.0220_M384`), nh D 3.0140 M 384 seed (`seed_D3.0140_M384`; sigma_1 below the f64 floor 3e-15, so its x_j are a subspace of the floor, not a measurement).
The step comparison is at the rn seed (|F|_2 about 1e-6; at the converged state |F| is 1e-12 and dz is roundoff).
 a. |v_j[Delta]| (unit v_j) below 1e-6 for j = 1..4 at rn (75%); at the nh seed below 1e-6 (65%).
 b. The weight sits at k/M 0.9 .. 0.99 (band edge, harmonic k_max = M), in the centre block's odd field, with at most 5% elsewhere (65%); the node blocks carry under 20% of |v|^2 (65%).
 c. The first-order Delta change of the f64 step along span(v_1..v_4), sum_j (dz.x_j) x_j[Delta], is under 1% of the full step's dz[Delta] (65%); if dz.x_j is as large as |dz| (the (g) mismatch), the span's part is bounded by |dz.x_j| |x_j[Delta]| and I report both.
 d. Controls: the `--mutate` of the stored runs still fires; here an analysis control: the same sum with the vectors' rows permuted gives a different (random) number; random 8-span's Delta part reported.

## 2. 3.04315: tilted M 384 against M 512
States: M 384 = `I1231-mm5e/inputs/pilot_D3.043150_M384.npz` (dh610's tilted state, the seed of #1231 round 5; A 0.00145, kappa 5.5), M 512 = `I1231-mm5e/out/pilot_D3.043150_M512.npz` (converged, 4 calls, |F| 2.2e-28). Both the tilted chart (the chart's A, kappa are in the pilot meta). The plain-chart M 384 (`I1231-mm5/inputs/lowD343_D3.043150_M384.npz`) is the third point if time allows (it will not).
Both are converged states of the tilted chart that Newton took from 1e-6 to 1e-28 with lam 1 at every call: J there is not singular in dd.
 a. sigma_1 at the tilted M 384: 1e-9 .. 1e-6 (50%); at most 3e-15 (floor) 15%; 1e-12 .. 1e-9 25%.
 b. sigma_1 at the tilted M 512: lower than at M 384 (70%), 1e-12 .. 1e-8 (45%); at most 3e-15 (floor) 25%.
 c. If the collapse were the M 384 grid itself (a threshold in M independent of the state), sigma_1(384) and sigma_1(512) would both be at the floor; if the collapse comes from the tilted chart's h, hp at M 384 only, M 512 would not follow. I expect the former at 40%, the latter at 25%; neither (both well above 1e-12) 35%.
 d. weak vectors at the band-edge centre family (k/M 0.9 .. 0.99) at both (70%); a Delta amplitude below 1e-6 (70%).
 e. Wall: M 384 25 min (f64 step 14 .. 18 min), M 512 about 50 min (the dd Newton call at M 512 took 2.2 ks, the f64 step alone should be 35 min). The runs go in this order, M 384 then M 512, no run past 05:15 start.

## 3. build_seed_nh.py: where it lives (answered in the report, not predicted)
(written with the report) `build_seed_nh.py` is in no main checkout: the code repository has no file of that name; in the raw repository it is `I1153-mm5/tools/build_seed_nh.py` only. Its `trig` is a copy of the loop in `I1153-macm3/desk/build_seed_rn.py` and `I1153-dh610/rn384/build_seed_rn.py` (`for k in range(-(m // 2) + 1, m // 2): h[k % mn] = g[k % m]`), which has the same aliasing for a cut to mn < m and is unaffected for the up-sampling (320 -> 384) those files do.

## Results (05:10 UTC) against the predictions
| # | prediction | result |
|---|---|---|
| 1a | |v_j[Delta]| below 1e-6, rn 75%, nh 65% | right: rn seed 2e-9, 7e-10, 3e-9, 6e-10; rn converged 2e-13 .. 8e-15; nh seed 6e-11 .. 4e-12 |
| 1b | weight at k/M 0.9 .. 0.99 in the centre odd field, at most 20% in nodes (65%) | right for the centre odd field (0.9999999) and nodes (1.3e-7); rn v1, v2 73% above 0.9375 M; but the nh seed's v2..v4 sit at k/M 0.75 .. 0.9 (v4: 50% at 0.75 .. 0.875) |
| 1c | span part of the step's Delta change under 1% of the full (65%) | wrong by a little: 1.17% at the rn seed (1.5e-11 against -1.3e-9); at the nh seed 85%, but that step is not a step (|dz| 6.3e4, sigma at the floor) |
| 1d | the control fires | right: random vectors give Delta 4e-4 .. 3e-3, nodes 95% |
| 2a | tilted M 384 sigma_1 1e-9 .. 1e-6 (50%) | right: 5.1e-7 |
| 2b | M 512 lower than M 384 (70%); 1e-12 .. 1e-8 (45%); floor (25%) | lower: right, 1.75e-7; the range and the floor: wrong |
| 2c | the collapse is the M 384 grid itself (40%); the tilted chart at M 384 (25%); neither, both well above 1e-12 (35%) | the third: right |
| 2d | band-edge centre family at both, Delta below 1e-6 | right: k/M 0.94 .. 1; Delta 2e-14 (M 384), 2e-16 (M 512) |
| 2e | wall M 384 25 min, M 512 about 50 min | 14.4 min (f64 step 687 s) and 32.8 min (f64 step 1620 s): both shorter |
Prediction 2c's alternatives were poorly specified: the rn and nh M 384 states use designed charts (meta `h`, `hp`, `design`), the 3.04315 states the fixed tilt (A 0.00145, kappa 5.5, no `h`, `hp`); I wrote "tilted chart" for both.
