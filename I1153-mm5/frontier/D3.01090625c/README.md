# I1153-mm5/frontier/D3.01090625c: copy start at D 3.01090625 (h 3.125e-5) from nh3109375cf (lane B of the 18:00 order)

Machine mm5 (Mac mini M5 Pro, 18 cores, 48 GB), terminal t56. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153

Order: t5, 18:00 UTC 2026-12-13 (hc), after the copy start at h 6.25e-5 (`../D3.010875c2/`) raised |F| by 1.85 at call 1. Half the step: nh3109375cf
(D 3.0109375, converged and replanned fresh, `../D3.0109375c/nh3109375cf_D3.010937_M320.npz`) copied to D 3.01090625 on its own plan and valley angle, with
Delta0 2.0788500876252843102322968155831369690311748051067 (t5: the parabola through 3.0109375cf, 3.011f and 3.01125f, Decimal; the same three give the 3.010875 value to every digit).

Tool: `hp/i1153/pilot.py` at worktree choptuik-1153m b9389911, venv-1274, 8 threads, `--tol 1e-26 --min_cut 2 --it_max 8`. Branch check at convergence: Delta within 1e-6 of
Delta0, a miss stops and keeps the state; after a pass `--replan --replan_all` (tag nh31090625cf).

Files: `forecast_D3.01090625c.md` (written before the start check), `chk/` (start check, `--it_max 0`), `chain.sh`, `run.log`, `nh31090625c_*`, `probe_stop.txt`.

Result (18:40:57 UTC): ended at call 1 by `--min_cut 2`: |F| 1.955e-02 -> 3.502e-02 at lam 1 (cut 0.558), full max|dz| 4.43, c 91.6, dDelta -1.59e-06, smallest pivot 1.99e-05.
Not converged. Json `rev` reads 2a6d787f, the code is b9389911's.
