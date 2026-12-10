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
