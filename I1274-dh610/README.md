# I1274-dh610: gamma by residual inverse iteration on the tilted state at D 3.043 (M 320)

Machine: dh610 (Fedora, i7-12700, 62 GB; beside the #1153 walk, 10 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274

Code: `hp/i1274/rii.py` of branch `feat/tilt-inward` at 0aa61ad79 (worktree `~/Source/choptuik-1274`, detached), hpkernel from
that worktree's release build (low-memory recipe, native), venv `~/Source/venv-1274` (Python 3.14.10).

## Input states

They are extracted with `git -C choptuik-large-d-raw show origin/main:<path>` and are not in this folder.

| use | raw path (choptuik-large-d-raw, origin/main c30abe6de) | sha256 |
|---|---|---|
| pilot, D 3.044375, tau-mapped M' 128, untilted | `I1072-dh370/states3/tmap_tmap_lowDhm_x0.000157-0.975_D3.0444_M384_L0.4_M160_s1.9635_L0.4_M128_s1.9635.npz` | a69e5705f4d6c51af092c43d5ec97c397dc7746c8ad78f566b3c867d17213e8e |
| main, D 3.043, M 320, tilted chart of i1153/pilot.py | `I1153-dh610/pilot/pilot_D3.0430_M320.npz` | 4ef5c2f20acf792d07ede4f2e215db84535d2cb83c7adbdee30075435a72b01c |

n (unknowns of the mode matrix): 11264 at M' 128, 28160 at M 320.

## Layout

- `desk/forecast.md`: forecasts, written before each step, and their scores.
- `pilot/`: step 1 (control through the same path), step 2's chart check is in `main/check*`.
- `main/`: steps 2 and 3.

## Runs

| step | what | files | result |
|---|---|---|---|
| build | hp release, low-memory recipe, native avx2, 53 min | `build.log` | hpkernel and multidouble from `~/Source/venv-1274`; `mode_jvp`, `mode_lu`, `mode_lu_solve` present |
| planted | `rii.py planted` and `--mutate=shift` | `planted.log` | 6.4e-16 (pass); the shift control fails at 7.4e-10 |
| 1 pilot | D 3.044375, M' 128, sigma 6.3318, 8 threads | `pilot/rii_m128.{jsonl,log,time,rc}`, `pilot/run_pilot.sh` | lam 6.3317291479938918259, 2.2e-15 from the root; LU 999 s; 3 steps; 2.16 GiB |
| 2 check | D 3.043 M 320, `--tilt --check_only`, and `--mutate=chart` | `main/check*.log`, `main/run_check.sh` | `chart pilot rebuilt`, \|F\| 1.08e-27; control 8.2e-10 |
| 3 main | D 3.043 M 320, sigma 6.38, `--tilt`, `--max_it 16`, `HP_DENSE_M_MAX=320` | `main/rii_m320.log`, `main/rss.log`, `main/STOPPED.md`, `main/run_main.sh` | stopped 10:46 UTC by the coordinator, still in the column phase after 1 h 59 min (RSS 1.43 GB); no lam. `main/STOPPED.md` |
