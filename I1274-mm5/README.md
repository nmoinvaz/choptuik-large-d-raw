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

## Folders

- `pilot/`: the M' 128 control run.
- `D<D>/`: the main run of each state (`rii_block.jsonl`, `.log`, `check.log`, `control.log`).
- `desk/`: forecasts, `next_sigma.py`.
- `gamma_block.csv`: all D.
