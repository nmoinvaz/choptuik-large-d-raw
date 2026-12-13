# I1274-dh370: growth rate lam of the tilted designed-chart states at D 3.024, M 384 and M 320 (residual inverse iteration, block storage, one Newton step)

Machine: dh370 (Fedora 45, i7-8700, 6 cores / 12 threads, 31 GB), runner t2b for coordinator t5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Moved from dh170 (its jobs 3 and 4). Code: worktree `~/Source/choptuik-1274`, origin/feat/tilt-inward 8259d1c4, python `~/Source/venv-1274` (hpkernel built with the low-memory recipe, `build.log` in `desk/`), run with `nice -n 10`, `--threads 6`, `timeout 48h`.

Inputs (sha256):
- `I1153-macm3/rn/rn384_D3.0240_M384.npz` a309965a4e200c896de9091a1aefc38c43d5c1db1c72a792e85e28d80bd84dcb
- `I1153-dh610/march/mqr_D3.0240_M320.npz` 9596fc7019254b0375ab57db6431e6263a0f5d4d5ef32a47b4ec2894163e555a

Folders: `D3.024_M384/`, `D3.024_M320/` (check and control logs, run jsonl and log, `*_newton.npz`), `desk/` (forecasts, scripts, build log).

Status at the first push (2026-12-13 08:2x UTC): job 1 (D 3.024 M 384) finished, `D3.024_M384/run.jsonl` and `run.log` hold its result (lam 7.4144273502370846268, gamma 0.13487218267342303636, rows: factor, steps, Newton step), `rn384_newton.npz` is the saved Newton state. Job 2 (D 3.024 M 320) runs in the live folder and is pushed at its end.
