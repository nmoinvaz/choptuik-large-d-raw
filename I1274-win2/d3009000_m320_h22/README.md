# I1274-win2/d3009000_m320_h22: gamma at D 3.009 on the walk state W61, M 320, 22 nodes

Machine: win2 (Core Ultra 7 265K, 20 cores, 95 GB, Windows 11), beside the D 100000 job (not mine, untouched). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Order: t5 (nathans-macbook-air-m5-3/t5), hc m465 and m466, 2026-12-17. Recipe: `../../I1274-dh370/d3009500_m320_h22/` (`chain.sh`, `rule.py`, `gate.sh`), commands, flags and rules unchanged except the state, sigma and paths. The first rii.py run on Windows.
Forecast: `forecast.md`, written 2026-12-17 before any check line.

## Input

`I1153-mm5/frontier/h22/W61/nh309h22w_D3.0090_M320.npz` (raw be1ca290f or later; read at raw 1ad461902), 1046082 bytes, sha256 ffbbbe4a3467223cc94c8ab7ab83715acad82f0c446a12ab30db2b73fcb145f4 (checked before the run, equal to t5's prefix ffbbbe4a3467223c). Copy used: `C:/Users/nathan/Source/i1274-win2-work/states/nh309h22w.npz` (same sha256, in `probe_stop.txt`). The walk's own check: |F| 1.700e-27 on the stored plan, 2771 tilted steps, own plan 3459.

## Build (hp for rii.py)

My hpkernel of 2026-12-11 had no `Solver.mode_lu`, `mode_lu_solve` or `mode_jvp` (rii.py calls them; they came with f30f3057 and c45c8fea of 12 Dec), so t5 ordered a build (m466).
- Source: main 1a0cce9f, worktree `C:/Users/nathan/Source/choptuik-i1274` (on C:, since D: had 3.6 GB free), venv `C:/Users/nathan/Source/venv-i1274` (Python 3.14.10, `requirements.txt`, no multidouble package before the build).
- Recipe: `hp/build.sh` (`RUSTFLAGS="-C target-cpu=native"`), `CARGO_PROFILE_RELEASE_LTO=false`, `CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16`, `CARGO_BUILD_JOBS=1`, BelowNormal; `build_i1274.sh`, `build_i1274.ps1`, `build.log`, `build.err`, `memlog.txt`, `build.exit`. Free physical memory was to stay above 4 GB (it was never below 21.4 GB).
- Result: exit 0. Banner `hpkernel avx2 multidouble avx2` (build.sh also installed the multidouble Python package 7.2.0 at the commit hp/pyproject.toml names). Cargo `Finished release in 71m 23s`; the launcher's wall time 4304 s (14:29:39 to 15:41:24 UTC). Peak of the build processes (rustc, cargo, maturin, link) 3.53 GB working set (15 s samples).
- `Solver` has `mode_lu`, `mode_lu_solve`, `mode_jvp`, `newton_mixed`, `set_tilt`, `set_segs`.

## Run, and what changed from the dh370 recipe

- `chain.sh`: venv-i1274 and the worktree above (hp from main 1a0cce9f instead of 55e8acb2); state W61; sigma 9.08945; no `nice` and no `/usr/bin/time -v` (the launcher sets BelowNormal and records cpu and memory); `python -I rule.py`; `OPENBLAS_NUM_THREADS=OMP_NUM_THREADS=MKL_NUM_THREADS=1`. Output names `chk_{plain,stored,control}`, the main run `rii_m320_block` (`.jsonl`, `.log`) and `rii_newton.npz`. The checks, flags (`--tilt --check_only --sigma 0 --threads 10`, `--plan stored`, `--mutate=chart --plan stored`), the rule and the main command `rii.py run <state> --tilt --storage block --plan stored --sigma 9.08945 --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save rii_newton.npz` are as in dh370's.
- `run_i1274.ps1` replaces the systemd units: a detached launcher (as `full320.ps1`) that samples the process tree's working set, commit and cpu every 60 s into `memlog.txt`, applies `gate.sh`'s rules to `rii_m320_block.log` (step 1: stop if |F| is cut by less than 3x; step 2: stop before the factor if |F| is above 1e-26; its restart branch, when step 2 cut by at least 3x, is done by hand), and writes `gate.out` and `chain.exit`. `gate_dh370_systemd.sh` is dh370's gate, unchanged, for reference. Memory is alert-only.
- `rule.py` is dh370's, byte for byte.
- Launch slips (no effect on the run): `chain.sh`'s `sha256sum` line came out empty in `probe_stop.txt` (bad file descriptor under the redirect; the file was checked by hand before the run and again at 15:45 UTC, same sha256). `run_i1274.ps1`'s walk of the process tree lost the python run behind MSYS's `timeout.exe`, so at 15:45 UTC I stopped that launcher (powershell pid 34492; the chain and the python run were left running) and started `mon_i1274.ps1`, which finds the chain's processes by command line and does the same sampling and gate. `memlog.txt` shows the change ("monitor start"); its working set and commit before it are for the checks only.

## Checks (15:42 to 15:43 UTC, `checks.log`, `chk_*.log`)

| check | max abs F | seconds | forecast |
|---|---|---|---|
| plain (own plan) | 3.185e-25 | 52 | 5e-24 (1e-25 to 1e-22) |
| stored | 3.924e-25 | 18 | 5e-24 (1e-25 to 1e-22) |
| control (`--mutate=chart`, stored) | 4.142e-4 | 18 | 3.4e-4 (1e-5 to 1e-3) |

`rule.py`: `go stored 3.924e-25 control 0.0004142 plain 3.185e-25 (information)`; the main run started 15:43:33 UTC.

## Result (2026-12-17 20:39 UTC)

lam 9.089462219133499276, gamma = 1/lam 0.11001750993529408740 at D 3.009, M 320, tilted designed chart, state `nh309h22w_D3.0090_M320.npz` (W61), 22 nodes, plan stored, residual inverse iteration at sigma 9.08945 (1.72e-5 below lam), block storage. Three iterations (changes +1.222e-5, -2.275e-10, +6.2e-16 from sigma; 260.7, 209.3, 157.0 s), max abs M(lam)x / max abs x 1.542e-23. After two Newton steps (|F| 3.924e-25 (stored check) -> 4.198e-28 (2283 s) -> 4.634e-28 (2259 s), dDelta -2.670e-28 and +8.785e-31) lam moved by +4.314e-21 (gamma -5.222e-23) against the products at the state before them. Factor 12,331 s (pivots 2.19e-5 to 1.254e4, sign +0). Main run 17,719 s (15:43:33 to 20:38:52 UTC), exit 0; wall 17,863 s with the checks, python-tree cpu 167,945 s, peak working set 2.51 GB, peak commit 2.49 GB, free physical memory never below 23.5 GB (the launcher's samples). Files: `rii_m320_block` (jsonl rows), `rii_m320_block.log`, `rii_newton.npz` (the state after step 2, 1047070 bytes), `chain.exit`, `memlog.txt`, `gate.out`. Scored against `forecast.md`: one value far from dh370's W45 run, the converged residual (1.5e-23 against 5.8e-27), recorded there with no cause found.
