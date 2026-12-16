# I1295-mm5: bench of PR #1295, the tilted Taylor step by lane vectors, on mm5

Machine: mm5 (macmini-m5-pro, Apple M5 Pro, 18 cores, 48 GB, macOS 27.2.1, arm64).
Pull request: https://github.com/nmoinvaz/choptuik-large-d/pull/1295 (branch perf/tilted-lane-vectors, commit d1d5147d94eaa3d955e4240745c1a21a1b8e5b49).
Order: t5 m388 (2026-12-16 00:42 UTC).

- `build/`: the build of the PR into a new venv (`~/Source/venv-1295`, worktree `~/Source/choptuik-i1295`), as I1294-mm5 did for main 55e8acb2. `build/forecast.md` is written before the build starts.
- `bench/`: the five bench runs and the two compares (written after the walk pair ends).
- `forecast.md`: the bench forecast, written before the first run.
