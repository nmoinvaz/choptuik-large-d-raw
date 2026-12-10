# desk/predict_D3.021: D 3.021 at M 384 on macm3, the race against dh170's call 1 (#1153; written 2026-12-10 03:54 UTC, before the build and before any call)

Premise check (t5's order says "the M 320 converged 3.021 state lifted to M 384"): no M 320 state at 3.021 exists in the raw repository (git ls-files: none; dh170's PREDICTION.md: "no M 320 solve at 3.021"). dh170's start is the parabola through the M 384 states 3.022, 3.024, 3.026 built by march_rn.py (header of PREDICTION.md); its command and log are not pushed (I1153-dh170/m384/ holds only PREDICTION.md, README.md and loo384.*). So I build the same start: march_rn.py --build from Z1 3.022 (I1153-dh610/rn384), Z2 3.024 (I1153-macm3/rn), Z3 3.026 (I1153-dh610/rn384) at D 3.021, code a449041d-equivalent (pilot.py and march_rn.py identical in my main cb6c9ab96 worktree), then pilot.py with march_rn's flags (--start_max 0.4 --gate_calls 3 --gate_F 1e-3, --tol 1e-12) and --min_cut 10 (t5's stop rule: a call cutting |F| by less than 10x ends the run). The built start can differ from dh170's in the last digits (other machine, other libm); its residual |F| is the check.

Predictions (dh170's PREDICTION.md numbers, with my wall time and pivots):
| quantity | prediction | range |
| start |F| | 0.019 | 0.011 to 0.035 (K3 1.25e6 x P3 1.5e-8) |
| tilted steps at the start | 2000 | 1950 to 2080 |
| first |dz| | 1.0 | 0.5 to 2.5 |
| |F| after call 1 | 1.0e-4 (cut 190) | 3e-5 to 1e-3 (cut 30 to 800) |
| call 1 cuts |F| by 10x or more | probability 0.8 | |
| calls to |F| < 1e-12 | 3 | 3 to 4 |
| Delta at convergence | 2.215345 | 2.215343 to 2.215347 |
| margin_min at the converged state | 5.5e-4 | 5.3e-4 to 5.7e-4 (stop below 2.8e-4) |
| smallest pivot in call 1 | 2e-5 | 1.7e-8 (as at 3.020, M 384) to 4.5e-5 (3.024, 3.028) |
| largest pivot | 3e5 | 1e5 to 2.5e6 |
| wall per call, 8 threads, this machine | 4000 s | 3800 to 4400 s |
| peak memory | 3 GiB | 2 to 5 GiB |
Wall basis: my M 384 calls at 3.024 took 4038 s and 4127 s (2051 steps, 8 threads), 3.028 3899 s and 4147 s; 2000 steps give 3900 to 4100 s. The build before the call: unmeasured, I guess 10 min (5 to 25). The 3.020 pivot 1.7e-8 at M 384 against 4e-5 at M 320 is the open question that this D can sharpen.
Cap: 14 h from the start of this run.
