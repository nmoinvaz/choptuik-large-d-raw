# I1274-mm5: gamma by residual inverse iteration in block storage on the tilted states, D 3.04 to 3.011

Machine: mm5 (macmini-m5-pro, Apple M5 Pro, 18 cores, 48 GB, macOS), 10 threads, `nice -n 10`.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Code: `feat/tilt-inward` 65bdff00 (`hp/i1274/rii.py --storage block`), worktree ~/Source/choptuik-1274, venv
~/Source/venv-1274, hp built with the low-memory recipe (LTO off, 16 codegen units, native). Started 2026-12-12 08:51 UTC.

## Bars (written before the runs)

- Pilot (D 3.044375, M' 128, sigma 6.3318, block): lam within 1e-10 of 6.331729147993894.
- Chart check per state (`--tilt --check_only`): `chart pilot rebuilt`, |F| at most 1e-14; its control
  `--mutate=chart` must give |F| above 1e-12.
- Main run per state (`--tilt --storage block --max_it 16 --threads 10`): last |dlam| at most 1e-13 |lam| and
  max|M(lam) x| / max|x| at most 1e-15.
- Stop the chain on a failed check, on 16 steps without convergence, or if lam lands more than 1.0 from sigma.
- SIGMA: D 3.04 is 6.45; after that ln lam linear in ln(D - 3) through the last two lams (D 3.044375, lam
  6.331729147993894 counts as the first), at the next D, rounded to 4 decimals (`desk/next_sigma.py`).
- Forecasts with ranges are written before each main run in `desk/forecast_D<D>.md` and scored after.

## Input states (not stored here; from raw origin/main at 0fa610a25, sha256 of the file)

| D | M | raw path | sha256 |
|---|---|---|---|
| pilot | 384 -> 128 (pilot) | `I1072-dh370/states3/tmap_tmap_lowDhm_x0.000157-0.975_D3.0444_M384_L0.4_M160_s1.9635_L0.4_M128_s1.9635.npz` | `a69e5705f4d6c51af092c43d5ec97c397dc7746c8ad78f566b3c867d17213e8e` |
| 3.04 | 320 | `I1153-dh610/pilot/p5s_D3.0400_M320.npz` | `42028a2d01ae1c8a892fdab561ee6d972ca3049d2d78bb00d06b7708255b73fd` |
| 3.03 | 320 | `I1153-dh610/pilot/p5y_D3.0300_M320.npz` | `10613f5594030baf467ad109272a7332e0e8e3ffce8f831539e11fcd05f394dd` |
| 3.026 | 384 | `I1153-dh610/rn384/rn384_D3.0260_M384.npz` | `13cd6dc75cdcc814cf43e5d7f98bd0b048264d6d3219b723ed4a1948354c900f` |
| 3.02 | 320 | `I1153-macm3/nh/nh_D3.0200_M320.npz` | `7d60f4b3e9e404511eafc0650380fecc22e477d02f3d304fe5b9b8ca6bf0a93d` |
| 3.015 | 320 | `I1153-dh610/nh/D3.015/nh3150r_D3.0150_M320.npz` | `ad35af2c33369b18acab2d6664a7ec1855351d23512bfd930b621f1b31535ba8` |
| 3.011 | 320 | `I1153-dh610/nh/D3.0110/nh3110_D3.0110_M320.npz` | `d77def91611ec20f87d83d56b4106261c142cfcbfe6fcf0baafa2e6ac85c2151` |

Added by the coordinator's orders of 10:00 UTC and 10:50 UTC (the 3.0430 M 320 row first; run after the six above, in this order; folders `D<D>_M<M>/`):

| D | M | raw path | sha256 |
|---|---|---|---|
| 3.0430 | 320 | `I1153-dh610/pilot/pilot_D3.0430_M320.npz` | `4ef5c2f20acf792d07ede4f2e215db84535d2cb83c7adbdee30075435a72b01c` |
| 3.0430 | 384 | `I1153-dh610/pilot/pilot_D3.0430_M384.npz` | `81a5e8f1c76cf5d057ecedad7279fbc2b5d2196c7072c4693018e32169c74d33` |
| 3.0425 | 384 | `I1153-dh610/pilot/pilot_D3.0425_M384.npz` | `18c5e449f8e1491643dd8cd044bc7df1142bb886313c93b429ffca4be92176ca` |
| 3.0425 | 320 | `I1153-dh610/pilot/pilot_D3.0425_M320.npz` | `d8b5ca51a3759735fdf5201b1b61fdffc425eb088b13387315164eec0b2bafb5` |
| 3.0260 | 320 | `I1153-dh610/march/mq_D3.0260_M320.npz` | `d03f87c283b2b2f27ff390e1cb6a9f030bbf0fdf619d8fe6a494182a793f8b42` |

Those five run with `timeout 48h`. SIGMA is the lam of the same D at the other M when it is posted on #1274, else ln lam linear in
ln(D - 3) through the two nearest readings; the guard is 0.5 (the order says "the 0.5 guard stands"; the first task text says 1.0 for the six
above, which keep 1.0). Reported: gamma(384) - gamma(320) where both exist.

## Folders

- `pilot/`: the M' 128 control run.
- `D<D>/`, `D<D>_M<M>/`: the main run of each state (`rii_block` is the jsonl of its rows, `rii_block.log` its log with
  `time -l`'s peak memory, `check.log`, `control.log`).
- `desk/`: forecasts, `next_sigma.py`.
- `gamma_block.csv`: all D.

## Status (2026-12-12 17:28 UTC)

Lane A (10 threads) and lane B (8 threads, from 11:03 UTC) by the coordinator's order of 11:05 UTC.

| state | chart check \|F\| (bar 1e-14) | control \|F\| (bar > 1e-12) | outcome |
|---|---|---|---|
| pilot M' 128 | | | pass, lam 6.3317291479938918259 |
| D 3.04 M 320 | 1.384e-16 | 1.779e-09 | main run done: lam 6.512923673851728379, 8 steps |
| D 3.03 M 320 | 1.320e-08 | 5.012e-08 | check FAILS; by the coordinator's order (11:15) the state is skipped: p5y was solved on a 2103-step plan, its own plan needs 4922 |
| D 3.043 M 320 | 1.167e-16 | 8.177e-10 | main run done (lane B, 8 threads): lam 6.38654076341244226, 4 steps |
| D 3.043 M 384 | 9.104e-17 | 4.764e-11 | main run done (lane B, 8 threads): lam 6.38654075970758625, 3 steps, factor 10298 s; gamma(384) - gamma(320) = +9.08e-11 |
| D 3.0425 M 384 | 9.475e-17 | 5.169e-11 | main run done (lane A, 10 threads): lam 6.40693939700212376, 3 steps, factor 7753 s; gamma(384) - gamma(320) = +1.087e-10 |
| D 3.0425 M 320 | 1.202e-16 | 9.858e-10 | main run done (lane A, 10 threads): lam 6.40693940146556180, 3 steps, factor 4806 s |
| D 3.026 M 384 (rn384) | 3.698e-13 (bar 1e-13: fails) | 5.174e-08 | main run done (lane A, rii.py 8259d1c4, `--newton 1 --compare --save`, sigma 7.3182): lam 7.27296811530247789, 8 steps, factor 16487 s, Newton |F| 3.698e-13 -> 1.015e-22 (dDelta +1.029e-16); last \|dlam\|/lam 1.2e-14 (tol 1e-13) |
| D 3.03 M 320 (p5y) | 6.422e-21 after the two Newton steps (`D3.03_M320_vsn_chk/`); before them 2.911e-09 (stored plan, `--match valley`, chart pilot rebuilt, `D3.03_M320_vs/`; own plan 1.320e-08; `--match out` 1.255e-16 in `D3.03_M320_out/`) | 5.012e-08 | main run done (lane B, rii.py 8259d1c4, `--newton 0 --match valley --plan stored` on the saved `D3.03_M320_vsn/p5y_valley_newton.npz`, sigma 7.0200, tol 1e-15, 8 threads): lam 7.0198260312473628176, gamma 0.14245367271905292294, 4 steps (changes -1.739e-04, -1.008e-07, -1.044e-12, -4.104e-17), factor 10517 s, whole job 14494 s, pivots 4.88e-05 .. 1.37e+08 (above t5's 1e6 cost line; the check is the contraction and the residual), residual 5.528e-19, last \|dlam\|/lam 5.85e-18 (passes 1e-15); lam - sigma -1.74e-04; Newton |F| 2.911e-09 -> 2.084e-12 (dDelta -1.397e-14, 1441 s) -> 6.422e-21 (dDelta -3.387e-16, 1411 s). I stopped the process (SIGSTOP) at 08:22:51 UTC to ask t5 and resumed it (SIGCONT) at 08:23:32: the log's "job rc 1" at 08:22:50 is the `timeout` wrapper leaving, and `rii.py` ran on alone and wrote its result (its own exit code and its max RSS were not recorded); chainB6.sh started job 6 at 08:23:12 on seeing the wrapper end, so both ran on lane B until 08:39 (step times 216 to 278 s, forecast 133). Forecast scored in `desk/forecast_D3.03_M320_vsn.md` |
| D 3.02 M 320 (nh) | 3.555e-22 | 3.309e-06 | main run done (lane A, rii.py 8259d1c4, `--newton 0`, `--tol 1e-15`, sigma 7.7787): lam 7.73542994031871805, gamma 0.12927529661768194, 9 steps, factor 7095 s, whole run 8608 s, max RSS 2.61 GB, residual 4.88e-20, last \|dlam\|/lam 4.2e-16 (passes 1e-15) |
| D 3.015 M 320 (nh3150r) | 1.380e-22 (`--match valley --plan stored`, `D3.015_M320_vs/`; own plan 2.067e-16) | 4.258e-05 | first run `--match out --plan stored` (`D3.015_M320_out/`, sigma 8.2356) KILLED 2026-12-13 03:59:32 UTC at step 6 by t5's order: factor 6327 s, pivots 2.83e-05 .. 1.08e+17, no contraction (lam 8.23560, 8.234505, 8.234803, 8.234921, 8.234787, 8.234790; corrections 10.8, 0.64, 0.11, 0.10, 0.22, 0.34); rerun `--match valley --plan stored`, sigma 8.2348, `--tol 1e-15`, no `--newton`: main run done (lane A, rii.py 8259d1c4, 10 threads, started 06:03:16 UTC, rc 0): lam 8.2354556114722077698, gamma 0.12142619026529309642, 5 steps (changes +6.568e-04, -1.161e-06, +6.970e-11, -2.235e-14, +8.998e-18), factor 6217 s, whole run 6852 s, max RSS 2.61 GB, pivots 2.83e-05..9.50e+02, residual 1.467e-24, last \|dlam\|/lam 1.09e-18 (passes 1e-15); lam - sigma +6.56e-04; forecast scored in `desk/forecast_D3.015_M320_vs.md` (lam missed: 8.23479 forecast, 8.235456 measured) |
| D 3.015 M 320 (nh3150f) | 5.135e-28 (`--match valley --plan stored`, `D3.015_M320_f/`; the stored plan is the state's own, 3218 steps) | 4.258e-05 | main run done (lane B, rii.py 8259d1c4, 8 threads, 11:30:10 to 14:50:00 UTC, `--newton 0 --match valley --plan stored`, sigma 8.2355, tol 1e-15, rc 0): lam 8.2354556114722078074, gamma 0.12142619026529309587, 4 steps (changes -4.438e-05, -5.332e-09, -2.160e-14, -4.687e-19), factor 11252 s, whole run 11990 s, max RSS 2.59 GB, pivots 2.83e-05..9.50e+02, residual 5.049e-27, last \|dlam\|/lam 5.7e-20; lam minus the inherited-plan reading above (job 4 rerun, 2366-step plan) +3.76e-17 (relative 4.6e-18), gamma -5.5e-19; check and control (`check.log`, `control.log`) run after the main run; forecast scored in `desk/forecast_D3.015_M320_f.md` |
| D 3.011 M 320 (nh3110) | 6.399e-07 | 2.058e-04 | replaced by nh3110r by the order of 17:23 |
| D 3.011 M 320 (nh3110r) | 6.399e-07 | 2.058e-04 | main run done, NOT converged (lane B, rii.py 8259d1c4, `--newton 3 --compare --save`, sigma 9.2365, tol 1e-13): stopped at the 16-step cap, lam 8.76032652578, residual 1.56e-12, factor 14397 s, whole run 25332 s, max RSS 4.08 GB; Newton |F| 6.399e-07 -> 3.955e-12 -> 3.456e-22 -> 1.125e-27; compare row -2.762e-11 (it holds the main tail, Aitken -2.2e-10); the reading is job 5b; log and jsonl in `D3.011_M320r/`, saved state in `D3.011_M320/` |
| D 3.011 M 320 (nh3110r_newton) job 5b | 1.125e-27 (`--plan stored`, `D3.011_M320b/`) | 2.058e-04 | main run done (lane B, rii.py 8259d1c4, `--newton 0 --plan stored --match valley`, sigma 8.7603, tol 1e-15, no `--compare`): lam 8.7603265255570814, gamma 0.11415099620803330774, 3 steps, factor 13937 s, whole run 14612 s, max RSS 2.57 GB, pivots 2.90e-05..1.67e+03, residual 2.468e-23, last \|dlam\|/lam 6.48e-16 (passes 1e-15); lam minus the lam before job 5's Newton steps (8.760326525805019) -2.479e-10 (relative -2.83e-11); this is the table's D 3.011 reading |
| D 3.011 M 320 (nh3110r) job 6 | 1.404e-09 (`--match valley --plan stored`, `D3.011_M320r_vs/`; `--match out` 8.760e-28 in `D3.011_M320r_out/`) | 2.058e-04 | main run done 2026-12-13 10:58 UTC (lane B, rii.py 8259d1c4, `--newton 0 --plan stored --match valley`, sigma 8.7603, tol 1e-15, 8 threads; started 08:23:12 by chainB6.sh when job 2's wrapper exited, so job 2's `rii.py` shared the lane until 08:39, and the weak-direction runs of `I1153-mm5/weak/` shared the machine from 09:17): lam 8.7603243937196820, gamma 0.11415102398684057, 3 steps, factor 8809.5 s, whole run 9324 s, max RSS 2.87 GB, pivots 2.90e-05..1.67e+03, residual 1.765e-23, last \|dlam\|/lam 5.0e-16 (passes 1e-15). Its lam is 2.132e-06 below job 5b's (relative -2.43e-7) and its gamma 2.78e-08 above (the same relative): the state is the one before job 5's Newton steps, so the gap is the plan or the state's |F| 1.404e-09 on this layout, not shown which. NOT the D 3.011 reading: that stays job 5b |
| D 3.01125 M 320 (nh31125r) job 7 | 8.432e-07 (fresh plan, `D3.01125_M320r/`) | 1.873e-04 | REPLACED by t5's order of 03:10 UTC: pilot.py `--replan --replan_all` run `nh31125f` in `I1153-mm5/seeds/` (forecast there), queued on lane A behind job 4 |
| D 3.0115 M 320 (nh3115r) job 8 | 2.237e-09 (fresh plan, `D3.0115_M320r/`) | 1.696e-04 | REPLACED by t5's order of 03:10 UTC: pilot.py `--replan --replan_all` run `nh3115f` in `I1153-mm5/seeds/`, behind `nh31125f` |

The crash logs of the earlier `rii.py` 65bdff00 (`StopIteration` at line 191, job rc 1) are `D3.026/`, `D3.026_M320/`, `D3.02/`, `D3.015/` and `D3.011/`; the new runs are in `D3.026_M384/`, `D3.03_M320/`, `D3.02_M320/`, `D3.015_M320/`, `D3.011_M320/` (nh3110, check only) and `D3.011_M320r/` (nh3110r). The nh3110r state is `I1153-dh610/nh/D3.0110/nh3110r_D3.0110_M320.npz`, sha256 `49e2ffde86ee818242b3380869e073c965938d1e01d3c4e06c0313adeca7f7de`.

D 3.04 against dh170's dense run of the same state (`I1274-dh170`, #1274 comment 7653239305): dense lam 6.5129236738517283914, block 6.512923673851728379051, difference 1.2e-17 (relative 1.9e-18).
