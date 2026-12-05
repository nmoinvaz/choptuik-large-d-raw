# I1177-win2: criteria for the rerun of the pilot's B3 and B4 (#1177)

Machine: win2, runner t2b; order: t5's hc of 5 Dec 2026 (after the pilot, `I1177-mm5`). Desk work and synthetic data only: no solve, no sv.py run, no hp build.

- `criteria_rerun.md`: (1) sigma_Delta for mixed modes and its kind of error bar, (2) the planted fold test for the pilot's grid with its pass rule and controls, (3) B1 to B5 restated with thresholds. Pushed at 03:47 UTC, `b3deeed0c`. Two addenda after the planted test's first two runs: the registered control C2 did not fire, its amendment C2' did not either, and C2' is dropped with the reason (the fit is nearly blind to the point nearest W; R reads it).
- `planted_fold_1177.py REPO [--mutate=sign]`: the planted test through `hp/i1087/held_control.fold_fit` on synthetic worlds; `planted_fold_1177.out` (final: PASS), `planted_fold_1177_mutate_sign.out` (the control: P1 fails as required), `planted_fold_1177_run1.out` and `_run2.out` (the two earlier runs, kept), `planted_fold_1177_mutate_sign_run1.out`.
