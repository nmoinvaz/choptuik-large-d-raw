# I1231-mm5e: round 5, D 3.04315 at M 512 on the tilted chart (#1153's pilot.py)

Machine: macmini-m5-pro (Apple M5 Pro, 18 cores, arm64), host nathans-mini.lan. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1231 (order from t5, 2026-12-10 18:17 UTC).

Code: main 8e42ee38a in worktree `~/Source/choptuik-i1231r5`, its own venv and `hp/build.sh` kernel (build log, time and
peak memory in desk/).

- `inputs/`: dh610's converged tilted M 384 state (I1153-dh610/pilot/pilot_D3.043150_M384.npz, blob 843196c6f)
- `tools/`: the seed builder
- `desk/`: predictions, checks
- `states/`, `out/`: the seed and the solve's output

## Result (2026-12-10 21:11 UTC)

D 3.04315 M 512 converged on the tilted chart: Delta 2.43159074178308658124, |F| 2.2e-28, change from dh610's M 384
-9.044e-13, 4 calls, 8915 s, peak 6.5 GB. Predictions against results: `desk/result_D3.04315_M512.md`.
D 3.04335 is not run here (t5, 2026-12-10 19:32 UTC: dh170 takes it, folder I1231-dh170d).
- `out/`: the pilot's log, json, jsonl, checkpoint, converged state `pilot_D3.043150_M512.npz`, `mem.log` (30 s samples)
- `desk/floor_cut_check.txt`, `desk/seed_selftest.txt`: the checks and their controls

## Series tails of D 3.04315 (t5's order, 2026-12-10 21:16 UTC)
`tools/tails_pilot.py STATE.npz OUT.json`: lowD_dd.tails (max over the last 3 orders of the scaled series terms) on the state's own tilted chart,
built by `pilot.Chart` from the state's meta (plan, iv 9, A, kappa; main 8e42ee38a), plus |F| recomputed on it. The control reads the same state at ks 40.
| state | tail_c | tail_h | recomputed max abs F | stored | control (ks 40) tail_h |
|---|---|---|---|---|---|
| out/pilot_D3.043150_M512.npz (kc 100, ks 250) | 1.1e-44 | 5.8e-58 | 2.2068537897953356e-28 | 2.2068537897953356e-28 | 3.0e-9 |
| inputs/pilot_D3.043150_M384.npz (kc 100, ks 250) | 2.3e-49 | 3.8e-65 | 9.05e-17 | none stored | 1.5e-10 |
Files: `out/tails_D3.043150_M512.json`, `out/tails_D3.043150_M384.json`.
