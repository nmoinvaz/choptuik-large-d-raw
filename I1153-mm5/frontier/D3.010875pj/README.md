# I1153-mm5/frontier/D3.010875pj: --junk 8 on the held-build start at D 3.010875 (lane A of the 18:00 order)

Machine mm5 (Mac mini M5 Pro, 18 cores, 48 GB), terminal t56. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153

Order: t5, 18:00 UTC 2026-12-13 (hc), after both starts of the 17:17 race ended at call 1 (`../D3.010875p/`, `../D3.010875c2/`). The start state is the one
`../D3.010875p/` used (`nh310875ps_D3.010875_M320.npz`, the held parabola from nh3109375cf, nh3110f, nh31125f; |F| 1.344e-03, 2172 tilted steps, margin 5.9150e-04),
at D 3.010875 with Delta0 2.0783657248774486745200736926125732060933282014211. The one change is `--junk 8`: each Newton call removes from the step the
near-null centre directions without Delta content (of the 8 weakest right singular directions, those whose Delta component is below `--junk_delta_max`
1e-9, the default), `junk_call` of `hp/i1153/pilot.py`. It tests whether the weak directions without Delta content carry the overshoot (t5: F590 found 9% and 5%
of |dz|^2 in the weak six at dh610's failed starts, so t5 expects not).

Tool: `hp/i1153/pilot.py` at worktree choptuik-1153m b9389911, venv-1274, 10 threads. Other flags as in `../D3.010875p/chainA.sh`: `--it_max 8 --start_max 0.4
--min_cut 2 --gate_calls 3 --gate_F 1e-3 --tol 1e-26 --floor_cut 10`. A junk solve that converges is not a table row: if it converges, stop and report (no replan).
Report: the removed sigmas, dz_full against dz, lam, and the cut.

Files: `forecast_D3.010875pj.md` (written before the run), `chain.sh`, `run.log`, `nh310875pj_*`, `probe_stop.txt`.

Result (18:33:57 UTC): ended at call 1 by `--min_cut 2`: `--junk 8` removed no direction (all 8 weakest have Delta content above 1e-9; sigma 7.2e-7 to 1.7e-6), so the step is the plain step (dz 2.488,
lam 1/16, |F| 1.344e-03 -> 1.260e-03, cut 1.07). The test is vacuous at this threshold. Json `rev` reads 2a6d787f, the code is b9389911's (see forecast_D3.010875pj.md).
