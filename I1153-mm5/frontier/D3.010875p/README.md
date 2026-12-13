# I1153-mm5/frontier/D3.010875p: the held parabola from the close seeds at D 3.010875 (lane A of the 17:17 race)

Machine mm5 (Mac mini M5 Pro, 18 cores, 48 GB), terminal t56. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153

Order: t5, 17:17 UTC 2026-12-13 (hc). Build the start of D 3.010875 as dh610's `I1153-dh610/nh/frontier/build_point_main.sh` does (the
sign and zero controls must exit 1, the plain parabola must print a start; `--delta0 quad --hold_k 60`), with TAG nh310875p, Z1 nh3109375cf
(`../D3.0109375c/nh3109375cf_D3.010937_M320.npz`), Z2 nh3110f (dh610's, sha256 6c773147...315e45; mm5 copy `~/Source/i1274-scratch/states/Z1_nh3110f.npz`),
Z3 nh31125f (`../../seeds/nh31125f/nh31125f_D3.011250_M320.npz`), then the pilot on the built start as dh610's `pilot_point_main.sh` runs it, with
`--tol 1e-26 --min_cut 2 --it_max 8` and 10 threads. Its other stops stay dh610's (`--start_max 0.4 --gate_calls 3 --gate_F 1e-3 --floor_cut 10`).
Branch check at convergence: Delta within 1e-6 of Delta0 2.0783657248774486745200736926125732060933282014211; on a miss, report and keep the state.
If it converges and passes: `--replan --replan_all` re-converge.

Paths changed from dh610's (same code, other machine): venv-1274 for venv-main, worktree choptuik-1153m (b9389911, t5's rev; dh610's main is
b9064340b) for choptuik-main, `--refs ~/Source/raw-1274` for the raw clone (the build reads `I1067-dh610/series_D3.0475_M512_N12.npz` and
`I1153-mac/p3/pilot_predictions.csv` from it). The installed hpkernel is venv-1274's; no change to `hp/src` or `Cargo.toml` between 59e8fc15 and
b9389911. The build's own Delta0 is the parabola's (`--delta0 quad`).

Race: lane B runs the copy start from nh3109375cf at the same D (`../D3.010875c2/`). Verdict rule (t5): the race scores which start
converges; a held-parabola cut under 2 at call 1 means the close seeds do not rescue it, and the walk goes on by copy starts.

Files: `forecast_D3.010875p.md` (written before the build), `build.sh`, `chainA.sh` (the pilot chain), `run.out` (build log), `*_build.out`.

Result (17:56 UTC): ended at call 1 by `--min_cut 2`: |F| 1.344e-03 -> 1.260e-03 at lam 1/16 (cut 1.07), full max|dz| 2.49, smallest pivot 2.02e-05. Not converged; branch check
not applicable (d 6.7e-7 at the unconverged state); no replan.
