# I1153-macm3: the M 384 track of #1153 toward D 3.030

Machine: macbook-air-m3 (runner macm3, Apple M3, 8 cores, 24 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153.
Order: t5's hc tasks of 2026-12-05 (the build, then the job from dh610: the ladder D 3.038, 3.036, 3.033, 3.030 at M 384).
This folder is in the raw worktree ~/Source/choptuik-large-d-raw-i1153 (origin/main 9a82564c8, which holds the three inputs); the old clone
~/Source/choptuik-large-d-raw has uncommitted files of older runs and is not used. Pushes come from a separate worktree.

## Build
Code: worktree ~/Source/choptuik-i1153m3, detached at 41b8a50e (origin/wip/i1153-pilot-i1169: wip/i1169-stage plus wip/i1153-pilot).
A first build of wip/i1169-stage (8834de82) was stopped by hand at 02:56 UTC, after 5 min, on t5's change of branch (it lacks the tilted-chart
kernel): build_stopped_i1169-stage.log, build_rss_stopped_i1169-stage.log. Its compiled dependency crates were reused by the second build.
Venv ~/Source/venv-macm3-i1153: python3.14 -m venv (uv is not installed on this Mac), Python 3.14.3, requirements.txt, multidouble's Python package
uninstalled (none present in a new venv; hp/build.sh then installs the commit hp/pyproject.toml names, version 6.8.0). hpkernel is built from the
multidouble 6.9.0 crate (hp/Cargo.toml).
Command: build.sh (this folder): `bash hp/build.sh` under caffeinate -is, nice 10 and /usr/bin/time -l, with the low-memory recipe
CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 (AGENTS.md: same bits as fat LTO, which can need 24 GB).
Result (build.log, build_rss.log): exit 0, 02:56:30 to 03:04:55 UTC, 505.7 s wall, 1377 s user; largest process 8.42e9 bytes (7.84 GiB, time -l maximum
resident set size); sum over the build's process tree sampled every 15 s peaks at 7.25 GiB. Not a clean-cache time (dependency crates from the stopped build).
hpkernel.__file__ = ~/Source/venv-macm3-i1153/lib/python3.14/site-packages/hpkernel/__init__.py (hpkernel neon, multidouble neon).

## Log (UTC, 2026-12-05)
- 14:47-18:57: D 3.032 at M 384, A 2.5e-3, feeder to |F| < 1e-12 (run_feeder_3032.sh, m384/q384_D3.0320_M384.*): 3 calls, start |F| 2.986e-2, final 6.19e-13, 251 min.
- 18:58: Z1 replanned onto 2391 steps (m384/q384a_D3.0320_M384.*, rc 1 as expected); 18:59-19:00 probe of D 3.030 (m384/probeq384U_*): state 0 |F| 5.72e-2, finite.
- 19:00: run_chain_3030.sh (chain_q.py, ladder 3.030, A_last 2.5e-3, exit code in chain3030.exit); call 1 began 19:01:32.
