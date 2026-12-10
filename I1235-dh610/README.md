# I1235-dh610: D 32000 on the true residual (joint release h15-h23, new pc 23, GCR stopped on the true residual)

Machine: dh610 (Fedora, i7-12700, 20 threads, 62 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1235

Recipe: dh170's D 20000 run (`I1235-dh170`, result D20000/result_1235.md, handover HANDOVER_D32000.md), as it is, at D 32000.

| item | value |
|---|---|
| code | hp at `63076f180141dbd4e2b45ec8f985309350017621` (origin/wip/i1222), worktree `~/Source/choptuik-1235`, native release build (fat LTO) into `~/Source/venv-1235` (python-flint 0.9.0, numpy 2.5.4, scipy 1.18.1, multidouble 5.1.0 at the commit of hp/pyproject.toml) |
| start state | `I1098-dh610/ladder/D32000/tail/release_ls_h15_D32000.0000_step.npz`, blob cb2ee794755407977b6e17694f4e7bec8942fb95 (checked on the copy `~/scratch1235/start/`) |
| control state | `I1098-dh170/ladder/D10000/tail_a/release_ls_h13_D10000.0000.npz`, blob d129c179af0632dd98bdcb2a953b3ac55a70c4f0 (the handover's; the 00374a43 that dh170's criteria.md names is the hash of the state that `trueres` reads from the control's step_final.npz, `control/trueres.jsonl`, not this file's blob) |
| threads, nice, cap | 8, 10, 14 h from the first start (`D32000/cap_start.txt`) |
| memory | alert-only watch (`mem.log`, `mem_alert.txt` at MemAvailable below 6 GB); nothing is killed |

Files: `criteria.md` (criteria, pass bar, predictions: written before any run), `env_1235.sh`, `control_d10000.sh`, `run_d32000.sh`,
`trueres_d32000.sh`, `check_1235.py` (dh170's, unchanged), `build/` (build script, memory and wall), `control/`, `D32000/`.
