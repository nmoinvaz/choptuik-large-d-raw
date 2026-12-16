# I1295-mm5: bench of PR #1295, the tilted Taylor step by lane vectors, on mm5

Machine: mm5 (macmini-m5-pro, Apple M5 Pro, 18 cores, 48 GB, macOS 27.2.1, arm64).
Pull request: https://github.com/nmoinvaz/choptuik-large-d/pull/1295 (branch perf/tilted-lane-vectors, commit d1d5147d94eaa3d955e4240745c1a21a1b8e5b49).
Order: t5 m388 (2026-12-16 00:42 UTC).

- `build/`: the build of the PR into a new venv (`~/Source/venv-1295`, worktree `~/Source/choptuik-i1295`), as I1294-mm5 did for main 55e8acb2. `build/forecast.md` is written before the build starts.
- `bench/`: the five bench runs and the two compares (written after the walk pair ends).
- `forecast.md`: the bench forecast, written before the first run.

bench/run_bench.sh runs the five runs and the two compares of m388 item 3 (stop rule: a run that fails or times out ends the bench). It was tested before use with stub interpreters: the stop rule fires when a run's python fails, and HP_FFT_DMAT is set for branch_fft's command only and unset for the others. The compare command was tested on synthetic steps: identical steps exit 0, one ulp apart exit 1, and its own control (one ulp on the largest entry) fires.

`bench/run_old.sh` is t5's old_1 (m393 item 1): base_1's command on `venv-1274/bin/python` (same directory, same `bench_step.py`, same state, `--threads 6`), out `bench/old_1`. `bench/decide_venv.py DIR` applies t5's rule for the lanes' venv (old_1's `t_call` at most 0.9 of the mean of base_1's and base_2's gives venv-1274, else venv-1294), with controls `--mutate=slow` and `--mutate=none`. `bench/chain_m393.sh` runs old_1, the planchk (`I1153-mm5/frontier/h22/planchk/`) and the decision after the bench ends, and starts nothing on the walk. All four were tested with stubs before the bench's first run ended.
