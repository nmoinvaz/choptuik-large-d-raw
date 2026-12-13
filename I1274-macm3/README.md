# I1274-macm3: gamma by residual inverse iteration on the tilted state at D 3.035 (M 320)

Machine: macm3 (Apple M3, 4 performance + 4 efficiency cores, 24 GB), session `choptuik-macm3-i1274-me`.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274

Code: branch `feat/tilt-inward`, `hp/i1274/rii.py`, worktree `~/Source/choptuik-1274` (read-only): 0aa61ad7 for the dense pilot
and the chart check, 65bdff00 (block storage, multishoot facbf80) for the block pilot and the main run.
Build: venv `~/Source/venv-1274` (Python 3.14.3; uv is not installed here, so `python3.14 -m venv` and
`pip install -r requirements.txt`), hp release build with the low-memory recipe (LTO off, 16 codegen units, native CPU).

## Input states (read from `origin/main` of this repository, not copied into this folder)

| role | raw path | sha256 |
|---|---|---|
| pilot, D 3.044375, tau-mapped M' 128, untilted | `I1072-dh370/states3/tmap_tmap_lowDhm_x0.000157-0.975_D3.0444_M384_L0.4_M160_s1.9635_L0.4_M128_s1.9635.npz` | `a69e5705f4d6c51af092c43d5ec97c397dc7746c8ad78f566b3c867d17213e8e` |
| main, D 3.035, M 320, tilted chart of i1153/pilot.py | `I1153-dh610/pilot/p5x_D3.0350_M320.npz` | `643f4562b545e1e74343c3f8515709f8c29f4c7141d51f6e1c12777ce8ae8f51` |
| D 3.022, M 384 (refused by rii.py) | `I1153-dh610/rn384/rn384_D3.0220_M384.npz` | `9f6381fac3bb80d52dd68dcc3842bec478f1c76a7b478becedc998ddeef4de8f` |
| D 3.022, M 320 (refused by rii.py) | `I1153-dh610/march/mq_D3.0220_M320.npz` | `a3921ca94b490540fad38749e2da78ddd2506f6acb6253ede56447622c4cd2cf` |
| control root | `I1078-win2/root_m128.jsonl` (lam 6.331729147993894) | `6b85a60ddd1df17f59e64006879682bffb8533faabf578886a2cd1910bcf80c1` |

## Layout

- `desk/forecast.md`: forecasts written before the main run, scored after it
- `pilot/`: step 1, the control through the same path (untilted, tau-mapped, M' 128): `rii_m128` (dense, 0aa61ad7) and
  `rii_m128_block` (`--storage block`, 65bdff00), each with its `.log`
- `main/`: `check.log` (chart check and its `--mutate=chart` control, D 3.035, M 320), `rii_m320.log` (the dense run, which
  stopped at the M 128 dense guard before its factor), and `rii_m320_block` with its `.log` (the D 3.035 run)
- `d3022_checks_65bdff00.log`: the D 3.022 chart checks, which `rii.py` 65bdff00 refused (`StopIteration` at line 191: the states'
  valley is [0.005, 0.02]); no |F|, no run
- `d3022_checks_f73f0013_stopped.log`, `d3022_checks_8259d1c4_stopped.log`: checks at f73f0013 (|F| 4.111e-12 read, its Newton step stopped
  at 28 min by the order to use `--save`) and at 8259d1c4 (stopped after 2 min: the main run's first phase is the same Newton step)
- `d3022_m384/`: D 3.022 M 384 (`I1153-dh610/rn384/rn384_D3.0220_M384.npz`): `check_mutchart` (control), `rii_m384_block` and `.log` (main
  run, `--newton 1 --compare --save --tol 1e-15`), `rn384_D3.0220_M384_newton.npz` (state after the Newton step)
- `d3022_m320/`: D 3.022 M 320 (`I1153-dh610/march/mq_D3.0220_M320.npz`): `check_mutchart`, `rii_m320_block` and `.log` (main run,
  `--newton 2 --compare --save --tol 1e-15`), `mq_D3.0220_M320_newton.npz` (the state after the second Newton step)
- `desk/forecast_D3.022.md`: forecasts for both D 3.022 jobs, with the amendments written before the main run
