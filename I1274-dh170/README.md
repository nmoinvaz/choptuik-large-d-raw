# I1274-dh170: gamma by residual inverse iteration on the tilted state at D 3.04 (M 320)

Machine: dh170 (Fedora, 8 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274

Code: worktree `~/Source/choptuik-1274` at 0aa61ad79 (branch feat/tilt-inward), `hp/i1274/rii.py`. Build: hp release,
low-memory recipe (LTO off, 16 codegen units, target-cpu native, 6 jobs), venv `~/Source/venv-1274`, python 3.14.

## Inputs (not stored here; extracted with `git show origin/main:<path>`, raw main 3a18adbec)

| state | raw path | sha256 |
|---|---|---|
| pilot (D 3.044375, tau-mapped M' 128, untilted) | `I1072-dh370/states3/tmap_tmap_lowDhm_x0.000157-0.975_D3.0444_M384_L0.4_M160_s1.9635_L0.4_M128_s1.9635.npz` | a69e5705f4d6c51af092c43d5ec97c397dc7746c8ad78f566b3c867d17213e8e |
| main (D 3.04, M 320, tilted chart of i1153/pilot.py) | `I1153-dh610/pilot/p5s_D3.0400_M320.npz` | 42028a2d01ae1c8a892fdab561ee6d972ca3049d2d78bb00d06b7708255b73fd |

## Contents

- `pilot/`: control through the same path (sigma 6.3318).
- `main/`: chart check, its control, and the M 320 run.
- `desk/forecast.md`: forecasts written before the main run, scored after.
