# I1153-mm5/seeds: fresh-plan Newton re-solves of the D 3.01125 and D 3.0115 M 320 states (the low-D walk's seeds)

Machine mm5 (Mac mini M5 Pro, 18 cores, 48 GB). Issues: https://github.com/nmoinvaz/choptuik-large-d/issues/1153 (the walk) and https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (the mm5 runs; t5's order of 03:10 UTC replaced its jobs 7 and 8 by these).

Code: `hp/i1153/pilot.py` at 59e8fc156 (worktree `choptuik-1153w`, Python only), the kernel and `hpkernel` of the venv at 8259d1c46 (`feat/tilt-rii-main`, not an ancestor of 59e8fc156; 7 files of `hp/src` differ, none of them tested here beyond the cross-check below).

| folder | what | status |
|---|---|---|
| `chk_nh3110r/`, `chk_nh31125r/`, `chk_nh3115r/` | plan only (`--it_max 0`, 2 threads, nice 15): every segment replanned, state 0's |F| | done 2026-12-13 03:11 to 03:16 UTC |
| `nh31125f/` | D 3.01125 M 320, `--replan --replan_all --tol_step 1e-32 --hmax 0.05 --it_max 8 --tol 1e-26 --floor_cut 10 --threads 10` | done 2026-12-13 03:59:36 to 05:16:39 UTC, rc 0, converged: 3 calls, |F| 8.43e-07 -> 6.86e-12 -> 3.19e-21 -> 5.63e-28, final Delta 2.0841496735370308354, state `nh31125f/nh31125f_D3.011250_M320.npz` (sha256 $SHA) |
| `nh3115f/` | D 3.0115 M 320, the same flags | done 2026-12-13 05:16:39 to 06:03:02 UTC, rc 0, converged: 2 calls, |F| 2.24e-09 -> 8.75e-16 -> 1.54e-27, Delta 2.0879698649902436466, 4158 steps (2367 before), max RSS 2.71 GB; state `nh3115f_D3.0115_M320.npz` sha256 fac27e73832a8f1ff787b6ded19b5af9eb27cea9012e0b5a720f608b6d83bd0d; scored `forecast_nh3115f.md` |
