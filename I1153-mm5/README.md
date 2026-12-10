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
