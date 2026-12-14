# I1153-dh170/h22fin: R1 and R2 of I1153-mm5/frontier/h22 finished to the floor

Machine: dh170 (i7-7700, 4 cores / 8 threads, AVX2, 32 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order: t5, hc 04:43+ UTC 14 Dec;
written 2026-12-14 08:03 UTC, before R2 starts.

Inputs, copied unchanged by `git show origin/main:<path>` from the raw-data repository (origin/main contains c313337fe):

| Run | D | Raw path | sha256 | State 0 \|F\| and Delta_str to match |
|---|---|---|---|---|
| R2 | 3.011 | `I1153-mm5/frontier/h22/R2/nh3110h22_D3.0110_M320_fail.npz` | bba7c4b6edf60a8a978785e63a4da18b01969353ee31a1e75022b4bc31604035 | 1.13e-16; 2.0803002094870903... |
| R1 | 3.0109375 | `I1153-mm5/frontier/h22/R1/nh3109375h22_D3.010937_M320_fail.npz` | f0b17323dd478ac138fa20f778c3f4f929b459258d68fd808482ec34bc037f96 | 8.7e-14; 2.0793332003707966... |

Code: main d96ad9d5 `hp/i1153/pilot.py` (+ `nleq.py` beside it), worktree `choptuik-h22` (detached). Kernel: the M9 venv
(`venv-kab-m9`: hp built from 9781a75f4, multidouble 9.0.0, multisolver 0.8.0, multishoot 9.0.0, low-memory build, native).
Commands, from the worktree root, nice 10 (R2 first; R1 when task 1274 job 2 ends):

    python3 hp/i1153/pilot.py <R_fail.npz> <raw>/I1153-dh170/h22fin/R<k> --tag fin3110h22 (R2) / fin3109375h22 (R1) --threads 4 --jac f64 --tol 1e-26 --accept 1e-20 --floor_cut 10 --it_max 4

No --D and no --Delta0: each continues at its own D from its stored state and plan.
Checks per call: state 0's |F| equals the input's to 2 digits; Delta within 1e-10 of the input's Delta_str. Pass: converged true in the json.
Files: `R1/`, `R2/` (json, jsonl, log, converged npz), `desk/forecast.md`, `run_R2.out`, `run_R1.out`.

Change (t5, hc 08:11 UTC 14 Dec): R1 is not started here; mm5 runs it. R2 runs on as started, and after it converges
I report and stop. `R1/` holds only the unchanged input.

## c: the 22-node re-solve of the 21-node M 320 row at D 3.012 (t5, hc ~09:32 UTC 14 Dec; written 2026-12-14 09:32 UTC, before it starts)

Input, by `git show origin/main:I1153-mm5/seeds/nh3120f/nh3120f_D3.0120_M320.npz` (raw-data repository), unchanged, as `c/in_nh3120f_D3.0120_M320.npz`
(Delta21 2.095524072992327, sha256 96e7f7d3ab19025287cbb14b1bc7b198b371beec4b102e696ddb90c553c88fde). Code and kernel as R2 (worktree `choptuik-h22` at d96ad9d5, M9 venv), nice 10, 4 threads
(R2 runs on its own 4; 8 busy threads on 4 cores / 8 hardware threads):

    python3 hp/i1153/node_half.py c/in_nh3120f_D3.0120_M320.npz c/start.npz --side horizon --threads 4
    python3 hp/i1153/pilot.py c/start.npz c --tag re3120h22 --threads 4 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8

node_half must pass N1-N3, else stop and report. Files: `c/`, `run_c_nh.out`, `run_c.out`, `desk/forecast_c.md`.
