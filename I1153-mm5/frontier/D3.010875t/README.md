# I1153-mm5/frontier/D3.010875t: the tangent start at D 3.010875, solved by the pilot (step 2 of the 18:28 order)

Machine mm5 (Mac mini M5 Pro, 18 cores, 48 GB), terminal t56. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153

Order: t5, 18:28 UTC 2026-12-13 (hc). Step 1 is `../tangent/` (`tangent_start.py` from nh3109375cf, planted at D 3.011 and real at D 3.010875). Step 2 runs only if step 1 exits 0:
`pilot.py ../tangent/tan3109375_D3.010875_M320.npz . --tag nh310875t --threads 10 --tol 1e-26 --min_cut 2 --it_max 8`, with no `--D` and no `--Delta0` (the start is at D 3.010875
with the tangent's Delta). Delta bar 1e-6 against 2.0783657248774486745200736926125732060933282014211; after a pass `--replan --replan_all --tol_step 1e-32 --hmax 0.05 --it_max 8
--tag nh310875tr --tol 1e-26 --floor_cut 10`. Tool: `hp/i1153/pilot.py` at worktree choptuik-1153m 2a6d787fc, venv-1274.

Files: the forecast for this run is the second table of `../tangent/forecast_tangent.md` (written 18:31, before step 1); `chain2.sh`, `run.log`, `nh310875t_*`, `probe_stop.txt`.

Result: not run. Step 1 (`../tangent/`) failed at 19:11:45 UTC (exit 1), the condition of step 2.
