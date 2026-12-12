# I1274-mac: residual inverse iteration and the tilted chart on tau-mapped states (gamma toward D = 3)

Machine: mac (Apple M5, macOS), https://github.com/nmoinvaz/choptuik-large-d/issues/1274. Kernel: hp of branch
feat/tilt-inward (the tilted chart on an inward segment; Solver.mode_jvp, mode_lu dense and block), release builds in
session site folders; multishoot pinned by git to the commits of its PRs 111 and 112.

Inputs (not copied here; raw path, sha256 prefix):
- tau-mapped M' 128 at D 3.044375: `I1072-dh370/states3/tmap_tmap_lowDhm_x0.000157-0.975_D3.0444_M384_L0.4_M160_s1.9635_L0.4_M128_s1.9635.npz` (a69e5705f4d6c51a)
- tau-mapped M' 160 at D 3.044375: `I1033-dh610/states/tmap_lowDhm_x0.000157-0.975_D3.0444_M384_L0.4_M160_s1.9635.npz` (7c8825c1bb57fe08)
- tilted D 3.04 M 320 and D 3.043 M 384 (chart checks): `I1153-dh610/pilot/p5s_D3.0400_M320.npz`, `I1153-dh610/pilot/pilot_D3.0430_M384.npz`

Contents:
- `control/`: `hp/i1274/tilt_det.py` at lam* +- 1e-9 about the untilted matched root 6.3317291479939 of
  `I1078-win2/root_m128.jsonl`: untilted on this build, tilted, and the two mutations.
- `rii/`: `hp/i1274/rii.py`, dense LU, untilted M' 128 from sigma 6.3318: lam 6.3317291479938918259 in 3 steps (the
  determinant root to 2e-15), factor 3360 s on 6 threads.
- `block/`: the same with `--storage block` (multishoot's mode_staircase): the same lam to every digit, 3 steps, factor
  2607 s on 4 threads, 0.3 GB.
- `diag8/`: one tilted Newton step from the converged untilted tau-mapped states with the f64 Jacobian (M' 128, M' 160:
  |F| falls 1.3-7 times per step and stalls) and with the exact double-double one (M' 128: 7.2e-5 -> 1.3e-7 -> 4.3e-13).
- `tilt/`: `hp/i1274/tilt_newton.py --jac dd` to the end (`tn_m128.npz`, |F| 2.3e-28, Delta 2.441488096502413373827,
  5.09e-10 above the M 512 row 2.44148809599358, the untilted state 2.30e-9) and `rii.py --tilt --storage block` on it:
  lam 6.3317291586568322495, gamma 0.15793474024908116 (the untilted 0.15793474051505096; bar 1e-7).
- `jac/`: why the f64 Newton stalls on the tilted tau-mapped grid. `jaccmp.py`: the dense f64 Jacobian against the
  exact one at the tilted solution, column and row bins (max relative difference 6e-12; no missing term).
  `jaccond.py`: cond_1 and the step error of the f64 Jacobian, at the tilted solution (cond 1.7e8, step error 1.3e-7),
  the untilted solution (7.7e22) and the tilted solve's start, the untilted state with the tilt on (1.9e19): the
  start is nearly singular, so f64 steps fail there and double-double steps converge linearly until it is not.
