# I1177-win2: criteria for the rerun of the pilot's B3 and B4 (#1177)

Machine: win2, runner t2b; order: t5's hc of 5 Dec 2026 (after the pilot, `I1177-mm5`). Desk work and synthetic data only: no solve, no sv.py run, no hp build.

- `criteria_rerun.md`: (1) sigma_Delta for mixed modes and its kind of error bar, (2) the planted fold test for the pilot's grid with its pass rule and controls, (3) B1 to B5 restated with thresholds. Pushed at 03:47 UTC, `b3deeed0c`. Two addenda after the planted test's first two runs: the registered control C2 did not fire, its amendment C2' did not either, and C2' is dropped with the reason (the fit is nearly blind to the point nearest W; R reads it).
- `planted_fold_1177.py REPO [--mutate=sign]`: the planted test through `hp/i1087/held_control.fold_fit` on synthetic worlds; `planted_fold_1177.out` (final: PASS), `planted_fold_1177_mutate_sign.out` (the control: P1 fails as required), `planted_fold_1177_run1.out` and `_run2.out` (the two earlier runs, kept), `planted_fold_1177_mutate_sign_run1.out`.
- `planted_fold_1177.py` now takes `--grid=D1,D2,...` (family M, the pilot's measured bump, is skipped for another grid); the default output is unchanged (`planted_fold_1177_final.out` equals `planted_fold_1177.out` apart from the info lines' text). A trial on the grid 250, 254, 257, 258.5, 259.5, 259.9, 263 also passes (P1 largest 0.87, P2 smallest 10.8, C1 fires), not as a registered result.

## 5 Dec 06:58 UTC: the first launch of the rerun was seeded wrongly

`rerun_failed_m48seeds/` holds the first launch (03:59 UTC): the guess was seeded from the pilot's M 48 tail states, and `form_s_lastnode.py` reads M 32
layouts only (`M = 32`), so both guesses looped on garbage for 2 h 52 min and were stopped at 06:51 UTC (`job rc 3`, "no guess"). The relaunch (06:51:58 UTC)
uses the pilot's M 32 final states `rls13/release_ls_h13_D*.npz` (blobs in `inputs_m32_blobs/blobs.txt`, equal to the pilot's); `run_point_win2.sh` is the relaunch's
script. `predicted_times.md` has each step's predicted time, and `watch_stages.sh` reads the logs at twice that.
