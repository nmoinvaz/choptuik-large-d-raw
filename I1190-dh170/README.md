# I1190-dh170: the quad-double rows' sigma in sing_core.sigma_eff, planted test and real fits before and after

Machine: dh170 (Linux x86-64, i7-7700, `OPENBLAS_NUM_THREADS=1`), python 3.14.10, python-flint 0.9.0, FLINT 3.6.0.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1190. Run on 5 Dec 2026 (UTC).

Code: branch `wip/i1190` (head f112b379, two commits on main 24b2a3b2): `hp/sing_core.py` (sigma of a qd row = max(err, 1e-16)) and
`hp/sing_sigma_check.py` (the planted check). State B and A ran in a detached worktree at 24b2a3b2.

| path | what |
|---|---|
| `PLAN.md` | pass criteria, written before the planted run (03:25 UTC, file mtime), and the amendment after it (03:44) |
| `data_main.json` | the data file of `sing_data.py` from main's `delta_all.csv` and the pinned ladder records of I1098-mac-a |
| `planted/` | `sing_sigma_check.py` runs: `plain` (exit 0), `qd_fixed` (exit 1), `qd_err` (exit 0), `main_core` (main's `sing_core.py`, exit 1), `controls` |
| `before/`, `main/`, `fix/`, `err/` | `run_real.sh` outputs for states A (no qd rows), B (main, qd sigma 1e-16), C (fix) and D (qd sigma = err alone) |
| `SUMMARY.md` | the tables of the four states (`summarize.py`) |
| `qd_resid_{fix,qd_fixed,qd_err}.txt` | the qd rows' distance from the accepted fits, by source file (`qd_resid.py`) |
| `noise_real_main.log`, `qd_dev_vs_err.txt`, `res_diag_main_D16x.txt` | the rows' scatter, their deviation against their err, the residuals of main's fits |
| `run_real.sh`, `run_err.py`, `summarize.py`, `qd_resid.py` | the drivers; `run_real.sh HP_DIR OUT [args]`, `RUNNER=run_err.py` for state D |

Every spread is a range over the accepted fits of one run (an estimator range, not a bound).
