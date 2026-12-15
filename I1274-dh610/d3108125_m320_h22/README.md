# d3108125_m320_h22: gamma at D 3.0108125, M 320, by residual inverse iteration (rii.py) on mm5's 22-node walk state W3 (#1153)

Machine: dh610 (Fedora 45, i7-12700, 12 cores / 20 threads, 62 GB), beside the #1153 pilot of D 3.0145f (10 threads), which keeps priority. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (runner t2t).
Order: t5 (nathans-macbook-air-m5-3/t5), hc 2026-12-15 about 01:2x UTC: the recipe of `I1274-dh370/d3108750_m320_h22/` (README, chain.sh, gate.sh, rule.py; rule.py copied unchanged, chain.sh and gate.sh changed only in the state, D, sigma, paths and the unit name) at D 3.0108125.
Written 2026-12-15 01:27 UTC by t2t, before any check line; `forecast.md` the same.

## Input

`I1153-mm5/frontier/h22/W3/nh3108125h22w_D3.010813_M320.npz` (raw 806de6d01; converged, |F| 5.54e-28, 5 calls, 9946 s; D 3.0108125 (the file name rounds it to 3.010813), M 320, 22 nodes, 2431 tilted steps in the valley, Delta 2.07739356913652).
sha256 8cf30f53c217710a40ea0b3768930fba7c347180e7c8f3e42c3811fcb6ee6c63 (copy in the work dir: `~/Source/i1274-dh610-work/states/nh3108125h22w.npz`).

## Build and settings

Scripts (`hp/i1274/rii.py`) from main a7141fb1, worktree `~/Source/choptuik-1274-h22` (detached, fresh). Kernel: venv `~/Source/venv-1284`, hpkernel 0.1.0 (avx2) built from main 937cee01c on 2026-12-14 (the `.so` of 12:23 UTC, multishoot 10.1.0, multidouble crate 10.0.0, multisolver 0.9.0; Python multidouble 7.2.0, python-flint 0.9.0, numpy 2.5.4, scipy 1.18.1). `git diff 937cee01c a7141fb1 -- hp/src hp/Cargo.toml hp/Cargo.lock hp/pyproject.toml hp/build.sh hp/i1274` is empty, so the kernel's sources and the scripts are those of a7141fb1. Not rebuilt for this run.
`nice -n 10`, `timeout 48h` on the main run, 10 threads as ordered (the pilot of 3.0145f holds 10 more of the 20).
Checks (`--tilt --check_only --sigma 0 --threads 10`): `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`); then `rule.py` (go: stored at most 1e-14 and control above 1e-10; plain is information). A no-go stops the chain.
Main run: `rii.py run <state> --tilt --storage block --plan stored --sigma 8.7890 --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save run_newton.npz`.
sigma 8.7890: lambda at 3.01090625 is 8.77455 and rises about 4.8e-3 per 3.125e-5 step down in D (t5), three steps: lambda near 8.78895, so sigma sits 5e-5 above it.
Gate (gate.sh, a second unit): after each Newton line, max abs F above 1e-26 stops the run before the factor.
Units: chain-h22-1274-dh610 (chain.sh), gate-h22-1274-dh610 (gate.sh), stamps-h22-1274-dh610 (stamps.sh).

Files: forecast.md, chain.sh, gate.sh, stamps.sh, rule.py, checks.log, chk_*.log, probe_stop.txt, run.log (with /usr/bin/time -v), run.jsonl, run_newton.npz, stamps.log.

## Result (2026-12-15 18:06 UTC, main exit 0)

lam 8.788877581779409213707836, gamma 0.1137801716652808940594596 (4 steps from sigma 8.7890, residual max|M(lam) x| / max|x| 9.179e-25); compare step lam(after) - lam(before) +2.899e-21. Factor of M(sigma): pivots 2.86e-05 to 1.37e+03, 34,807 s of run time (38,514 s on the log's clock with the 3,707 s pause). Wall 16:34:26, peak 3.40 GB. The records are in `run` (the file list's run.jsonl). Scored forecast: forecast.md. Raw commit: see the push after this edit.
