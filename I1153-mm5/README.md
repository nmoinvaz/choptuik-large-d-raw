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
