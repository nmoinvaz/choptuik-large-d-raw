# I1153-mm5/frontier/D3.010875c2: copy-start pilot at D 3.010875 from nh3109375cf (lane B of the 17:17 race)

Machine mm5 (Mac mini M5 Pro, 18 cores, 48 GB), terminal t56. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153

Order: t5, 17:17 UTC 2026-12-13 (hc). The walk's step is h 6.25e-5 from nh3109375cf (D 3.0109375, converged and replanned fresh, raw
`../D3.0109375c/nh3109375cf_D3.010937_M320.npz`) to D 3.010875, the point the h 1.25e-4 copy start (`../D3.010875c/`) could not reach.
Two starts race for the walk's predictor: this copy start (lane B) and the held parabola from the close seeds (lane A, `../D3.010875p/`).
Delta0 2.0783657248774486745200736926125732060933282014211 (t5: the parabola through nh3109375cf, nh3110f and nh31125f; march_rn's
quad gives the same to 2e-32). A secant start (`--prev`) is out (t5: |F| 1.12 on t5's Mac).

Tool: `hp/i1153/pilot.py` at worktree choptuik-1153m b9389911 (t5's rev; the copy-start code is the same as at 59e8fc15, and the installed
hpkernel of venv-1274 is the one both worktrees' sources describe: no change to `hp/src` or `Cargo.toml` between them), venv-1274, 8 threads.
Stops: `--tol 1e-26 --min_cut 2 --it_max 8`. Branch check at convergence: Delta within 1e-6 of Delta0; on a miss, report and keep the state.
If it converges and passes: `--replan --replan_all` re-converge, as for nh3109375c.

Files: `forecast_D3.010875c2.md` (written before the start check), `chk/` (start check, `--it_max 0`), `run.log` and
`nh310875c2_*` (the run), `chain.sh` (the launcher), `probe_stop.txt`.

Result (17:56 UTC): ended at call 1 by `--min_cut 2`: |F| 3.92e-02 -> 7.25e-02 at lam 1 (cut 0.54), max|dz| 9.10, smallest pivot 1.99e-05. Not converged; no replan.
