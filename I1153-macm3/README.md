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
- 2026-12-05 21:00 UTC: t5's desk check and order (hc 20:5x UTC): desk/resample_3030.md predicts the M 320 -> M 384 resampled seed's start |F| at 3e-3 (range 4e-4 to 2.5e-2), written before any solver run. m384/seed384_from320_D3.0300.npz = dh610's p5y_D3.0300_M320 resampled (desk/build_seed_3030.py; meta of q384a_D3.0320_M384_fail: plan 2391, iv 9, A 2.5e-3; 2-norm to call 1's state 5.4, call 1's step was 3.38). run_probe_V.sh (detached 21:00:11 UTC): at the start of call 3 it pauses the chain's pilot (SIGSTOP), probes the seed with --it_max 0 (tag probeq384V, out m384/probeq384V.out, status probeV.status), then continues the pilot (SIGCONT). t5's switch rule: switch to the seed only if the probe's |F| is 10x or more below call 2's reached |F|; the call 3 wall time includes the pause.
- 2026-12-05 22:42 UTC: the quadratic-start run for D 3.030 (run_chain_3030.sh, files m384/q384_D3.0300_M384.*, start m384/probeq384U_D3.0300_M384_fail.npz, state 2 m384/q384_D3.0300_M384_ckpt.npz) is a FAILED START, kept as evidence (t5): call 1 |F| 5.72e-2 -> 1.33e-2 (cut 4.32, lam 1, dz 3.38, piv 3.82e-5 / 1.67e5, 109.6 min), call 2 1.3253e-2 -> 1.3291e-2 (no cut, lam 1/128, dz 3.74, piv 3.83e-5 / 1.98e6, 106.3 min); the jump's cut rule stopped it (rc 1, chain3030.exit 1). Delta walked to 2.3131311513 (1.37e-4 below the M 320 solution's). The probe of the resampled seed (m384/probeq384V_*) gave |F| 1.11e-3; the solve from it runs as run_seed_3030.sh (started 22:44:21 UTC, tag q384s, exit codes seed3030.exit / seed3030r.exit).
- 2026-12-06 00:35 UTC: seed run call 1 (m384/q384s_D3.0300_M384.*, 22:45:08-00:35:07 UTC, 108.0 min): |F| 1.1093e-3 -> 7.156e-4 (cut 1.55), lam 0.25, dz 0.411, dDelta -6.92e-8, piv 3.824e-5 / 2.476e5, margin 1.3068e-4. The jump's cut rule (min cut 2) stopped it (rc 1, seed3030.exit 1); the state is q384s_D3.0300_M384_ckpt.npz, not converged. Nothing runs; waiting for t5.
