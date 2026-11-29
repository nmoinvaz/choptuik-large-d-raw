# I1115-win: R4 roots of #1115 (refined R0, R1, K25 at k_c 127, D 23)

Machine: the laptop (winb, surface-laptop-4, Windows 11, i7-1185G7 4 cores / 8 threads, 32 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1115 (a subagent's issue; this folder holds only the laptop's three det M roots, run for it on t5's order).

Written before the run, 2026-11-28 23:07:12 UTC. Nothing of this order had been run when this was written. Run beforehand, read-only: the input blobs and the code pins below.

## Order (t5, nathans-macbook-air-m5-3/t5, hc of 2026-11-28)

R4's three det M roots at k_c 127, D 23, for the refined states R0, R1 and K25 (#1115). The three commands are the #1115 subagent's, run as written and nothing else. 3 threads, one per root, BelowNormal, started outside the terminal by WMI `Win32_Process.Create` of a .cmd. Cap 16 h per root. Exit codes: 0 (tol) and 4 (maxev, or a non-robust interior point; the bracket is still valid) are results; 3 (the state did not rebuild its saved system) stops that root and is reported; 2 (refused, no robust sign change at the ends) gets one rerun with the bracket 0.02 0.25, output `root_<t>_wide.jsonl` and `.log`.

## Inputs (`in/`, from `origin/main:I1115-macm3/r4/` of this repository, raw-data commit 9a0eea7c5 was `origin/main` at the fetch)

Extracted with `git show` in cmd.exe (no PowerShell redirect), checked with `git hash-object --no-filters` on the files on disk. All six equal the expected blobs.

| file | blob | κ | map steps |
|---|---|---|---|
| r0ref_it1.npy | ee37b6d6a18119b9e57ad7aff933502a7f98a153 | 0.7 | 4179 |
| r0ref_it1.map.json | df72f0f901619971229c5ab8fa2ecf00635a856c | | |
| r1ref_it1.npy | 662f15deabf91808cfd674958422118175f8b817 | 0.5 | 5847 |
| r1ref_it1.map.json | e350a837c81ae6d9f5cb799bd4fb2521286a95dc | | |
| k25ref_it1.npy | b5ec784ad4809f5e89bc064736f45f470cb58a1e | 0.25 | 11687 |
| k25ref_it1.map.json | 7905bf265a162381237352b43a8249d9779c755d | | |

## Environment (the one that ran #1112 (iii) and (iv))

- cwd `C:\Users\nathan\Source\choptuik-i1111\solver\matter`, worktree at 0ee1d95d (`wip/i1101-weakdir`). Its nine solver files (`i1101_weakdir.py`, `d18_secant.py`, `ell_b12rs.py`, `ell_fastm.py`, `ell_ddm.py`, `dss_ell.py`, `ell_dd.py`, `ddnp.py`, `ell_fastdd.py`) equal the pins of #1112's driver (the committed blobs; the working tree is CRLF, `core.autocrlf=true`, and the LF-normalized files hash to the same blobs).
- Python `C:\Users\nathan\Source\venv-md510\Scripts\python.exe` (3.14), Rust block 12 from `ellrs` at `C:\Users\nathan\Source\i1102_1025\site` (`ellrs.cp314-win_amd64.pyd` ddd5a082, `__init__.py` 76c7cfbc: the pins of #1112), `PYTHONPATH` set to that site.
- `OPENBLAS_NUM_THREADS=1`, `MKL_NUM_THREADS=1`, `RAYON_NUM_THREADS=1`, `D18_DIR=C:\Users\nathan\Source\choptuik-i1111\solver\matter`.
- Launch: `go_<t>.cmd`, `conhost.exe --headless cmd.exe /c <file>` by `Win32_Process.Create` with PriorityClass BelowNormal; the .cmd uses `start /wait /belownormal /b`. A trial of this route (a python child that exits 4) gave BelowNormal on the whole chain and `%errorlevel%` 4.
- The cap: `run_capped.py` (the file of `I462-win/run_capped.py`, blob c1e78b30115d) kills the tree at 57600 s and exits 124; otherwise it returns the command's exit code. The ordered commands run under it, with their redirects unchanged. A wide rerun gets its own 57600 s.

## Commands (ordered; `<I1115-win>` is this folder's path in the push worktree `choptuik-large-d-raw-754`)

```
python -u i1101_weakdir.py root <in\r0ref_it1.npy>  0.02 0.08 root_r0ref.jsonl  --tol=1e-6 --b12=rust --b12_threads=1 > root_r0ref.log  2>&1
python -u i1101_weakdir.py root <in\r1ref_it1.npy>  0.06 0.14 root_r1ref.jsonl  --tol=1e-6 --b12=rust --b12_threads=1 > root_r1ref.log  2>&1
python -u i1101_weakdir.py root <in\k25ref_it1.npy> 0.10 0.22 root_k25ref.jsonl --tol=1e-6 --b12=rust --b12_threads=1 > root_k25ref.log 2>&1
```

Each .cmd also writes `root_<t>.start`, `.end` (UTC, from the clock) and `.exit` (the exit code).

## My estimates (not part of the order)

- Memory: about 2.6 GB per root at its peak (t5), 8 GB for the three; 20.9 GB free at the start.
- One evaluation on macm3 took 1185 s at 8351 steps on one thread (#1115 comment). On this laptop at 4 threads #1112 took 870 to 990 s at 4179 steps and 1670 to 1900 s at 8351 steps. At one thread and with three jobs on 4 cores I expect 1.5 to 2.5 times the 4-thread time, scaling with the step count: R0 about 25 to 40 min, R1 about 35 to 55 min, K25 about 70 to 110 min per evaluation.
- With 8 to 12 evaluations per root: R0 about 4 to 8 h, R1 about 5 to 11 h, K25 about 10 to 20 h, so K25 may reach the 16 h cap (exit 124, reported as it is).
- Other load on the machine at the start: four `python.exe` of another project (`negative-mass-venv314`, not mine, left alone), CPU about 33%.

## Expected outputs

`in/` (6 files), this README, `go_*.cmd`, `run_capped.py`, `root_r0ref.jsonl` and `.log`, `root_r1ref.jsonl` and `.log`, `root_k25ref.jsonl` and `.log`, the `.start`, `.end` and `.exit` files, and `_wide` files only where a bracket is refused.

## Results

**Status: stopped by the coordinator at 2026-11-29 02:40:02 UTC (date -u) because R3 failed its bar, so R4 stops by its rule (t5's hc). The last bracket reached by r0ref is [0.03498106371373297 (+1), 0.04892302003002495 (-1)], width 1.394e-02, all six evaluations robust. No root was determined and no final record was written.** r1ref and k25ref had been refused at the first line (exit 3, below); nothing is running.

Pushed 2026-11-29 02:40:47 UTC.

Started 2026-11-28 23:07:39 UTC (WMI, one launch call each; README first pushed 23:07 UTC, raw dbd1dbba1). The first log line of each root, at 23:07:50 to 23:07:56 UTC:

| root | steps | \|F\| rebuilt here (float64) | \|F\| saved | difference | the tool's bar (1e-2) | log line | exit |
|---|---|---|---|---|---|---|---|
| r0ref | 4179 | 3.1961604061e-10 | 3.1991637176e-10 | 9.4e-4 | pass | the saved system | killed at 02:40:02 UTC (no code captured) |
| r1ref | 5847 | 3.3055390335e-10 | 3.1316741088e-10 | 5.5e-2 | **fail** | NOT the saved system | 3 |
| k25ref | 11687 | 3.4427328972e-10 | 3.1141262354e-10 | 1.06e-1 | **fail** | NOT the saved system | 3 |

- **r1ref and k25ref stopped at once, exit 3, by the order** ("the state did not rebuild its saved system. Stop that one and report"). No evaluation ran, `root_r1ref.jsonl` and `root_k25ref.jsonl` do not exist, and no wide rerun applies (that is for exit 2). The saved |F| is the float64 residual on the Mac (`bands.F64` of the map.json, 3.1317e-10 and 3.1141e-10); the Windows rebuild of the same state on the same map gives a residual 5.5% and 10.6% larger. In quadrature the excess over the saved value is 1.06e-10 (r1ref) and 1.47e-10 (k25ref), the size of the weak band (about 1e-10). The cause is not determined: nothing else was run. AGENTS.md records that a computed plan's libm `pow` differs between macOS and Windows; whether that or the BLAS kernels cause it here is open.
- **A slip in my launchers:** `echo %RC%> file` with RC 3 is `echo 3> file`, which redirects handle 3 and writes nothing. The `.exit` files of r1ref and k25ref were empty; I replaced them after the fact with the line they now hold (the code is inferred from the source, line 1007, not read from the process). The `go_*.cmd` here are the ones that ran. r0ref's `.exit` is not from the .cmd either: the .cmd was killed with the tree, so it wrote no `.end`; a watcher on the process handle read no exit code from the killed process (its output was empty), so the file says that and the stop time.
- The 3 threads of r1ref and k25ref were free from 23:08 UTC; r0ref ran on its one thread until it was stopped.

### r0ref's evaluations (23:07:39 to 02:40:02 UTC, 12743 s; `root_r0ref.jsonl`, `root_r0ref.log`)

Hybrid sign of det M, robust in every row, tol 1e-6 not reached. Seconds are each evaluation's own time (1659 to 2033 s, 28 to 34 min against my estimate of 25 to 40 min); the seventh evaluation had run 1681 s when the tree was killed and is lost.

| # | λ | role | sign | ln\|det\| | dln | seconds |
|---|---|---|---|---|---|---|
| 1 | 0.02 | lo | +1 | -3895.8601496239 | 7.88e-07 | 1874 |
| 2 | 0.08 | hi | -1 | -3902.5336118976 | 1.32e-06 | 1924 |
| 3 | 0.07992425485493186 | interior | -1 | -3902.5270033541 | 1.32e-06 | 2033 |
| 4 | 0.04996212742746593 | interior | -1 | -3901.0847841335 | 2.47e-06 | 1799 |
| 5 | 0.03498106371373297 | interior | +1 | -3898.4882434726 | 1.28e-06 | 1756 |
| 6 | 0.04892302003002495 | interior | -1 | -3901.2284320011 | 2.89e-06 | 1659 |

The sign is +1 at 0.02 and 0.03498 and -1 at 0.04892 and everywhere above, so the bracket went from width 0.06 to 0.0139 in four interior evaluations. The root lies in [0.03498, 0.04892]; nothing here estimates it more closely, and it is not a result.
