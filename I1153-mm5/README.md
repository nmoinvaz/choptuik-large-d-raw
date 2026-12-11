# I1153-mm5: round 6, M 384 on the half-node chart at D 3.0140, 3.0135, 3.0130 (does the local exponent L near D 3 depend on M?)

Machine: macmini-m5-pro (Apple M5 Pro, 18 cores, arm64), host nathans-mini.lan. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1153 (order from t5, 2026-12-10 21:13 UTC; results also go to #1231's thread by t5's choice only if asked).

Code: main 8e42ee38a in worktree `~/Source/choptuik-i1231r5` (venv and hp kernel built 2026-12-10 18:18 to 18:42 UTC).

- `inputs/`: dh610's converged, replanned M 320 states (I1153-dh610/nh/D*/nh3*r_D*_M320.npz, copied and cmp'd against git show),
  and the three recorded runs `floor_cut_check.py` reads (`dh610_records/`)
- `tools/`: `build_seed_nh.py` (seed with selftest), `run_nh.sh` (one solve), `memguard.sh` (20 GB guard, samples RSS)
- `desk/`: predictions, `floor_cut_check.txt`, `seed_selftest.txt`
- `states/`: the M 384 seeds; `out/D<D>/`: each point's pilot log, json, jsonl, converged state

## Result so far (2026-12-10 23:00 UTC)
Both M 384 solves ended in their first Newton call with `no step: line search` (the f64 Jacobian step and the dd4-Jacobian retry found no decrease, 10 halvings),
Delta unchanged: D 3.0140 at 22:57:23 (6059 s, peak RSS 4.34 GB, |F| 2.05e-3), D 3.0135 at 22:59:31 (6187 s, 4.27 GB, 2.41e-3). No M 384 value exists.
Predictions in `desk/pred_D3.0140_D3.0135_M384.md` missed on start |F| (1e6), wall per call (3.8x), steps (2223 and 2345 against 1900) and peak RSS (4.3 against 3.4 GB).
`desk/diag_M320_input.txt`: my chart reproduces dh610's M 320 |F| (4.1e-28). `desk/diag_seed_D3.0140_M384.txt`: the seed's residual is 2e-3 in block 6 (the valley segment) and
its largest component is at Fourier modes q 158 to 163 of the 768-point grid, the M 320 band edge (160). The kernel takes M in {8, ..., 256, 320, 384, 512} only, so no M 352.

## Order (d): band-edge content of the M 320 states (2026-12-10 23:07 UTC; no Newton)

Predictions: `desk/pred_spectra.md` (written 23:03 UTC, before any spectrum). Tools: `tools/band_tail.py` (selftest and `--mutate` in
`desk/band_tail_selftest.txt`: ok, and exit 1), `tools/calibrate.py` (its `--control` permutes D and the spread of c goes from 3% to 131%:
`desk/calibrate*.txt`), `tools/project_L.py`, `desk/exponent_scan.txt`. Inputs: `inputs/spectra/` (14 states, 6 json). Output:
`desk/band_tail_all.json`, `desk/band_tail_valley.txt`, `desk/project_L.txt`.

Convention: harmonic k of the 2M-point parity extension (the transform of `resample_z`), band edge k = M. The window is k in [0.9375 M, M] =
[300, 320] at M 320. My 22:59 hc called the M-point rfft indices of `diag_seed.py` "q of the 768-point grid": that label was wrong.
T = largest amplitude in the window over the valley's two nodes (absolute, amplitudes of z as stored), R = T / (largest mode of the same blocks).
alpha = e-folds per harmonic over [M/2, 300] of the 8-harmonic running maximum.

| state | D | T | R | alpha | Delta(384) - Delta(320) | c = dDelta / T^2 |
|---|---|---|---|---|---|---|
| rn M 320 | 3.022 | 1.466e-5 | 1.71e-6 | 0.0061 | -2.735e-8 | 127.2 |
| rn M 320 | 3.024 | 1.064e-5 | 1.28e-6 | 0.0074 | -1.380e-8 | 121.9 |
| rn M 320 | 3.026 | 7.83e-6 | 9.65e-7 | 0.0088 | -7.26e-9 | 118.5 |
| rn M 320 | 3.028 | 5.78e-6 | 7.31e-7 | 0.0103 | -3.97e-9 | 119.1 |
| nh M 320 | 3.0150 | 5.31e-5 | 5.37e-6 | 0.0037 | projected -3.4e-7 | |
| nh M 320 | 3.0145 | 5.94e-5 | 5.93e-6 | 0.0038 | projected -4.3e-7 | |
| nh M 320 | 3.0140 | 6.60e-5 | 6.51e-6 | 0.0036 | projected -5.3e-7 | |
| nh M 320 | 3.0135 | 7.34e-5 | 7.14e-6 | 0.0035 | projected -6.5e-7 | |
| nh M 320 | 3.0130 | 8.21e-5 | 7.87e-6 | 0.0036 | projected -8.2e-7 | |
| nh M 320 | 3.0125 | 9.27e-5 | 8.76e-6 | 0.0034 | projected -1.05e-6 | |

Findings:
- Predictions missed: R at nh 3.0140 is 6.5e-6 (predicted 1e-3, range 1e-5 to 3e-2), alpha 0.0036 (predicted 0.023). The tail does grow toward
  3.0125, by 1.75x in T and 1.63x in R from 3.0150 (predicted 5x, range 2 to 30).
- dDelta = -c T^2 with c = 121.6, spread 3.3% over the four rn pairs, leave-one-out error of the predicted dDelta at most 6%; free
  exponent against T 2.07. The controls: the permuted-D control gives c spread 131%.
- The M 384 states' own content in [300, 320] is 1/5 and 1/3 of the M 320's (node 6, components 1 and 2) and about the same at node 5, and
  its amplitude is also lower below k = 300 at node 6: M 384 is not M 320 plus harmonics above 320.
- Projection to the nh march is an ESTIMATE, not a bound: it assumes the rn law holds on the half-node chart and extends T by a factor 4 to 6
  past the calibrated range (5.8e-6 to 1.5e-5 against 5.3e-5 to 9.3e-5). `desk/exponent_scan.txt`: g = 1.5 to 2.5 changes dDelta(3.0140) by
  2e-7 to 1.4e-6 and the largest dL by 7e-7 to 1.1e-5. The projected dL (c = 121.6) is +1.2e-6 to +2.8e-6 at the five midpoints, 1.3e-5 to
  3.1e-5 relative, against the march's L = 0.089 to 0.096. The M 320 L reproduced here from the Delta column: 0.0924094 at 3.01375 and
  0.0906247 at 3.01325, equal to t5's.
- Discrepancy: the same seed residual scales alike (|F| of the M 320 state at M 384: rn 3.022 3.6e-4 = 24 T; nh 3.0140 2.0e-3 = 31 T), yet the
  rn pair reached |F| 2e-13 (call count not recorded in the csv) while the nh Newton calls found no descent. The tail does not by itself
  tell why the nh step has no descent direction. Not resolved here.
- Stated err of the march rows: the json files carry F (final |F|: 2.4e-29 at 3.0145 to 1.8e-27 at 3.0130), the csv spread (an estimator range
  between runs of one point) is 8.6e-31 at 3.0145 and 3.4e-28 at 3.0150 and is not in the local data for the others. Both are smaller than
  the projected truncation, which is 1e-7 to 1e-6, by 20 to 24 orders: they bound nothing about M.

## Order (e): is a held block the cause of the failed M 384 line search? (2026-12-10 23:08 to 23:57 UTC; no Newton loop)

Predictions `desk/pred_hold.md` (23:09, before any computation): no, nothing is held. Tool `tools/descent_check.py` (launch `tools/run_descent.sh`), results
`out/descent/{nh3140_run1,rn3022}.{json,log}`, `rn3022_dz.npz`. The f64 step is the pilot's (`newton_step(..., "f64")`, replanned chart), J dz is the exact double-double
`Solver.jvp`; its control (the reversed step must flip the slope) passes in both. Wall 1294 s and 1573 s, one lane of 16 threads.

(1) Held unknowns: none. The metas of all four states (nh and rn, M 320 and M 384) read `kfreeze` None, `match_node` None, and `kfreeze` is the only hold in the kernel
(`Ctx::freeze`: pins p1 harmonics above kfreeze, drops the matching of p's harmonics at the horizon block). Every one of the 4 (K + 1) M + 1 unknowns is free
(nh 33793, rn 32257). I found no `HOLD` or `H0` in `hp/` or `notes/`: a mechanism named so in another branch I could not test.

| | nh D 3.0140, M 384 seed | rn D 3.022, M 384 seed (control) |
|---|---|---|
| held rows / unknowns: max, 2-norm | empty set | empty set |
| free rows: F max, 2-norm | 2.047e-3, 1.0001e-2 | 3.575e-4, 1.678e-3 |
| horizon block rows: F max, 2-norm | 1.8e-7, 1.4e-6 | 5.4e-8, 4.1e-7 |
| slope F.J dz / |F|^2, all unknowns free (= with the held block: it is empty) | -1.00000 | -1.00000 |
| \|F + J dz\|/\|F\| (max) | 2.7e-8 | 4.4e-10 |
| smallest, largest pivot of the f64 LU | 5.9e-11, 24 | 3.9e-5, 21 |
| \|dz\|_2 | 6.29e4 | 6.35 |
| slope share by row block | seg 6 -0.700, seg 7 -0.168, seg 5 -0.069, others -0.06 (all negative) | seg 5 -0.664, seg 6 -0.227, others -0.11 (all negative) |
| \|dz\|_2 by unknowns: centre / valley nodes / other nodes / horizon / Delta | 6.29e4 / 18.1 / 14.3 / 0.90 / 2.7e-6 | 6.35 / 3.9e-3 / 5.2e-3 / 1.0e-3 / 1.3e-9 |
| slope share by unknowns, same order | -0.026 / +4.33 / -5.30 / +0.0003 / 0 | +0.0002 / -0.087 / -0.914 / 0 / 0 |
| \|F(z + lam dz)\|_2 at lam 1 (linear model) | NaN (1.8e-10) | 1.19e-6 (4.5e-13) |
| lam 1/16 | NaN (9.4e-3) | 1.5735e-3 (= model to 7 digits) |
| lam 1/1024 (step length 61 at nh, 6e-3 at rn) | 0.757 (model 9.99e-3) | 1.67677e-3 (= model) |
| lam 2^-14 ... 2^-26 | run 2, below | all equal the model to 7 digits |

Result: the hypothesis is rejected, and so is the premise that the direction does not descend. The f64 step is a descent direction to first order at both states
(slope -1.00000: J dz = -F to 1e-8, the Jacobian solve is accurate). At nh its length is 6.3e4, 6e6 times |F|, in the centre data (6.29e4 of the 6.29e4), against 6.3
at rn (3.8e3 times |F|). Its smallest pivot is 5.9e-11: J is nearly singular along a centre-data direction that F has a component on, and the step fills it. Nonlinearity then
limits lam to far below the line search's floor: at lam 1/1024 the measured |F| is 75 times |F| (the model says 0.999 |F|). Predictions missed: slope (I said -0.01 to +0.5 at nh)
and |F + J dz|/|F| (0.5 to 2); right: rn slope, no held unknowns, and the horizon rows' small F.
Not a held row set, but a weakly determined centre direction: `hpkernel.driver.weak_subspace` and `jac_diag.py`'s weak directions are the tools to name it.

## Order (f): the weak directions of J at the M 384 seed and at dh610's M 320 state, D 3.0140 (2026-12-11 00:00 to 00:58 UTC; no Newton loop)

Predictions `desk/pred_weak.md` (00:01, before any computation). Tool `tools/weak_dir.py` (`hpkernel.driver.weak_subspace` with w 8, 24 iterations, on the f64 LU of one `newton_step`;
Rayleigh-Ritz; this worktree's main 8e42ee38a, not the multisolver-hosted copy), `tools/weak_cross.py` (overlap after cutting M 384 vectors to M 320), launch `tools/run_weak.sh`.
Results `out/weak/*.{json,log}`, vectors `*_X.npz`. Also in `out/descent/`: run 2 of order (e), `nh3140.{json,log}`, `nh3140_dz.npz` (the step, saved this time).

Order (e) run 2 (same step, 1429 s, bit-for-bit the same |dz|, pivots): measured |F(z + lam dz)|_2 at lam 1/1024 0.757 (model 9.991e-3), at 2^-14 1.000025e-2 (model 1.000022e-2),
at 2^-18 and below equal to the model. So the linear model holds from lam about 2^-14 (step length 3.8) down, not only below 1e-8 as my 23:58 estimate said: that estimate was wrong.
A line search reaching 2^-14 (14 halvings; the points between 2^-10 and 2^-14 were not measured) would see the model hold, for a decrease of about 6e-5 of |F|.

| | M 192 (resampled M 320 state, scratch) | M 320 (dh610, converged) | M 384 (seed, nh 3.0140) |
|---|---|---|---|
| f64 pivots, smallest | 3.2e-5 | 2.6e-5 | 5.9e-11 |
| sigma_j, LU inverse iteration, j = 1..4 | 8.2e-7, 9.0e-7, 1.0e-6, 1.4e-6 | 6.0e-7, 6.0e-7, 7.8e-7, 7.9e-7 | 6.9e-21, 2.0e-20, 4.1e-20, 6.0e-20 (j = 7, 8: 8.8e-18, 9.0e-18) |
| sigma_j, exact \|J x_j\| (double-double jvp), j = 1..4 | same to 4 digits | same to 4 digits | 2.8e-15, 3.2e-15, 3.0e-15, 2.8e-15 (all 8 in 2.1e-15 .. 3.3e-15) |
| where x_j lives | centre block, odd field, 100%; k = 175 .. 189 of M 192 | same; k = 295 .. 315 of M 320 (x_4: k 29 .. 139, Delta comp 6e-6) | same; k = 313 .. 381 of M 384; Delta comp below 7e-11 |
| \|F\|_2, \|dz\|_2 | 7.5e-2, 2.5e2 | 4.1e-28, 3.2e-25 | 1.0e-2, 6.3e4 |
| share of \|dz\|^2 in span of the 8 | 0.004 (4 vectors) | 0.29 | 1.000000 (first 4: 0.78) |
| F.u_j / \|F\| (u_j = J x_j / \|J x_j\|), |j| 1..4 | 1e-4 .. 1.5e-4 | 5e-6 .. 2e-4 (F is 4e-28) | 0.002 .. 0.005 = 1/sqrt(n) of a random vector (0.0054): carries no information |
| dz.x_j against -F.u_j / sigma_exact | agree to 1% | agree to 1% | 4.6e4 against 8e9: do not agree (below) |
| controls | (a) ok, (b) ok, mutation (a, b) FAIL as it must | (a) ok, (b) ok | (b) ok, (a) FAIL |

Reading:
- The weak family is centre data (the two centre blocks, only the odd field; all 100%) at harmonics near the band edge, at all three M, with no Delta part. At M 192 and M 320 its sigma
  is 6e-7 to 1.4e-6, the same at both. At M 384 eight directions of it have sigma at or below 3e-15, which is the f64 floor: x_j is stored to 1e-16, and 24 * 1e-16 = 2.4e-15 is
  the error J x_j picks up from that alone. The measured 2.1e-15 .. 3.3e-15 is an upper bound on the exact sigma, and the LU's 7e-21 .. 9e-18 is below what f64 resolves (a number, not a measurement).
  How many such directions there are I do not know: all 8 asked for are in it.
- The f64 step lies entirely (1.000000) in those 8 directions, with components 4.6e4, -2.7e4, ..., so its size is set by rounding, not by F: the formula -F.u_j / sigma gives 1e10, not 4.6e4.
  F.u_j is also at the random level (u_j is the image of a vector at the rounding floor, so it is set by rounding). The overlap of F with the weak directions is not measurable at M 384 with this tool.
  At M 192 and M 320 it is: F.u / |F| 1e-4 (M 192), 5e-6 .. 2e-4 (M 320), against 0.0077 and 0.0060 for a random unit vector: F is nearly orthogonal to the weak left vectors there.
- The same family at M 320 and M 384: the M 384 vectors cut to harmonics below 320 keep 23 to 50% of their norm, and 39 to 67% of the cut vector's squared norm lies in the M 320 span of 8
  (a random 8-dimensional subspace of 28161: 3e-4). Overlaps with single M 320 vectors reach 0.53 (a cluster of sigma 6e-7 .. 1.1e-6, so single vectors mean little).
  Control: embedding the M 320 vectors in M 384 and cutting back returns them to 1.6e-16; with one harmonic shifted it fails (1.8).
- Discrepancy, not resolved: sigma at M 192 and M 320 is the same (about 1e-6), and at M 384 it is below 3e-15. The weak vectors at M 384 sit at k 313 .. 381, and the M 320 ones at 295 .. 315, so a
  sharp drop of sigma with k alone is possible but I have not tested it; the other candidate is the seed (M 320 content only, nothing above k = 320, then resampled) rather than M. The rn pair's M 384
  seed (pivot 3.9e-5) was not run through weak_dir.py; its smallest pivot is not a proxy for sigma (nh: pivot 5.9e-11, sigma at most 3e-15).

Predictions scored (`desk/pred_weak.md`):

| # | prediction | result |
|---|---|---|
| 1 | centre >= 99%, harmonics >= 0.9 M, no Delta | centre 100%, Delta below 7e-11 right; harmonics only partly: 10% / 50% / 90% quantiles at k 323 / 363 / 379 (0.84 .. 0.99 M), 20 .. 60% of the energy above 0.9375 M |
| 2 | sigma_1(384) 1e-11 .. 3e-10 | wrong: 7e-21 (LU) and 2.8e-15 (exact, a bound), 4 to 10 orders lower |
| 3 | step in the span of 4, x_1 alone >= 0.9 | wrong for 4 (0.78) and for x_1 alone (0.53); right for the 8 (1.000000) |
| 4 | F overlap 3e-4 .. 3e-3 | at the random level 0.002 .. 0.005; uninformative |
| 5 | M 320: same kind, sigma_1 larger by 50 (10 .. 1000), overlap below 0.3 | same kind: right; ratio at least 2e8: wrong; overlap with single vectors 0.05 .. 0.53, subspace share 0.39 .. 0.67: wrong |
| 6 | controls | (a), (b) pass at M 192 and M 320, mutation fails; the dense-SVD control was dropped (the nh chart's h, hp fail set_tilt below M 192); (a) fails at M 384 for the reason above |

## Order (g): the weak directions of J at the rn M 384 seed and at dh610's converged rn M 384 state, D 3.022 (2026-12-11 01:00 to 01:50 UTC; no Newton loop)

Predictions `desk/pred_weak_rn.md` (01:00, before any run). Runs: `tools/run_weak_rn.sh` (A then B, w 8, 24 iterations, 14 threads), results `out/weak/rn_{seed,conv}_D3.0220_M384.{json,log}`,
vectors `*_X.npz`; `tools/weak_same.py` (shares of A's vectors in B's span; `out/weak/same_seed_conv.txt`, with its row-permutation control).
A = `states/seed_rn_D3.0220_M384.npz` (M 320 state of D 3.022 resampled, empty above k = 320; |F|_2 1.68e-3). B = `inputs/spectra/rn384_D3.0220_M384.npz`
(dh610's converged state, raw I1153-dh610/rn384, aff3e979; |F|_2 9.9e-13). Both K 20, same chart. No converged nh M 384 state exists.

| | A: rn seed | B: rn converged | nh seed, D 3.0140 (order (f)) | nh M 320, D 3.0140 (order (f)) |
|---|---|---|---|---|
| smallest f64 pivot | 3.9e-5 | 3.9e-5 | 5.9e-11 | 2.6e-5 |
| sigma_j exact \|J x_j\|, j = 1..8 | 8.32e-13, 8.32e-13, 5.14e-11, 5.15e-11, 6.14e-10, 6.15e-10, 4.75e-9, 4.78e-9 | 8.33e-13, 8.25e-13, 5.11e-11, 5.13e-11, 6.10e-10, 6.13e-10, 4.72e-9, 4.75e-9 | 2.1e-15 .. 3.3e-15 (the f64 floor) | 6.0e-7 .. 1.1e-6 |
| sigma_j, LU, j = 1, 2 | 7.80e-13, 7.84e-13 | 7.71e-13, 7.78e-13 | 7e-21, 2e-20 | same as exact |
| where | centre block, odd field, 100%; k 313 .. 381; Delta comp below 4e-9 | same | same | same, k 295 .. 315 |
| control (a) LU against exact within 3x / (b) random \|J r\| = 2.1 against 100 sigma_1 = 8.3e-11 | ok / ok | ok / ok | FAIL / ok | ok / ok |
| span of the 8 in \|dz\|^2 | 3e-6 | 0.98 | 1.000000 | 0.29 |
| wall | 1611 s | 1337 s | 1488 s | 726 s |

- A and B have the same weak subspace: the share of each A vector inside B's 8-dim span is 0.9988 .. 0.9998 (a random unit vector: 1.5e-4; B's rows permuted: 0.0000, as the control requires),
  and the sigma agree to 1% (the pairs are degenerate, so single vectors mix: diagonal overlaps 0.49 .. 0.97). Seed construction (the empty band above k = 320, F of 1.7e-3 against 1e-12) changes
  nothing at the 1% level. J at these directions is a property of the operator at M 384 on this chart, not of the state.
- The sigma are not null: 8.3e-13 is 270 times the f64 floor of 3e-15 (control (a) passes). They are 6 orders below nh's M 192 and M 320 (6e-7 .. 1e-6; rn at M 320 or M 192 not measured: the smallest pivots 2.6e-5 and
  3.9e-5 are no proxy, as 5.9e-11 was not at nh). The nh seed's eight directions are at least 270 times weaker still than rn's lowest (bound by the floor).
- The identity dz.x_j = -F.u_j / sigma_j that held to 1% at M 192 and M 320 does not hold here: A: dz.x_1 = 0.002, prediction -1.1e5; B: -1.3e-7 against -4.8e-5. Unexplained. The f64 step
  satisfies J dz = -F to 5e-5 of |F| (printed as 0.0000 in order (e)), so it is not exact in these directions. Not pursued.
- A's f64 step has 3e-6 of its squared length in the 8 and its length is 6.3: for rn the weak directions are not what sets the step. For B the f64 step (2.6e-7) lies 98% in them, from F at its floor.

Predictions scored (`desk/pred_weak_rn.md`):
| # | prediction | result |
|---|---|---|
| 1 | A sigma_1 3e-7 .. 3e-6 (80%), null 10% | wrong: 8.3e-13, neither the range nor null |
| 2 | B sigma_1 3e-7 .. 3e-6 (75%), B resembles A | wrong in size (8.3e-13); right that B = A (1%) |
| 3 | LU = exact within 3x; F.u at or below the random level | right (LU 6% below exact); F.u/|F| 5.6e-5 and 1.6e-5 for the first two at A: 100 times below random |
| 4 | controls | (a), (b) pass at A and B; the overlap control fails when it should |
Outcome table: no row covered "both weak but not null and equal"; the nearest, "null / null, M 384 itself", is right in kind (state-independent, M-driven) and wrong in size (not at the floor).

## Order (h): sigma of J at M 320 on rn and along the nh D ladder (2026-12-11 01:52 to 02:56 UTC; no Newton loop)

Predictions `desk/pred_weak_h.md` (01:52, before any run). Runs `tools/run_weak_h.sh` (w 8, 24 iterations, 14 threads, sequential), results `out/weak/{rn_mq_D3.0220,nh3125r,nh3120r,nh3130r,nh3115s}_M320.{json,log}`;
nh 3.0140 is order (f)'s `nh3140r_M320`. Inputs `inputs/nh/` (sha1 in `SHA1S.txt`; dh610's replanned `r` states, raw I1153-dh610/nh/D*), `inputs/spectra/mq_D3.0220_M320.npz`.
D 3.0115 has not converged on dh610, so its row is dh610's predicted state `nh3115s` (|F|_2 6.8e-2): not a solution. Order (g) found sigma state-independent to 1%, so it probes J there.
sigma = exact |J x_j| (double-double jvp); the LU's agrees to 4 digits at every state; controls (a), (b) pass at all six.

| state | D | sigma_1 | sigma_1 .. sigma_8 (1e-7) | weakest low-k vector: rank, sigma (1e-7), median k | smallest band-edge sigma (1e-7) | |F|_2 |
|---|---|---|---|---|---|---|
| nh M 320 | 3.0140 | 6.00e-7 | 6.00 6.04 7.83 7.87 9.98 10.1 10.1 11.4 | 5th, 9.98, 69 | 6.00 | 4.1e-28 |
| nh M 320 | 3.0130 | 7.09e-7 | 7.09 7.18 9.10 9.17 9.19 11.2 11.2 13.2 | 3rd, 9.10, 71 | 7.09 | 1.8e-27 |
| nh M 320 | 3.0125 | 7.66e-7 | 7.66 7.73 8.66 9.71 9.79 12.1 12.2 13.9 | 3rd, 8.66, 73 | 7.66 | 3.3e-28 |
| nh M 320 | 3.0120 | 8.23e-7 | 8.23 8.33 8.34 10.8 10.9 12.8 12.8 15.0 | 1st, 8.23, 75 | 8.33 | 1.1e-28 |
| nh M 320 predictor | 3.0115 | 7.70e-7 | 7.70 9.35 9.45 11.4 11.4 14.0 14.0 16.2 | 1st, 7.70, 79 | 9.35 | 6.8e-2 |
| rn M 320 | 3.0220 | 1.52e-7 | 1.52 1.53 2.12 2.13 2.90 2.91 3.18 3.19 | none in the 8 | 1.52 | 9.4e-17 |
| (g) rn M 384, seed and converged | 3.0220 | 8.3e-13 | 8.3e-13 .. 4.8e-9 | none | 8.3e-13 | |
| (f) nh M 384 seed | 3.0140 | at most 3e-15 | | | | |

- rn: sigma_1 is 1.5e-7 at M 320 and 8.3e-13 at M 384, a factor 1.8e5. The drop falls between M 320 and M 384 on rn as on nh (nh: 6e-7 to at most 3e-15, at least 2e8). All of rn's weak vectors
  at M 320 are the band-edge centre family (k 305 .. 317; energy above 0.9375 M 0.93). The nh-rn gap at M 384 is a factor of at least 270 in the sigma_1, with nh below the f64 floor; at M 320 rn is 4 to 5 times weaker than nh.
- nh along D: two families, with their own trend. The band-edge centre family (k 285 .. 317, Delta part below 1e-8) has its smallest sigma at 6.0, 7.1, 7.7, 8.3, 9.4 (1e-7) at D 3.0140 .. 3.0115: it rises toward lower D, by 8 to 12% per 0.0005.
  The low-k family (median k 69 .. 79, 10% to 90% quantiles k 31 .. 157, Delta amplitude about 5e-6, even-type node 6 component) has sigma 9.98, 9.10, 8.66, 8.23, 7.70 (1e-7): it falls toward lower D, by 5 to 6% per 0.0005
  (a straight line through the five points reaches 0 at D about 3.003). The two cross between 3.0125 and 3.0120: from 3.0120 down, the weakest direction of J is the low-k one with a Delta part (rank 1 at 3.0120 and 3.0115,
  rank 3 at 3.0130 and 3.0125, rank 5 at 3.0140; the identity of the low-k vector between D is by its k profile and Delta amplitude, not by an overlap, which I did not compute).
- No jump of sigma between 3.0125 and 3.0120 (sigma_1 ratio 1.07; low-k family ratio 0.95). dh610's second-call constant |F2|/|F1|^2 (3.46, 2.66, 98, 1790) changes by a factor of 37 in the same interval: it is not sigma of J at the solution.
- F.u/|F| is uninformative at the converged states (|F| 1e-28 .. 1e-27), 5e-7 .. 6e-6 at the 3.0115 predictor (|F| 6.8e-2; a random vector gives 0.006, so F is nearly orthogonal to the weak left vectors there, 1000 times below random), and 0.004 at rn M 320 (|F| 9.4e-17; the random level).

Predictions scored (`desk/pred_weak_h.md`):
| # | prediction | result |
|---|---|---|
| 1 | rn M 320 sigma_1 3e-7 .. 3e-6 (65%); 1e-9 .. 3e-7 (15%) | 1.5e-7: in the 15% band, 2 times below the 65% one |
| 2 | nh 3.0130, 3.0125, 3.0120 within 2x of 6.0e-7, smooth, no jump; ratio 3.0120/3.0125 in 0.7 .. 1.4 (70%) | right: 7.1, 7.7, 8.2e-7; ratio 1.07 |
| 3 | trend: falls 30%, flat 45%, rises 25% | rises (the weakest overall rises 37% from 3.0140 to 3.0120), but the low-k family falls 17%: the single number hides two families |
| 4 | vectors band-edge centre at all D; the low-k type may appear (30%) | wrong in the second half: the low-k type is in the 8 at every D and is the weakest from 3.0120 |
| 5 | 3.0115 within 2x of 3.0120's | right: 7.7 against 8.2e-7; controls pass at every state |
| 6 | F.u uninformative at converged states | right |

## Order (i): sigma along M on rn, state-independence at nh M 320, the low-k vector across D

Same tool, settings and controls as (f)-(h) (`tools/weak_dir.py --w 8 --threads 14`); no Newton; predictions `desk/pred_weak_i.md`. Outputs `out/weak/`, run log `run_i.log`.

### 1. rn D 3.0220 along M

The stored rn chain has only M 320 and M 384 at this D. M 256 and M 192 are `inputs/spectra/mq_D3.0220_M320.npz` (raw I1153-dh610/march/mq_D3.0220_M320.npz) cut by `tools/build_seed_nh.py`
(`states/rnq_D3.0220_M256.npz`, `..._M192.npz`). They are cut-down M 320 states, not solutions (|F|_2 6.8e-3 and 2.8e-2); order (g) found sigma the same for a seed and a converged state at M 384 (1%).
Bug found and fixed: `trig` in `build_seed_nh.py` aliased harmonics when cutting to M below 2 x 96 (q = -95 .. -33 were overwritten by later positive k), so h and hp of any state cut to M 192 by the
earlier version are off by 2e-4 relative. The nh M 192 smoke state of order (f) (sigma 8.2e-7 .. 1.4e-6) was one of them; I have not rerun it. The round trip is now 5e-16, and the selftest `--mutate=1` still fails as it must.

| M | sigma_1 .. sigma_8 (1e-7) | sigma_1 | median k / M of the 8 | energy above 0.9375 M of the 8 | t_call |
|---|---|---|---|---|---|
| 192 | 2.24 2.27 3.51 3.55 5.54 5.59 6.57 6.58 | 2.24e-7 | 0.96 0.96 0.92 0.92 0.88 0.88 0.86 0.85 | 0.78 0.76 0.35 0.34 0.30 0.29 0.05 0.05 | 162 s |
| 256 | 1.75 1.75 2.94 2.95 3.30 3.35 4.79 4.83 | 1.75e-7 | 0.95 0.95 0.90 0.90 0.95 0.95 0.91 0.91 | 0.64 0.64 0.30 0.29 0.59 0.57 0.31 0.33 | 351 s |
| 320 (h) | 1.52 1.53 2.12 2.13 2.90 2.91 3.18 3.19 | 1.52e-7 | 0.97 0.97 0.92 0.92 0.94 0.94 0.91 0.90 | 0.93 0.93 0.23 0.22 0.53 0.52 0.23 0.22 | |
| 384 (g) | 8.3e-6 8.3e-6 5.1e-4 5.1e-4 6.1e-3 6.1e-3 4.7e-2 4.8e-2 | 8.3e-13 | 0.95 0.95 0.95 0.95 0.92 0.92 0.90 0.90 | 0.74 0.73 0.63 0.63 0.40 0.40 0.36 0.35 | |

(Controls (a) and (b) pass at M 192 and M 256. The rn 8 values are exact |J x_j| by double-double `jvp`; sigma_LU agrees within 3x.)

- sigma_1 falls by 1.5 from M 192 to M 320 (2.24, 1.75, 1.52e-7: ratios 0.78, 0.87) and then by 1.8e5 from M 320 to M 384. It is a threshold between 320 and 384, not a smooth fall: it is not a constant factor per 64 harmonics.
  (The M 192 and M 256 values and the M 320 one are slightly different states, cut from one M 320 state; the ratios 0.78 and 0.87 may include the cut.)
- The weak vectors are band-edge centre vectors (median k 0.85 .. 0.97 of M) at every M; the pairs (sigma_1, sigma_2) are degenerate at each M. No new type of vector appears at 384; the same family loses its sigma.
- sigma_1 at M 320 is not 1.5e-7 by roundoff: the f64 floor is 3e-15, 7 orders lower. At M 384 sigma_1 is 8.3e-13, 270 times the floor, so it is a measurement there.

### 2. nh D 3.0120 M 320, perturbed state

`tools/perturb.py` adds eps |z|_2 g/|g|_2 to the unknowns (all but Delta, seed 20261211) of `inputs/nh/nh3120r_D3.0120_M320.npz`.

| eps | outcome |
|---|---|
| 1e-6 | ran: |F|_2 3.5e-2 (prediction 1e-6 .. 1e-4: wrong), sigma_1..8 (1e-7) 8.04 8.41 8.62 10.65 10.82 12.90 12.99 15.04 against 8.23 8.33 8.34 10.78 10.91 12.78 12.79 15.02: ratios 0.978 1.010 1.034 0.988 0.992 1.009 1.016 1.002 |
| 1e-4 | no result: `ch.replan` (the tool's first step) did not finish in 25 min and no log line was written |
| 1e-3 | no result: the same, killed after 28 min (eps 1e-6 passes replan in 25 s) |

Shares of the unperturbed 8 vectors in the perturbed 8-span (`weak_same.py`, `out/weak/same_pert1e-6.txt`): 0.996 0.937 0.927 0.700 0.734 0.659 0.529 0.248; a random unit vector has 7e-5; the row-permuted control gives near 0 (exit 0).

- At 1e-6, sigma_1..8 move by at most 3.4%: sigma is state-independent to a few percent for this size of change. Prediction 2a (1%, shares at least 0.99) is wrong: sigma moves up to 3.4% and only one of the eight vectors has a share above 0.99 in the perturbed span.
- The unperturbed low-k vector (rank 1 at 3.0120) lies in the perturbed 8-span (share 0.996); the perturbed vector 1 itself is a mix (median k 131, energy above 0.9375 M 0.33). The lower shares are the near-degenerate band-edge pairs and clusters (sigma 10.8/10.9, 12.8/12.8, and the 15.0 one): 24 iterations resolve a cluster as a subspace, not as vectors, so a single-vector share underestimates the unchanged span.
- The test at 1e-3, the size of order (g)'s seed against converged state (rn M 384, 1.2e-3), did not run. Only eps 1e-6 supports state-independence at nh M 320, a 1000 times smaller change than (g). For eps at or above 1e-4 `ch.replan(zh, zl, 1e-30, 0.05)` does not return in 25 min.
  I did not find why (not investigated; the cap left no time). A route is to skip replan and use the stored plan for a perturbed state.

### 3. The low-k vector across D

Vectors: the low-k vector of each D (energy above 0.9375 M below 0.05 in the json), from `out/weak/nh*_M320_X.npz` (`tools/lowk_overlap.py`, output `out/weak/lowk_overlap.json`).
The 21 nodes are the same at every D and z is node data, so the unknowns have one layout at all five D: the overlap is of coordinate vectors, with no mapping or common grid needed (the plans differ, but a plan is not an unknown). h and hp differ with D, and are not part of z.

| pair of D | rank in the 8 (a, b) | sigma (1e-7) a, b | overlap | share of v_a in the 8-span of b | largest overlap with b's band-edge vectors | permuted-rows control |
|---|---|---|---|---|---|---|
| 3.0140 - 3.0130 | 5th, 3rd | 9.98, 9.10 | 0.99928 | 0.9986 | 0.0056 | 8e-6 |
| 3.0130 - 3.0125 | 3rd, 3rd | 9.10, 8.66 | 0.99976 | 0.9995 | 0.0031 | 4e-6 |
| 3.0125 - 3.0120 | 3rd, 1st | 8.66, 8.23 | 0.99970 | 0.9995 | 0.0086 | 1e-5 |
| 3.0120 - 3.0115 (predictor) | 1st, 1st | 8.23, 7.70 | 0.99832 | 0.9967 | 0.0053 | 6e-6 |
| 3.0140 - 3.0120 | 5th, 1st | 9.98, 8.23 | 0.99718 | 0.9945 | | |

A random unit vector has overlap 0.0024 with the 3.0120 vector. Steps in D of 0.0005 to 0.001 turn the vector by 0.02 to 0.04 rad; the whole 0.002 interval 3.0140 to 3.0120 by 0.075 rad.

- It is the same direction at every D, to better than 0.3% in overlap: the identity by k profile used in (h) is confirmed by overlap, so the single family falls through D 3.0140 .. 3.0115 (sigma 9.98 .. 7.70e-7) and the rank changes (5th to 1st) come from the band-edge family rising past it.
- The 3.0120 - 3.0115 pair is the lowest overlap of the three neighbouring ones (0.9983), at the interval with the 3.0115 state a predictor with |F| 6.8e-2. The overlap does not jump at 3.0125 - 3.0120 (0.9997) where dh610's second-call constant rises 37 times: no change of the weak direction there.

### Predictions scored (`desk/pred_weak_i.md`)

| # | prediction | result |
|---|---|---|
| 1a | rn sigma_1(256) 1e-7 .. 3e-7 (60%), sigma_1(192) 1e-7 .. 4e-7 (55%) | right: 1.75e-7, 2.24e-7 |
| 1b | threshold: sigma_1(256)/sigma_1(320) < 10 (75%) | right: 1.15 |
| 1c | weak vectors at k/M 0.9 .. 0.99 at 192 and 256 | right, with 0.85 .. 0.96 at 192 |
| 1d | controls pass, M 192 starts (65%) | right (with the fixed h) |
| 2a | eps 1e-6: sigma within 1%, shares at least 0.99 (80%) | wrong: up to 3.4%, one share of eight above 0.99 |
| 2b | eps 1e-3: sigma within 3% (60%) | no result: replan did not return |
| 2c | |F| 1e-6 .. 1e-4 at eps 1e-6 | wrong: 3.5e-2 |
| 2 (added) | eps 1e-4 replan finishes (55%) | wrong |
| 3a | overlap between neighbouring D at least 0.9 (65%) | right: 0.998 .. 0.9998 |
| 3b | share in the 8-span at least 0.99 (75%) | right: 0.9945 .. 0.9995 |
| 3c | overlap with band-edge vectors below 0.05 (90%) | right: below 0.009 |
| 3d | controls near 0 | right: 1e-5 and below |

Wall: 03:00 to 04:18, one lane. Files: `tools/{perturb,lowk_overlap,run_weak_i}.sh|py`, `states/rnq_*`, `states/nh3120r_pert1e-{6,4,3}_M320.npz`, `out/weak/{rn_q_*,nh3120r_pert1e-6_*,same_pert1e-6.txt,lowk_overlap.json,run_i.log}`.

## Order (j): Delta and the M 384 weak direction; the 3.04315 states at M 384 and M 512

Same tool, settings and controls as (f)-(i); no Newton; predictions and their scoring `desk/pred_weak_j.md`. Runs 04:20 to 05:08 UTC, one lane. Analysis `tools/weak_delta.py` (reads the stored `*_X.npz`; `--mutate` swaps the vectors for random unit vectors).

### 1. Where v_1..v_4 sit, and Delta

Layout of z: [centre 2M][K node blocks of 4M][horizon 2M][Delta]; the centre is two blocks of M (odd field, even field). All k below are harmonics of the 2M-point extension; the band edge is k = M.

| state | v | Delta comp | centre odd field | nodes | horizon | k/M share in 0.75-0.875 / 0.875-0.9375 / 0.9375-0.97 / 0.97-1 | top k |
|---|---|---|---|---|---|---|---|
| rn seed D 3.0220 M 384 (sigma 8.3e-13 ..) | 1 | 2.2e-9 | 0.9999999 | 1.3e-7 | 5e-10 | .08 .18 .42 .31 | 363 365 379 381 |
| | 2 | 7.0e-10 | 0.9999999 | 1.3e-7 | 5e-10 | .08 .19 .43 .30 | 363 365 379 381 |
| | 3 | 3.2e-9 | 0.9999999 | 1.3e-7 | 5e-10 | .25 .12 .20 .43 | 377 375 379 373 |
| | 4 | -6.2e-10 | 0.9999999 | 1.3e-7 | 5e-10 | .25 .12 .20 .43 | 377 375 379 373 |
| rn converged | 1..4 | -1.7e-13 2.1e-13 1.7e-13 7.6e-15 | 0.9999999 | 1.3e-7 | 5e-10 | as the seed | as the seed |
| nh seed D 3.0140 M 384 (sigma at the floor) | 1 | -6.2e-11 | 0.9999999 | 1.3e-7 | 2e-10 | .26 .19 .24 .29 | 379 381 369 325 |
| | 2 | -1.2e-11 | 0.9999999 | 1.2e-7 | 2e-10 | .16 .43 .17 .22 | 379 343 341 345 |
| | 3 | -3.7e-12 | 0.9999999 | 1.3e-7 | 2e-10 | .33 .42 .18 .05 | 339 341 337 343 |
| | 4 | 1.6e-11 | 0.9999999 | 1.3e-7 | 2e-10 | .50 .13 .15 .18 | 325 323 327 321 |

- Field and node: the centre block's odd field carries 0.9999999 of every |v_j|^2 (even field 1e-13 or less). The nodes together carry 1.3e-7; of that node 5 comp 0 (odd) 5.5e-8 and node 4 comp 0 1.8e-8 at rn, node 6 comp 0 6.9e-8 and node 5 comp 0 1.7e-8 at nh. The horizon blocks 5e-10. The vectors are band-edge harmonics of the centre odd field, nothing else.
- k profile: rn v_1, v_2 (a degenerate pair) 73% at k above 0.9375 M, top k 363 .. 381 of 384; v_3, v_4 (another pair) 63% above 0.9375 M. At the nh seed the vectors spread lower (v_2 .. v_4 at k/M 0.84 .. 0.9), but sigma there is at the f64 floor, so they are one subspace of the floor, not four measured directions.
- Delta: the unit vectors have a Delta component of at most 3.2e-9 at the rn seed (4e-13 or less at the converged state, 6e-11 at the nh seed); Delta carries 1.6e-17 of the weight of the rn seed's span (angle 4e-9 rad). The Delta component of the same subspace is 1e-9 at the seed and 1e-13 at the converged state: it is set by the state, while sigma and the vector's k are not (order (g)).
- Control: random unit vectors in place of v_j give a Delta component of 4e-4 .. 3e-3, 95% in the nodes and 1% in the centre (`out/weak/weak_delta_mutated.txt`).

Delta change of the f64 step along span(v_1..v_4), sum_j (dz.x_j) x_j[Delta] against the step's own dz[Delta]:

| state | dz[Delta] | span part | span / full | |dz| |
|---|---|---|---|---|
| rn seed M 384 (|F| 1.7e-3) | -1.324e-9 | +1.55e-11 | -1.2% | 6.3 |
| rn converged (|F| 1e-12) | 4.0e-15 | 6.8e-20 | 1.7e-5 | 2.6e-7 |
| nh seed M 384 (|F| 1e-2) | -2.67e-6 | -2.28e-6 | 85% | 6.3e4 |

- At the rn seed the span contributes 1.2% of the step's Delta change (opposite sign), and 0.06% of the Delta shift to the converged state, -2.735e-8 (seed 2.2271229749, converged 2.2271229476). The weak directions do not feed Delta at this state, to the 1e-11 of Delta 2.2.
- The f64 step's own dz[Delta], -1.3e-9, is 1/20 of the shift to the converged state: the step is one Newton call of several.
- The nh seed's step is not a measurement: sigma at the floor makes dz.x_j = 4.6e4 .. 1e0, |dz| = 6.3e4, and the 85% is the weak span's roundoff amplified.

### 2. 3.04315: the fixed-tilt chart at M 384 and M 512

Files: M 384 `I1231-mm5e/inputs/pilot_D3.043150_M384.npz` (dh610's state, the seed of #1231 round 5); M 512 `I1231-mm5e/out/pilot_D3.043150_M512.npz` (converged, |F| 2.2e-28). Chart: fixed tilt A 0.00145, kappa 5.5 (the pilot's meta; no `h`, `hp`).

| M | sigma_1 .. sigma_8 (1e-7) | |F|_2 | f64 step | wall | energy above 0.9375 M | Delta of v_1..v_4 | controls |
|---|---|---|---|---|---|---|---|
| 384 | 5.11 5.12 5.77 5.79 6.39 6.42 7.01 7.06 | 3.1e-16 | 687 s | 866 s | .99 .98 .66 .64 .35 .35 .31 .21 | -2e-14 -6e-15 2e-14 2e-14 | pass |
| 512 | 1.75 1.76 2.58 2.59 3.42 3.43 4.09 4.10 | 2.3e-28 | 1620 s | 1966 s | 1.0 1.0 .89 .89 .49 .49 .39 .39 | -1e-16 2e-16 -1e-16 3e-17 | pass |

- sigma_1 does not collapse at M 384 or M 512 here: 5.1e-7 and 1.75e-7, the same band-edge centre family (top k 375 / 503 at the edge, Delta part 1e-14 and 1e-16). It falls by 2.9 over 128 harmonics, like rn's 1.5 over 128 below M 320.
- So the collapse is not a property of M 384: at D 3.04315 on the fixed-tilt chart the same family is at 1e-7 at M 384 and at M 512. The M 384 states that collapse (rn 3.0220, nh 3.0140) differ from these in two ways at once: the chart (designed, `h`, `hp`, `design` in the meta, against the fixed tilt) and D. This run does not separate the two. Separating needs one more state: the designed chart at 3.04315, or the fixed tilt at 3.0220 or 3.0140. I know of no converged state of either at M 384 in the raw repository.
- Delta step: at 3.04315 the states are converged (dz 3e-14 and 9e-25), so the span part (1.7e-30, 5.8e-41) is zero for any purpose; the vectors' Delta component is 2e-14 and 2e-16, smaller than rn's.

### 3. build_seed_nh.py

It is in no main checkout: the code repository has no file of that name, and the raw repository has `I1153-mm5/tools/build_seed_nh.py` only (nothing for me to push to main, and no diff to send). Its `trig` loop `for k in range(-(m // 2) + 1, m // 2): h[k % mn] = g[k % m]` is the one in `I1153-macm3/desk/build_seed_rn.py` and `I1153-dh610/rn384/build_seed_rn.py`: it aliases for a cut to mn < m, and is exact for the up-sampling (320 to 384) those files do.
Everything built with `build_seed_nh.py` before the fix: the M 384 seeds `states/seed_D3.0140_M384.npz`, `seed_D3.0135_M384.npz`, `seed_rn_D3.0220_M384.npz` (up-sampling: rebuilt with the fixed file from the same inputs, z, h and hp bit for bit equal, so unaffected); `states/small_D3.0140_M{32,64,64z,160,192}.npz` (cuts: M 32, 64, 160 fail `set_tilt` and gave no result, M 192 is order (f)'s smoke state, h and hp 2e-4 off); `states/rnq_*` were built after the fix. So the bug touched order (f)'s M 192 smoke check only; no M 384 run (d)-(i) used a cut state, and the M 192 rn row of (i) used the fixed file.

## Order (k): is there an M 384 state that separates the designed chart from D? No; stopped, nothing run

Asked for sigma_1..8 at M 384 on (a) the designed chart (meta `h`, `hp`, `design`) at D near 3.043, else (b) the fixed-tilt chart (A 0.00145, kappa 5.5, no `h`) at D near 3.022; if neither exists, say so and stop.
`tools/chart_scan.py` lists every M 384 npz of the raw repository (origin/main as of 05:20 UTC) with the chart its meta says: `out/chart_scan_M384.txt`, 127 states.

| chart | files | D range | nearest the asked D |
|---|---|---|---|
| designed (`h`, `design`) | 34 | 3.0135 .. 3.0280 | 3.0280: `I1153-macm3/rn/rn384_D3.0280_M384.npz`, `I1153-mm5/inputs/spectra/rn384_D3.0280_M384.npz` |
| fixed tilt (no `h`) | 93 | 3.0300 .. 3.1750 | 3.0300 only as `_fail` files; the first not marked fail: `I1153-macm3/m384/q384_D3.0320_M384.npz` (3.0320), `q384_D3.0330_M384.npz` |

- (a) does not exist: no designed-chart M 384 state above D 3.0280, none near 3.043 (the 3.043 states are `I1153-dh610/pilot/pilot_D3.0430_M384.npz`, `pilot_D3.043150_M384.npz`, fixed tilt).
- (b) does not exist: no fixed-tilt M 384 state below D 3.0300 (the states at 3.021 .. 3.028 are all designed), and none converged below 3.0320.
- The chart is a function of D in the repository: the two ranges do not overlap, so chart and D cannot be separated with a stored state. The pair closest in D is the designed 3.0280 and the fixed-tilt 3.0320 (0.004 apart); I have not run either (`weak_dir.py` on rn384_D3.0240/0260/0280 was not part of (h) or (g): only 3.0220 was).
- Not built, as ordered. A state that would separate them is a solve at M 384 (a designed chart at 3.043, or a fixed-tilt chart at 3.022 from the M 320 rn state), which is Newton.

## Order (k2): the closest pair, designed 3.0280 and fixed tilt 3.0320, M 384 (run, no solve)

Prediction first: `desk/pred_weak_k2.md` (written 05:12, scored there). Tool and settings of (h)-(j): `weak_dir.py --w 8 --threads 14`, exact sigma = |J x_j| by double-double jvp. Script `tools/run_weak_k.sh`, outputs `out/weak/k_*.{json,log}`, `_X.npz`. States extracted unchanged from origin/main into `states/`.

| state (file) | chart | D | sigma_1 | sigma_2 | sigma_3 | sigma_4 | sigma_8 | \|F\|_2 | wall |
|---|---|---|---|---|---|---|---|---|---|
| `I1153-macm3/rn/rn384_D3.0280_M384.npz` | designed | 3.0280 | 2.17e-9 | 2.18e-9 | 9.77e-9 | 9.79e-9 | 7.06e-8 | 1.1e-14 | 1315 s |
| `I1153-macm3/m384/q384_D3.0320_M384.npz` | fixed tilt | 3.0320 | 1.33e-8 | 1.34e-8 | 2.05e-8 | 2.06e-8 | 4.24e-8 | 2.7e-7 | 2262 s |

sigma_1 against D, all exact |J x_1| at M 384 (the first row from order (g)/(h), the last from (j)):

| D | chart | sigma_1 |
|---|---|---|
| 3.0220 | designed | 8.3e-13 |
| 3.0280 | designed | 2.17e-9 |
| 3.0320 | fixed tilt | 1.33e-8 |
| 3.04315 | fixed tilt | 5.1e-7 |

- sigma_1 rises monotonically with D through the chart change; there is no jump between 3.0280 and 3.0320. The pair does not support "only the designed chart collapses": the designed state at 3.0280 is 3 orders above its 3.0220 value, and the fixed-tilt state at 3.0320 sits on the same trend. Four points, two charts: D is not separated from the chart by this, but a chart-only effect would show as a step at the change and there is none at the 0.8-decade level between 3.0280 and 3.0320.
- Weak vectors are the same kind at both: centre odd-field band-edge harmonics (centre section 1.0000, Delta part under 4e-16 in the first 8 at 3.0280, 5e-17 at 3.0320). At 3.0320 the vectors sit nearer the band edge (energy at k >= 0.9375 M 0.987 against 0.685 for x_0 at 3.0280).
- Discrepancy: q384_D3.0320_M384.npz is not converged to the floor. |F|_2 is 2.7e-7 and the f64 step is 1.2e-5 (the designed state has 1.1e-14 and 3e-9; the 3.04315 state 3e-16 and 3e-14). sigma is the Jacobian's at that state, so it is a valid reading at that point, but the state is a stored non-fail output that has not reached the floor. Which of the sigma_1 differences are from that residual is not tested. Controls (a) and (b) pass on both.
- Not done: the stored designed states at 3.0240 and 3.0260 and the fixed-tilt 3.0330/3.0360/3.0380 (about 20-35 min each) would fill the curve; not asked.
- Overran the 45-min cap: both runs started 05:11, the second ended 06:11 (its f64 step took 1702 s against 975 s for the first).

## Order (k3): sigma_1 below D 3.022 at M 320, its law, and the 3.0115r vector (#1217; 06:14 to 06:51 UTC, no Newton loop)

Predictions pushed before the first run: `desk/pred_weak_k3.md` (b9a7ac640), scored at its end. Tool and settings of (h)-(k2): `weak_dir.py --w 8 --threads 14`, exact sigma = |J x_j| (double-double jvp); runs `tools/run_weak_k3.sh` (deadline 09:12:34, not reached), outputs `out/weak/k3_*.{json,log}`, `_X.npz`. Inputs are dh610's stored states (extracted from origin/main, sha1 in `inputs/k3/SHA1S.txt`):
`I1153-dh610/march/mqfr_D3.0200_M320.npz`, `I1153-dh610/nh/D3.015/nh3150r_D3.0150_M320.npz`, `I1153-dh610/nh/D3.0115/nh3115r_D3.0115_M320.npz`. All three are converged (|F|_2 6e-28, 1.6e-28, 6.4e-28). Controls (a), (b) pass at all three.

### sigma_1..4 and the weakest vector

Centre = the two centre blocks; "block 0" is the odd centre field, which I take to be dh610's p1 (the two list the same top harmonics at 3.0115r). Delta is the unit vector's Delta amplitude.

| D | state | sigma_1 | sigma_2 | sigma_3 | sigma_4 | weakest vector: block, top harmonics k | Delta amplitude |
|---|---|---|---|---|---|---|---|
| 3.0220 | mq (order (h)) | 1.516e-7 | 1.529e-7 | 2.121e-7 | 2.129e-7 | centre, block 0: 313, 311, 315 | 7e-13 |
| 3.0200 | mqfr | 2.134e-7 | 2.136e-7 | 2.821e-7 | 2.863e-7 | centre, block 0: 309, 307, 305 | 5e-12 |
| 3.0150 | nh3150r | 5.100e-7 | 5.127e-7 | 6.840e-7 | 6.886e-7 | centre, block 0: 311, 313, 309 | 1e-10 |
| 3.0140 | nh3140r (h) | 5.998e-7 | 6.036e-7 | 7.827e-7 | 7.873e-7 | centre, block 0: 309, 311, 307 | 6e-10 |
| 3.0130 | nh3130r (h) | 7.085e-7 | 7.179e-7 | 9.099e-7 | 9.174e-7 | centre, block 0: 313, 315, 311 | 7e-10 |
| 3.0125 | nh3125r (h) | 7.657e-7 | 7.727e-7 | 8.662e-7 | 9.713e-7 | centre, block 0: 315, 313, 311 | 2e-9 |
| 3.0120 | nh3120r (h) | 8.227e-7 | 8.331e-7 | 8.343e-7 | 1.078e-6 | centre, block 0: 57, 55, 63 (low k) | 5.3e-6 |
| 3.0115 | nh3115r | 7.793e-7 | 9.355e-7 | 9.464e-7 | 1.141e-6 | centre, block 0: 63, 57, 55 (low k) | 5.24e-6 |

Every vector is 1.000000 centre (nodes 1.4e-7 .. 1.5e-7 of the squared norm, horizon 1e-10 .. 5e-10) except the two low-k ones (nodes 5e-6, horizon 3e-9). In the first six rows sigma_1 is the band-edge family (k 285 .. 317 of M 320). Its sigma_2 is its partner at the same k (the pairs are within 1%). At 3.0120 and 3.0115 the weakest is the low-k vector. (The Delta amplitudes of 3.0140 .. 3.0125 are from the sqrt of the stored section energy of order (h)'s vector 0; those of 3.0220 .. 3.0150 are the same.)

### Does sigma_1 keep falling below 3.022? No

sigma_1 rises 5.4 times from 3.0220 to 3.0120 (1.52e-7 to 8.23e-7), and at 3.0115 it is 7.79e-7, below 3.0120's: the weakest direction changes from the band-edge family (rising toward D = 3) to the low-k family with a Delta part (falling toward D = 3), and the crossing is between 3.0125 and 3.0120.

### Laws (`tools/k3_fit.py`, through `solver/proof/la.py` lstsq, equal weights in log10 sigma; the rms is the scatter of the points about the fit, not an uncertainty)

Power: log10 sigma = a + p log10(D - 3). Exp: log10 sigma = a + b / (D - 3), sigma = exp(-c/(D - 3)) with c = -b ln 10.

| set | points | power: p, rms | exp: c, rms | rms ratio exp/power |
|---|---|---|---|---|
| sigma_1, all | 8 (3.0220 .. 3.0115) | -2.67, 0.038 dex | -0.041, 0.058 dex | 1.5 |
| sigma_1, without 3.0125 | 7 | -2.66, 0.040 dex | -0.041, 0.062 dex | 1.5 |
| band-edge family, smallest sigma | 8 | -2.78, 0.021 dex | -0.043, 0.043 dex | 2.0 |
| low-k family, smallest sigma | 5 (3.0140 .. 3.0115) | +1.25, 0.0002 dex | +0.016, 0.0010 dex | 5 |

(The order asked for 7 points; the list in the order gives 7 only without 3.0125, so I fit both.)

- sigma_1 as one function: the power law is the better of the two, by a factor 1.5 in rms, and neither is adequate: the residuals of the power fit are -0.037, 0.001, 0.046, 0.037, 0.023, 0.011, -0.005, -0.078 dex (D from 3.0220 down), a hump, up to 0.078 dex (19%). The cause is the crossing of two families, so sigma_1 is not one law.
- The band-edge family rises toward D = 3, as (D - 3)^-2.8 (power) or with c = -0.043 (exp, so not a vanishing exp(-c/(D - 3)): c is negative). Neither is a law that goes to zero: this family is not the near-singularity.
- The low-k family (Delta part about 5e-6) is the one that falls: power (D - 3)^1.25 fits 5 points to 0.0002 dex (0.05%), exp(-c/(D - 3)) with c = 0.016 to 0.0010 dex. Both are below 0.3%, and the points span only a factor 1.22 in D - 3 (0.0140 .. 0.0115), so the data prefer the power law by a factor 5 in rms but do not decide it. The linear-in-D line of order (h) (zero near 3.003) is a third fit I did not run through la. Post hoc: not predicted. Its extrapolation (not measured): sigma_low = 1.09e-6 at 3.0150 (it should then be rank 9 and so not in the 8, as observed: no 3.0150 vector has median k below 150), 6.5e-7 at 3.0100, 2.7e-7 at 3.0050.
- All at M 320. At M 384 sigma_1 of the same band-edge family is far lower (orders (g), (j), (k2)): these are the M 320 laws.
- Controls: planted noiseless power and exp data on the same D are fitted by their own model to 3e-16 dex and by the other to 0.02 and 0.05 dex; `--mutate` (sigma permuted over D) raises the power rms from 0.038 to 0.238 dex and the script exits 0.

### Is the 3.0115r weakest vector dh610's p1 k 63? Yes, to rounding

`tools/k3_vec.py`: my X (28161 x 8) against dh610's stored `_weak.npz` of `nhd3115r` (raw I1153-dh610/nh/D3.01125/diag/), both unit columns of the same layout. |cos| of vector 0 with vector 0: 1 - 7e-15, the same for the next five (1 - 3e-14, 4e-14, 1e-10, 2e-12, 2e-6), the off-diagonal cosines are at most 8e-4 (vectors 5 and 6, a degenerate pair), vector 7 is 1 - 1e-4. The Delta amplitude is 5.237060e-6 in both (dh610's log: 5.24e-6) and sigma_1 7.793351e-7 against 7.793351e-7. The largest unknowns are the same: block-0 unknowns 197 and 198 (0.677 and 0.674 of the unit vector), then 201, 194, 202, 200. Mutation (my centre block reversed): the diagonal cosines fall to below 1e-3 and the script exits 0.
So the normalization is the same here (unit 2-norm of the z vector), not different. This is not an independent check: both are the same weak-subspace code (`hpkernel.driver.weak_subspace`) on the same state and Jacobian, so it shows only that the state and the iteration reproduce, which they do to 1e-14.

Predictions scored in `desk/pred_weak_k3.md`: all five right (the 0.02 allowance in 4 by 0.0001).

## Order (k4): the factor 2e5 at D 3.0220 between M 320 and M 384 (#1217; 06:54 to 06:57 UTC, no run)

Premise check first: all three states were already measured at D 3.0220 in orders (e) and (g) with the same tool, settings and controls (`weak_dir.py --w 8 --threads 14`), so k4 ran nothing new. Nothing was predicted: the numbers existed (a prediction made now would only restate them). The reading is t5's, written before: (a) vs (c) separates the chart, (b) vs (c) separates M. One correction to the order: (a) is not k2's state. k2's designed state is D 3.0280; the D 3.0220 M 384 designed state is dh610's `rn384_D3.0220_M384.npz` (order (g)'s B).

| | state file | M | |F|_2 | sigma_1 | sigma_2 | sigma_3 | sigma_4 |
|---|---|---|---|---|---|---|---|
| (a) | `inputs/spectra/rn384_D3.0220_M384.npz` (converged) | 384 | 9.9e-13 | 8.330e-13 | 8.253e-13 | 5.105e-11 | 5.133e-11 |
| (b) | `inputs/spectra/mq_D3.0220_M320.npz` (k3's) | 320 | 9.4e-17 | 1.516e-7 | 1.529e-7 | 2.121e-7 | 2.129e-7 |
| (c) | `states/seed_rn_D3.0220_M384.npz` = (b) resampled, one residual, no Newton | 384 | 1.7e-3 | 8.324e-13 | 8.318e-13 | 5.138e-11 | 5.145e-11 |

The tool factors an unconverged state (it computes the f64 LU of the Jacobian at the given z); (c) is such a state. Its resample is `tools/build_seed_nh.py`, exact (hpkernel `resample_z` method exact for z; h and hp by zero-padded FFT; Delta kept). Up-sampling was not touched by the later `trig` fix (README, section 3: z, h, hp bit for bit equal after the fix).

Chart and plan (`tools/k4_cmp.py`, `out/k4_cmp.json`): all three are the same designed chart and plan. Plan = nodes (20), segs, valley [0.005, 0.02], design, kmax 80, match_node, kfreeze, A, kappa, kc, ks, kt: equal for A, B and C (the only plan fields that differ are M, z and Delta). h and hp: relative difference of the harmonics |q| <= 80 between any two of A, B, C is at most 3.3e-16. K 20 node blocks (n = 1 + M(4 + 4K) layout with the 2M centre, 4M node blocks, 2M horizon, Delta). The chart is not a variable among the three; only M (and, for (a) against (c), Newton convergence) differs.

| state | weakest vector: block, field | top harmonics k (of M) | k quantiles 10/50/90 | Delta amplitude (sqrt of the squared fraction) |
|---|---|---|---|---|
| (a) | centre block 0 (odd) 1 - 1.3e-7 of the norm squared in the centre; nodes 1.3e-7, horizon 4.9e-10 | 363, 365, 379, 381 | 345 / 365 / 381 | 1.7e-13 |
| (b) | centre block 0 (odd); nodes 1.5e-7, horizon 5.4e-10 | 313, 311, 315, 309 | 305 / 311 / 317 | 6.6e-13 |
| (c) | centre block 0 (odd); nodes 1.3e-7, horizon 4.9e-10 | 363, 365, 379, 381 | 345 / 365 / 381 | 2.2e-9 |

Readings (the two the order set):
1. (a) vs (c), same M, same chart, converged against 1.7e-3 off: sigma_1 8.330e-13 against 8.324e-13, sigma_3,4 5.1e-11 for both, the same harmonics. The vectors overlap |cos| 0.945 (and 0.33 to the partner of the pair, so the pair rotates within itself; the rows 3 and 4 pair at 0.87 and 0.49 likewise). The chart is not the cause, and neither is convergence of the state: z differs by 1.2e-3 relative (max 1.6) between (a) and (c), yet sigma barely moves.
2. (b) vs (c), same chart, M 320 against 384, the state the same function: sigma_1 1.516e-7 against 8.3e-13, a factor 1.8e5. M is the cause. The weakest harmonic moves with M: median k 311 of 320 against 365 of 384, both at 0.95 to 0.97 of M, the band edge. So the band-edge centre odd-field harmonics are the weakest at both M, and their sigma falls by 1.8e5 in going from 320 to 384 at one D, one chart and one function.

Reconciling k2 and k3: there is no conflict between them, they are at different M. The D dependence of sigma_1 has opposite sign at the two M (all stored runs, same tool):

| M | D | sigma_1 | state |
|---|---|---|---|
| 320 | 3.0220, 3.0200, 3.0150, 3.0140, 3.0130, 3.0120 | 1.52e-7, 2.13e-7, 5.10e-7, 6.00e-7, 7.09e-7, 8.23e-7 | converged; rises as D falls |
| 384 | 3.0320 (fixed tilt, |F| 2.7e-7) | 1.33e-8 | not converged to 1e-14 |
| 384 | 3.0280 (designed, k2) | 2.17e-9 | converged |
| 384 | 3.0220 (designed, (a)) | 8.33e-13 | converged |
| 384 | 3.0140 (designed seed, |F| 1e-2) | 2.78e-15 | seed, not converged |

At M 384 sigma_1 falls as D falls (2.17e-9 at 3.0280 to 8.3e-13 at 3.0220, a factor 2600 in a D - 3 ratio 1.27), at M 320 it rises. So "the near-singular direction follows D, not the chart" is supported only within M 384 (k2: chart changes between 3.0320 and 3.0280 with sigma monotone in D). Across M the D law is not shared, and M alone moves sigma_1 by 1.8e5 at one D. The M 320 law of k3 is not an extrapolation of the M 384 one. The M 384 D law has 4 points (2 converged to 1e-14, 1 at |F| 2.7e-7, 1 seed): not fitted here, since its points are different states and charts.

Caveats: (a) and (c) share the weak-subspace code and the Jacobian code with (b) (same tool: not independent of each other). The cosines between (a) and (c) are of two different states at the same M. There is no independent M 352 point or Newton-converged state between 320 and 384 in the repository, so how sigma_1 goes with M between them (a power of M, a threshold) is not measured.
Mutation control: `k4_cmp.py --mutate` (1e-6 added to one entry of (a)'s h) raises the (a) vs (c) h difference from 3e-16 to 1.4e-5 and exits 1; without it the script exits 0.

## Order (k5): sigma_1(M) at D 3.0220 (#1217; 06:59 to 07:24 UTC, no Newton loop; M 512 skipped)

Predictions pushed before the first run: `desk/pred_weak_k5.md` (594264cf9), scored at its end (all six right). States: `inputs/spectra/rn384_D3.0220_M384.npz` ((a), converged, |F| 9.9e-13) resampled exactly with `tools/build_seed_nh.py` to M 256, 320 and 512 (`states/k5_a_D3.0220_M{256,320,512}.npz`: z exact, h and hp by FFT, Delta kept; same designed chart and plan). One residual each, no Newton. Tool and settings as before (`weak_dir.py --w 8 --threads 14`, runs `tools/run_weak_k5.sh`, cap 07:58:39); report `tools/k5_report.py`. Controls (a), (b) of weak_dir pass at both. M 512 was built (selftest 384 -> 512 -> 384: 1.1e-13, mutations 1 and 2 exit 1) and not run: the M 384 run took 1337 s (22 min) at best and 1611 s here; n = 84 M + 1 is 43009 against 32257, so the LU alone is about 2.4 times longer, 55 min or more, against 34 min left at 07:24 after M 256 and 320. Skipped per the order.

Selftest on the cuts: `build_seed_nh.py --selftest` fails for 384 -> 256 -> 384 (max |z diff| 3.9) and 384 -> 320 -> 384 (0.5), as it must: the cut drops harmonics above M/2 of the new size and (a) holds z content there. It is a measure of that content, not an error of the cut. The mutation controls were run on the 512 up-sampling, where the baseline passes.

| M | state | |F|_2 | sigma_1 | sigma_2 | sigma_3 | sigma_4 | weakest vector: median k/M | Delta amp, weakest | max Delta amp over the 8 |
|---|---|---|---|---|---|---|---|---|---|
| 192 | cut of M 320 state (b), order (i) | 2.8e-2 | 2.241e-7 | 2.267e-7 | 3.508e-7 | 3.546e-7 | 0.964 | 7e-8 | 3.8e-7 |
| 256 | cut of (a), k5 | 6.7e-3 | 1.751e-7 | 1.752e-7 | 2.943e-7 | 2.950e-7 | 0.949 | 1.9e-9 | 1.9e-8 |
| 256 | cut of (b), order (i) | 6.8e-3 | 1.751e-7 | 1.752e-7 | 2.943e-7 | 2.950e-7 | 0.949 | 1.7e-9 | 1.6e-8 |
| 320 | cut of (a), k5 | 1.6e-3 | 1.517e-7 | 1.526e-7 | 2.122e-7 | 2.130e-7 | 0.972 | 6.9e-9 | 4.0e-8 |
| 320 | (b), converged, k3 | 9.3e-17 | 1.516e-7 | 1.529e-7 | 2.121e-7 | 2.129e-7 | 0.972 | 6.6e-13 | 1.7e-12 |
| 384 | (a), converged | 9.9e-13 | 8.330e-13 | 8.253e-13 | 5.105e-11 | 5.133e-11 | 0.951 | 1.7e-13 | 2.1e-13 |
| 384 | (c), (b) resampled | 1.7e-3 | 8.324e-13 | 8.318e-13 | 5.138e-11 | 5.145e-11 | 0.951 | 2.2e-9 | 3.5e-9 |
| 512 | (a) resampled | not run | | | | | | | |

In every row the weakest vector is centre block 0 (odd field), more than 99.9999% in the centre, at harmonics near the band edge (median k/M 0.95 to 0.97; top k at M 256: 243, 245, 241, 247; at M 320: 313, 311, 315, 309).

Answers:
1. sigma_1 from (a) cut to M 256 and 320 equals sigma_1 of the cut or converged M 320 state at the same M (1.751e-7 against 1.751e-7; 1.517e-7 against 1.516e-7): it depends on M and chart, not on the state, even though (a) differs from (b) by O(1) in z above the cut and the cuts are 1.6e-3 .. 6.7e-3 off in |F|.
2. sigma_1 against M, effective exponent d ln sigma_1 / d ln M: 192 to 256 -0.86, 256 to 320 -0.64, 320 to 384 -66. So from 192 to 320 it is a slow power M^-0.6 .. -0.9, and between 320 and 384 it drops by 1.8e5: a threshold, not one power of M. The whole low end of the spectrum drops, not only the pair: sigma_3,4 fall 4.2e3 times (2.12e-7 to 5.1e-11) and sigma_5 about 480 times (2.9e-7 to 6.1e-10) from 320 to 384.
3. Reading set before the run: a power of M would say discretization mode, and a jump a threshold. The data give a jump, between 320 and 384, whose position is known only to that interval (no M between: hp has none). Not tested: whether the drop continues at M 512 (no run), or what in M 384's plan, chart or K differs: the chart, plan and K are equal (k4), so what changes with M is the number of centre harmonics against a fixed plan.
4. Delta: no direction of the 8 has a Delta amplitude above 1e-3, at any M. The largest is 3.8e-7 (M 192), 4.0e-8 (M 320 from (a)). `--w 8` does not reach a Delta-carrying direction at D 3.0220: all the weakest eight are band-edge centre modes with no Delta part. (At D 3.0120 and 3.0115 at M 320, k3, the low-k family has a Delta amplitude of 5e-6, still below 1e-3: no stored direction has reached 1e-3.)

Caveats: the M 192 and 256 rows are cuts whose |F| is 7e-3 and 3e-2, not converged states; they agree between sources at M 256 to 4 digits, so sigma does not look sensitive to the state at this size. The exponents are between two points each and have no error bar. sigma_exact is |J x_j| in double-double of the unit f64 vector x_j, an upper bound on the true singular value by the min-max argument, within the factor 3 control of the LU's value (controls pass). At M 384 sigma_1 is 270 times the f64 floor 3e-15, so a further fall at M 512 would reach it.

## Order (k6): M 512 at D 3.0220 did not run: the residual of the resampled state is non-finite on the stored plan (#1217; 07:33 to 08:33 UTC)

Predictions pushed before the run: `desk/pred_weak_k6.md` (060fe8ac4), scored at its end. Run: `tools/run_weak_k6.sh` (deadline 09:03:02, RSS sampled every 30 s into `out/weak/k6_mem.log`), state `states/k5_a_D3.0220_M512.npz` ((a) resampled exactly to M 512, selftest 1.1e-13 with mutations firing, k5), same `weak_dir.py --w 8 --threads 14`.

Result: no sigma. The f64 `newton_step` stopped after 47 min (07:33:50 to 08:21:15) with `ValueError: singular or non-finite pivot at column 1026 (NaN)` (`out/weak/k6_k5_a_D3.0220_M512.log`, no json written). The runner's "exit 0" in `run_k6.log` is wrong: the script echoed `$?` of its own `$(date)`; the log above is the truth. Fixed in `run_weak_k6.sh` (the same line is in `run_weak_k3.sh` and `run_weak_k5.sh`, now fixed too; the k3 and k5 runs wrote their json with passing controls, so their results stand and only the "exit 0" lines were not evidence).

Cause, found before any retry (`tools/k6_resid.py`, `tools/k6_plan.py`, `tools/k6_replan_all.py`; residual only, no Jacobian, no LU; same chart set-up as weak_dir):

| state | residual on the stored plan | residual with every segment on the plan the kernel asks for (`Solver.plan`, tol 1e-30, hmax 0.05) |
|---|---|---|
| M 320 (a) cut | |F|_2 1.629e-3, 0 non-finite | 1.629e-3, 0 non-finite |
| M 384 (c) | 1.678e-3, 0 non-finite (the value weak_dir logged) | 1.678e-3, 0 non-finite |
| M 512 (a) resampled | 4.444e-4 finite part, 14336 of 43009 non-finite | 4.444e-4, 0 non-finite |

- At M 512 the non-finite entries are whole M-blocks of the node unknowns from node 12 (x = 0.4, comp 2) to node 19 (x = 0.975): 28 blocks of 512, all entries NaN; the centre (1024 entries), horizon (1024) and Delta are finite, and nodes 0 to 11 too. The unknowns are finite (z finite; (a) is finite and the resample has zeros above k = 384).
- Putting every segment on the plan the kernel asks for at the state removes every NaN at M 512, and the finite part of the residual is unchanged (4.444e-4). So the failure is the stored plan, which `weak_dir.py` and `pilot.Chart.replan` leave as it is outside the valley segment (replan: "the other segments keep their plan"). The state's meta carries the plan of the M 320 era to every M by the resample.
- Control: `k6_replan_all.py --mutate` (NaN put in one node unknown of the M 320 state) reports 1281 non-finite entries and exits 1; without it the script exits 0 at M 320 and 384.
- The stored plan is the same at M 320, 384 and 512 (19 segments, 20 nodes, 2753 steps in all, per segment [4, 9, 17, 37, 91, 1991, 65, 40, 33, 30, 25, 30, 26, 29, 36, 49, 81, 80, 80]). The plan the kernel asks for:

| M | state | steps asked, total | segments 12..18 (stored 26, 29, 36, 49, 81, 80, 80) |
|---|---|---|---|
| 320 | (a) cut | 3934 | 67, 79, 97, 130, 215, 207, 189 |
| 384 | (a) | 3587 | 70, 81, 98, 129, 206, 181, 164 |
| 384 | (c) seed | 4369 | not printed (total only) |
| 512 | (a) resampled | 5022 | 83, 95, 117, 158, 256, 248, 241 |

  At M 320 and 384 the stored plan is 2.6 to 2.7 times short in the outer segments by this measure and yet the residual is finite and identical to 4 digits to the asked plan's, so "asked" at tol 1e-30 is not a requirement for a finite residual. At M 512 it is 3.2 times short and the residual is NaN. What I did not establish: where between 384 and 512 the stored plan starts to give NaN (no M between is built), and whether the NaN is an overflow of a high harmonic over a long step (my guess, not tested).

Answers to the order's reading:
- sigma_1 at M 512 was not measured, so neither branch (stays near 8e-13 or back near 1e-7) is decided.
- The plan quantities named in the order (segment count 19, node count 20, steps 2753) do not change from 320 to 384 or 512, so none of them is "what changes at 384". The asked step counts change smoothly with M and with the state (384: 3587 for (a), 4369 for (c)), with no jump at 384.
- That the M 512 Jacobian can only be formed on a plan the kernel asks for, and that the stored plan was never tested at the M 384 sigma_1 cliff in this way, is new for the reading: the M 384 Jacobian (and the M 320 one) have been formed only on the stored plan. The residual is the same on the asked plan at both M, but the Jacobian and its sigma at the asked plan were not computed. Whether the cliff between 320 and 384 depends on the plan is open; testing it is one run of `weak_dir.py` at M 384 on the asked plan (22 to 27 min).

Not run: a second M 512 attempt. The f64 step takes about 47 min before failing, so a second attempt (with the plan of every segment replanned in `weak_dir.py`, a one-line change) cannot finish before the cap at 09:03 (started 08:35 at the earliest, about 50 min plus the exact-sigma step). Peak RSS of the failed run: 2.14 GB (my prediction 15 .. 32 GB was wrong).

## Order (k7): M 384 on the plan the kernel asks for: sigma_1 is 1.38e-7, not 8.3e-13 (#1217; 08:34 to 10:15 UTC)

Predictions pushed first (b1c1a43ce, `desk/pred_weak_k7.md`, scored at its end). `weak_dir.py --plan asked` (new option; the default is the stored plan as before) puts every segment on `Solver.plan(tol 1e-30, hmax 0.05)` after the valley replan, logs the residual on both plans, and logs the step's timing. Pilot at M 192 (both residuals 2.7786e-2, controls ok). Runs: `tools/run_weak_k7.sh`, two lanes side by side (A: M 384 on 7 threads, then M 320; B: M 512 on 11 threads), cap 10:10:27. Memory watcher `tools/k7_rss.sh` (alert only; a first version that killed above 42 GB was stopped at 09:38 and replaced, it never fired).

Correction to k6: the plan `weak_dir.py` runs on is the state's plan after `Chart.replan` of the valley segment, not the meta's 2753 steps: 3112 steps at M 320, 2855 at M 384, 3894 at M 512 (asked: 3934, 3587, 5022). The k6 conclusion stands (M 512: 14336 non-finite entries on that plan, 0 on the asked plan).

| M 384, state (a), D 3.0220 | stored plan (k2/k5, 14 threads) | asked plan (k7, 7 threads) |
|---|---|---|
| steps | 2855 | 3587 |
| \|F\|_2 | 9.894e-13 | 9.966e-13 |
| f64 step | 999 s | 2826 s |
| LU pivots min..max | 3.890115207245e-5 .. 27.86914711737 | 3.890115207245e-5 .. 27.86914711737 (equal to 13 digits) |
| sigma_exact 1..4 | 8.33e-13, 8.25e-13, 5.11e-11, 5.13e-11 | 1.377e-7, 1.393e-7, 1.697e-7, 1.701e-7 |
| sigma_exact 5..8 | 6.10e-10, 6.13e-10, 4.72e-9, 4.75e-9 | 2.154e-7, 2.160e-7, 2.835e-7, 2.841e-7 |
| weakest vector | centre, odd, median k 365 of 384 (0.95, k4) | centre, odd, 10/50/90% k 365, 377, 381 (median 0.98 M), Delta amplitude 3.7e-13 |
| controls | pass | pass: exact within 3x of the LU's sigma, random vector 2.1 against 100 sigma_1 |

Cross-check that shares no LU (`tools/k7_cross.py`, double-double `jvp` only; `out/weak/k7_cross_M384.json`): each run's weak vectors under both plans.

| vectors of | \|J x\| 1..4 on the stored plan | on the asked plan |
|---|---|---|
| stored run | 8.330e-13, 8.253e-13, 5.105e-11, 5.133e-11 | 4.816e-7, 4.876e-7, 6.019e-7, 6.026e-7 |
| asked run | 1.506e-7, 1.521e-7, 1.866e-7, 1.874e-7 | 1.377e-7, 1.393e-7, 1.697e-7, 1.701e-7 |

Both runs' sigma are reproduced to 1e-3 and a random vector gives 2.1; with `--mutate` (random vectors in place of the stored run's) the first control fails and the script exits 1. The two Jacobians differ by about 1e-7 on the band-edge harmonics, and the stored plan's near-null direction (8e-13) is not null on the asked plan (4.8e-7). (Corrected 2026-12-11 10:27: the two off-diagonal cells of this table were transposed when first written, which k8's run of the asked vectors on the stored plan showed; the json `out/weak/k7_cross_M384.json` lists them under the plan, `stored_vectors` / `asked_vectors` being the stored run's and the asked run's.)

sigma_1(M) at D 3.0220, state (a) resampled:

| M | sigma_1 | plan | local slope d ln sigma_1 / d ln M to the previous row |
|---|---|---|---|
| 192 | 2.24e-7 | stored | |
| 256 | 1.751e-7 | stored | -0.86 |
| 320 | 1.517e-7 | stored (asked plan not measured: killed at the cap) | -0.64 |
| 384 | 1.377e-7 | asked | -0.53 |

Reading, for the two branches t5 wrote: the "near 1e-7" branch. The 1.8e5 drop between M 320 and 384 (k4, k5) came from running the M 320-era plan at M 384, and F532 (M, not chart, causes it) and the cliff in F534 do not stand. sigma_1 falls smoothly with M, the slope flattening, and the weakest vector stays at the band edge. The M 320 value is on the stored plan; its residual agrees with the asked plan's to 5 digits (1.6289e-3, 3112 -> 3934 steps) but its sigma on the asked plan was not measured.

Not established:
- Whether 1.377e-7 is converged in the plan. The two plans move the weak vectors' |J x| by 1.4e-7 to 4.8e-7, as large as sigma_1 itself, so a finer plan could move it again. A `jvp`-only test of the asked-plan vectors on a finer plan (tol 1e-34 or hmax 0.025) costs minutes.
- Which segment's steps make the difference.
- Every other M 384 sigma of this series (k2: 3.0280 2.17e-9, 3.0140 2.78e-15; the D trend of opposite sign at M 384 and 320; q384 3.0320 1.33e-8) was on the stored plan and is not evidence about the operator until redone on the asked plan.
- M 320 and M 512 on the asked plan: both killed by the cap (exit 124) in the f64 step, M 320 after 30 min on 7 threads while the other lane held 11, M 512 after 87 min on 11 threads. Peak RSS of all weak_dir processes together 4.63 GB (predicted 8 to 30 GB).

## Order (k8): the asked plan is converged in the jvp (#1217; 10:18 to 10:48 UTC)

Predictions pushed first (d3eabbe79, `desk/pred_k8.md`, scored at its end). `tools/k8_fine.py` (double-double `jvp`, no LU) at M 384, D 3.0220, state (a), on the asked run's weak vectors x_1..4 (k7). `tools/k8_plans.py` first counted the plans (`out/weak/k8_plans_M384.json`): stored 2855 steps, asked (tol 1e-30, hmax 0.05) 3587, the ordered "fine" (tol 1e-31, hmax 0.005) 3829. hmax does not bind (tol 1e-30 with hmax 0.005 is the asked plan step for step) and a 10x smaller tol adds 6.7% steps, so the ordered plan is nearly the asked one. Two stronger plans were added: tol 1e-40 (6915 steps) and the asked plan with every step split in two (7174 steps).

| plan | steps | \|J x_1\| | \|J x_2\| | \|J x_3\| | \|J x_4\| |
|---|---|---|---|---|---|
| stored | 2855 | 1.505922e-7 | | | |
| asked (tol 1e-30) | 3587 | 1.3765568e-7 | 1.3925318e-7 | 1.6971618e-7 | 1.7010674e-7 |
| fine (tol 1e-31, hmax 0.005) | 3829 | 1.3765568e-7 | 1.3925318e-7 | 1.6971618e-7 | 1.7010674e-7 |
| tol 1e-40 | 6915 | 1.3765568e-7 | 1.3925318e-7 | 1.6971618e-7 | 1.7010674e-7 |
| bisected asked | 7174 | 1.3765568e-7 | 1.3925318e-7 | 1.6971618e-7 | 1.7010674e-7 |

The three finer plans agree with the asked plan to 12 digits in every |J x_j|. The bar (a move below 10%) is met by 11 orders of magnitude, so the asked plan is converged for these vectors, and the stored plan's 1.5e-7 against them (and 4.8e-7 for the stored run's vector on the asked plan) is the stored plan being too coarse, not a slow dependence on the step. Controls: asked reproduces k7; the stored plan reproduces k7_cross's 1.505922034199713e-7 to every digit (the script first coded my transposed 4.8157e-7 and printed False; fixed to read the json); a random vector gives 2.10 on every plan; `--mutate` (random vectors in place of x_j) gives 2.54, fails the reproduction control and exits 1.

What this does not show: |J x_1| is an upper bound on sigma_1 of that plan's Jacobian, and a weaker direction that is not in the span of the asked run's vectors would not appear. The jvp test cannot exclude it; a `weak_dir.py` run on the finer plan (about 1 h at M 384) would.

## Order (k9): sigma_1(M) on asked plans, 192 to 512: smooth to M 384, then 48x lower at M 512 with the weak vectors in the middle of the spectrum (#1217; 10:48 to 13:22 UTC)

Predictions pushed first (5d772a3fc, `desk/pred_k9.md`, scored at its end). `tools/run_weak_k9.sh`: `weak_dir.py --plan asked --w 8` then `tools/k9_cross.py` (asked and bisected plan, jvp only) on (a) resampled to M 256, 320 and 512, each alone at 14 threads. M 192 is the k7 pilot (`--w 4 --iters 8`), M 384 is k7. Same state (a) at D 3.0220 throughout; the states at 256, 320 and 512 are exact resamples with |F|_2 as below, M 384 is converged.

| M | sigma_exact 1..4 (asked plan) | stored plan sigma_1 | weakest vector, median k / M | Delta amplitude | \|F\|_2 | wall |
|---|---|---|---|---|---|---|
| 192 | 2.241e-7, 2.267e-7, 3.508e-7, 3.546e-7 | 2.24e-7 | 185 / 192 = 0.96 | 7e-8 | 2.78e-2 | 239 s (4 vectors) |
| 256 | 1.751e-7, 1.752e-7, 2.943e-7, 2.950e-7 | 1.751e-7 | 243 / 256 = 0.95 | 2e-9 | 6.74e-3 | 629 s |
| 320 | 1.515e-7, 1.524e-7, 2.120e-7, 2.128e-7 | 1.517e-7 | 311 / 320 = 0.97 | 7e-9 | 1.63e-3 | 1194 s |
| 384 | 1.377e-7, 1.393e-7, 1.697e-7, 1.701e-7 | 8.33e-13 | 377 / 384 = 0.98 | 4e-13 | 1.0e-12 | 3515 s (7 threads, with another run) |
| 512 | 2.879e-9, 3.609e-9, 1.623e-8, 2.033e-8 | NaN residual | 293 / 512 = 0.57 (10 / 90%: 83, 341) | 8.0e-7 | 4.44e-4 | 4650 s (f64 step 3712 s) |

- Down to M 384 sigma_1 falls smoothly (slopes -0.86, -0.64, -0.53 between the rows, from 256 on); the asked plan gives the stored plan's value at M 192, 256 and 320 (to 0.13%), and the cliff of k4/k5 was the M 384 stored plan only (k7).
- At M 512 sigma_1 is 2.879e-9, 48 times below M 384's 1.377e-7: the series does not keep falling smoothly. The weakest 8 vectors are no longer at the band edge: all are in the centre block (odd, 99.8 to 99.998% of |x|^2), with the median k between 219 and 293 of 512 and an energy fraction at k >= 0.9375 M of 1e-5 to 0.03; the pair 1,2 has its top k at 197..201 and 313..319 (`out/weak/k9_k5_a_D3.0220_M512.json`). Their sigma_2 is 25% above sigma_1 (not a pair at 3%).
- Plan: the bisected asked plan (10044 steps against 5022) gives |J x_1..4| equal to the asked plan's to 1e-14 relative at M 512 (equal to 0.0 at 256 and 320). So the 2.879e-9 is converged in the plan by the same test as k8, and it is not the plan artifact of k4 to k7. Controls: exact within 3x of the LU, random vector 3.5 against 100 sigma_1 (2.9e-7); `--mutate` of `k9_cross.py` (M 256, random vectors) fails the reproduction control and exits 1.

Not established:
- Whether the M 512 drop belongs to the operator or to the state. The M 512 state is a resample of (a) with |F|_2 4.4e-4 (as are M 256 and 320), and at M 384 the stored-plan sigma_1 did not depend on the state ((a) against (c), k4), but that was measured on the stored plan. A converged M 512 state is not available here (no Newton run in this order).
- Where in x these vectors live; the harmonic spread (k 83 to 341) says nothing about position.
- Whether a weaker band-edge direction exists at M 512 beyond the 8 vectors: its sigma would be 1e-7 or above by the series, and sigma_8 is 1.97e-7, so the 8 vectors do not include a band-edge one at all; the band-edge family at M 512 has not been seen.
- The jvp test shows plan convergence only for the span of the asked run's x_1..4 (an upper bound, see k8).

## Order (k10): a second state at M 512 gives sigma_1 9.7e-9 with other vectors: AMBIGUOUS by the rule (#1217; 13:28 to 14:56 UTC)

Predictions pushed first (f36b425e2, `desk/pred_k10.md`, scored at its end). State: k4's (c) (`states/seed_rn_D3.0220_M384.npz`, D 3.0220) resampled exactly to M 512 (`states/k10_c_D3.0220_M512.npz`, `tools/build_seed_nh.py`; selftest 5.2e-16, mutations 1 and 2 exit 1). Correction to the order's premise: (c) is not converged at M 384. It is the converged M 320 state (b) resampled, |F|_2 1.7e-3 at M 384, so its harmonics above 320 are zero; (a)'s M 512 resample has zero harmonics above 384. Same D, chart and plan class as (a), so the vectors are comparable. |F|_2 at M 512 on the asked plan 1.9396e-3 (0 non-finite; the stored plan has 14336 non-finite, as for (a)). Run: `tools/run_weak_k10.sh` (`weak_dir.py --plan asked --w 8 --threads 14`, then `tools/k9_cross.py`), alone, 14 threads. Overlap: `tools/k10_overlap.py`.

| | (a) resampled from M 384 (k9) | (c) resampled from M 320 (k10) |
|---|---|---|
| zero harmonics | 385..511 | 321..511 |
| \|F\|_2 asked plan | 4.444e-4 | 1.9396e-3 |
| asked plan steps (bisected) | 5022 (10044) | 4472 (8944) |
| sigma_exact 1..4 | 2.879e-9, 3.609e-9, 1.623e-8, 2.033e-8 | 9.717e-9, 1.549e-8, 8.583e-8, 1.546e-7 |
| sigma_5..8 | 8.65e-8, 1.46e-7, 1.91e-7, 1.97e-7 | 1.675e-7, 2.007e-7, 2.086e-7, 2.284e-7 |
| x_1 centre, odd; median k / M | yes; 293 / 512 = 0.57 | yes; 423 / 512 = 0.83 |
| x_2, x_3, x_4 median k / M | 0.57, 0.48, 0.49 | 0.85, 0.31, 0.87 |
| bisect / asked - 1 (sigma_1..4) | 1e-14 | 3e-14 |
| f64 step, weak_dir wall | 3712 s, 4650 s | 3310 s, 4114 s |
| peak RSS (total, sampled) | 2.2 GB | 4.1 GB |

Overlap of the weakest vectors (columns normalized, rows (a), columns (c); `out/weak/k10_overlap_a_c_M512.json`):

| | x_1(c) | x_2(c) | x_3(c) | x_4(c) |
|---|---|---|---|---|
| x_1(a) | 0.108 | 0.212 | 0.006 | 0.062 |
| x_2(a) | 0.160 | 0.121 | 0.149 | 0.010 |
| x_3(a) | 0.060 | 0.106 | 0.327 | 0.268 |
| x_4(a) | 0.073 | 0.008 | 0.199 | 0.208 |

Principal cosines of the 2-vector subspaces 0.304, 0.069; of the 4-vector subspaces 0.461, 0.329, 0.286, 0.040 (the two-vector figure is outside t5's rule; I added it because sigma_1 and sigma_2 of (a) are 25% apart). Controls: weak_dir (a), (b) pass; k9_cross reproduces the run and the random vector is large; overlap: A with A is 1 to 7e-14, a random vector against x_1 is 6e-4, `--mutate` exits 1.

Rule (t5's, written before): OPERATOR needs sigma_1 <= 1e-8, centre odd, median k/M of 0.3 to 0.7 and overlap >= 0.9; STATE needs sigma_1 >= 1e-7 with median k/M >= 0.9. Result: sigma_1 9.717e-9 and centre odd pass, median k/M of x_1 0.83 and the overlap 0.108 fail, and sigma_1 is far from 1e-7. Verdict AMBIGUOUS, as ordered stopped there: the M 448 run (OPERATOR branch) and the Newton on (a) at M 512 (STATE branch) were not started.

What the data say, and what they do not:
- Both M 512 states have sigma_1 below 1e-8, 14 to 48 times below the M 384 value (1.377e-7), and all eight weakest vectors of both are in the centre block, odd. So the drop is not specific to the (a) state; sigma_1 changes by 3.4 times between the two states and the whole low part of the spectrum (sigma_3: 1.6e-8 against 8.6e-8) moves with the state.
- The vectors are not shared: x_1(a) has overlap 0.11 with x_1(c), and the 4-subspaces have a largest principal cosine of 0.46. Either the weak space at M 512 is larger than the 8 vectors (so each run's Rayleigh-Ritz picks another part of it), or the weak vectors depend on the state. Eight vectors do not decide that.
- Not tested: a converged state at M 512 (no Newton run), and M between 384 and 512 (M 448). The (c) vectors' energy at k >= 0.9375 M is 3% to 43%, against 4e-6 to 3% for (a)'s, so (c)'s weakest vectors reach the zero-padded harmonics more (those above 320); I do not know whether that is the cause of the difference in sigma_1.

## Order (k11): the linear twin of dh610's kfreeze test at D 3.0220, M 512: NOT RESTORED, on an upper bound (#1217; 14:57 to 17:30 UTC)

Forecasts first (3110eefe1, `desk/pred_k11.md`, scored at its end). Tool change (4 lines in `tools/weak_dir.py`): `--dense` takes the dense f64 Jacobian
(`newton_mixed(block=False)`, needs `HP_DENSE_M_MAX` of at least M; the block storage refuses kfreeze) and `--kfreeze K` freezes the p harmonics above K. Dense J at M 512: 14.8 GB, peak RSS 28.75 GB.

At M 192 (`out/weak/k11_test_T{1,2,3}.*`, dense, all controls pass, exact sigma equals the LU's):

| | sigma_1..4 |
|---|---|
| no kfreeze (equals the block value of k9) | 2.241e-7, 2.267e-7, 3.508e-7, 3.546e-7 |
| kfreeze 172 (0.9 M) | 7.004e-11, 1.088e-10, 3.429e-9, 4.202e-9 |
| kfreeze 40 | 5.122e-12, 9.122e-11, 1.870e-10, 2.568e-9 |

State (a) at M 512, kfreeze 460, asked plan (5022 steps), |F|_2 4.4445e-4 (as without kfreeze: (a)'s p1 harmonics above 384 are zero). f64 step 3669 s, wall 5176 s.
The f64 LU's sigma_1..8 are 4.8e-12 to 1.3e-10; the exact |J x_j| are 1.77e-10, 1.27e-10, 1.40e-10, 1.33e-10, 1.42e-10, 1.86e-10, 1.71e-10, 2.02e-10.
The control "exact within 3x of LU" fails (37x). The cause check is the exact residual of the LU's own step, J dz + F (`tools/k11_lu_check.py`, double-double jvp):

| step | dz_2 | \|J dz + F\| / \|F\| |
|---|---|---|
| (a) M 512 no kfreeze, block LU (k9) | 1.69 | 1.07e-7 |
| same with dz x 1.01 (control, must fire) | 1.69 | 1.00e-2 |
| (a) M 512 kfreeze 460, dense LU | 6.85e4 | 2.7e-2 |

The dense f64 step at kfreeze 460 does not solve the system, so its 8 vectors (centre block, odd, median k/M 0.32 to 0.61) are unresolved. A noise-floor explanation is not shown:
the kernel has no transpose product, the best lower bound is ||J||_2 >= 38.6 (power iteration, not converged), so eps ||J|| >= 8.5e-15, 560x below the LU sigma_1.
Dense size and kfreeze are not separated at M 512 (a dense no-kfreeze run was not made). Scaling: sigma is |J x| for unit x in the solver's z, in the references and in the bound alike.

Reading (written before by t5): NOT RESTORED, because sigma_min <= min |J x_j| = 1.27e-10 < 1e-8. This is an upper bound from a failed LU's vectors: it shows sigma_min is at most that small. (c) at kfreeze 460 and (a) at kfreeze 384 were not run: with this LU they could only give upper bounds.
At M 192, where the dense LU is exact, kfreeze lowers sigma_1 (2.2e-7 to 7e-11): freezing does not restore sigma, it lowers it.

## Order (k12): the converged D 3.04315 states at M 384 and M 512 (tilted chart): sigma_1 5.1e-7 to 1.75e-7, a smooth trend (#1217; 17:40 to 17:50 UTC)

Premise: both converged states are stored (`I1231-mm5e/inputs/pilot_D3.043150_M384.npz`, `I1231-mm5e/out/pilot_D3.043150_M512.npz`) and `weak_dir.py` runs on the tilted chart. Order (j) already ran it on both (stored plan, w 8,
exact |J x_j|, controls pass: `out/weak/t343_D3.04315_M{384,512}.json`), so the sigma forecasts could not be made honestly; `desk/pred_k12.md` says so and forecasts the one new quantity, J dz + F.

| | M 384 | M 512 |
|---|---|---|
| \|F\|_2 | 3.0675e-16 | 2.3306e-28 |
| sigma_exact 1..4 | 5.108e-7, 5.119e-7, 5.769e-7, 5.792e-7 | 1.751e-7, 1.757e-7, 2.580e-7, 2.590e-7 |
| sigma_exact 5..8 | 6.395e-7, 6.418e-7, 7.010e-7, 7.056e-7 | 3.417e-7, 3.429e-7, 4.092e-7, 4.103e-7 |
| controls (exact within 3x of LU, random \|J r\| >= 100 sigma_1) | pass | pass |
| \|J dz + F\| / \|F\| (`tools/k11_lu_check.py`, stored plan) | 2.18e-12 | 2.04e-10 |
| same with dz x 1.01 (control) | 1.000e-2 | not run |

sigma_1(384) / sigma_1(512) = 2.9, under the written 3x. By t5's grading a smooth trend (under 3x from 384 to 512) says the state's: the M 512 drop of order (k9) at D 3.0220 is not seen on converged states at D 3.04315.
Caveat: the tilted chart and D differ from (k9), so this does not say what the operator does at D 3.0220 on a converged M 512 state, which is not available.
