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
- `planscan/`: max|F| of every state of the tilted table (hp/data/delta_tilted_lowD.csv) on its stored plan and on
  a fresh plan (tol 1e-32, hmax 0.05), outward layout, by `rii.py --check_only --match out --plan stored|own`
  (8259d1c46): `run.sh` -> `scan.csv` (the three M 384 walk rows, whose states sit in `cont384/states/`, run by hand
  with the same command). The half-node rows grow from 6e-20 at D 3.018 to 6.4e-7 at D 3.011. `segswap.py` (D 3.011):
  the fresh plan's steps in one segment at a time; segment [0.0025, 0.005] (91 stored steps, 364 fresh) alone gives
  6.40e-7, the outer segments 12-19 up to 5.8e-10. `tol_d3011.py`: fresh plans of tol 1e-20 to 1e-32 all give 6.40e-7.
- `p5y/`: one mixed Newton step on p5y (D 3.03, M 320) on its fresh plan (|F| 1.124e-8): dDelta 2.643935e-15,
  max|dz| 8.6e-7, |F| after 3.4e-14 (5517 s).
- `matchout/`: `rii.py` on the outward layout (`--match out`): two Newton steps on the M' 128 tilted state (|F| 4.4e-20
  -> 3.0e-29, `tn_m128_out.npz`), then `--plan stored`, dense and block: lam 6.3317291586568322495 in 4 steps,
  residual 1.1e-18, the valley-matched lam to every digit.
- `resolved/`: result records (`hp/tilted_record.py`) of tilted states re-solved on a fresh plan by `rii.py --newton K
  --save`, each naming the solves on the old plan that it replaces in `hp/data/delta_tilted_lowD.csv`. `nh3110f_D3.0110_M320.json`: the state
  `I1274-mm5/D3.011_M320r/nh3110r_D3.0110_M320_newton.npz` (raw f3c89c828, sha256 in the record; three Newton steps on
  mm5, |F| 6.4e-7 -> 1.1e-27, Delta +1.227e-10). Reloaded here on its saved plan: |F| 1.125e-27, the chart control
  2.058e-4 (`check_D3.0110.log`).
- `main_checks/`: rii.py's checks on the build of main eca4d8dce (feat/tilt-inward's commits rebased on main, multishoot
  8.1.0, multidouble 8.0.0), Mac, 2026-12-12 20:09-20:20 UTC, by `checks.sh`: planted 6.37e-16 (pass) and its
  `--mutate=shift` 7.43e-10 (FAIL as required); the D 3.011 re-solved state on its plan 1.125e-27, chart control
  2.058e-4; the M' 128 state outward, stored plan, block storage: lam 6.3317291586568322495, the same 20 digits as
  `matchout/` on feat/tilt-inward 8259d1c46.

## m384_w56/: the M 384 input for gamma at W56 (2026-12-18)

`w56_m384_s5.npz` (sha256 95fb1a78da85adbd633a447a27ddd5d476c8a6f5ad0950ab56317da1f03f9a08, 1158954 bytes): B384's state
5 at D 3.00915625, M 384 (state 4 plus the full Newton step; raw d5ceb64f7 `I1153-dh610/m384/B384/state5_*.npz`, which
stores only zh and zl), with the chart and plan meta of state 4 (`k384bw56_D3.009156_M384_fail.npz`), meta `Delta` set
to state 5's `Delta_str` and `state` naming both sources. For gamma at M 384 on dh170 (#1274), the M error of W56's
M 320 reading (F702). `chk_stored.log`: `rii.py --tilt --check_only --sigma 0 --threads 4 --plan stored` on this Mac's
venv-md9 build: |F| 2.794e-17 on the stored plan; state5.json's 2.18e-17 came from state5.py on dh610's build.
