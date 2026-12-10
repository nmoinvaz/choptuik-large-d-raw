# I1231-mm5e: round 5, D 3.04315 at M 512 on the tilted chart (#1153's pilot.py)

Machine: macmini-m5-pro (Apple M5 Pro, 18 cores, arm64), host nathans-mini.lan. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1231 (order from t5, 2026-12-10 18:17 UTC).

Code: main 8e42ee38a in worktree `~/Source/choptuik-i1231r5`, its own venv and `hp/build.sh` kernel (build log, time and
peak memory in desk/).

- `inputs/`: dh610's converged tilted M 384 state (I1153-dh610/pilot/pilot_D3.043150_M384.npz, blob 843196c6f)
- `tools/`: the seed builder
- `desk/`: predictions, checks
- `states/`, `out/`: the seed and the solve's output
