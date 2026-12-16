# R3: the h22 walk's plan replanned at W49 and W50 (t5 m404)

Machine mm5 (Apple M5 Pro, venv-1274, pilot main d069412f in worktree choptuik-1153q). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
(walk: #1153). Written 2026-12-16 before the runs start; the lanes are stopped at W49/W50 by `h22/lane_stop.txt`
("t5 m404: stop after W49/W50 for the replan").

Why (t5 m404, raw 4257a4116, I1153-mac/replan_h22/plan_steps_W48.txt): W48's stored plan has 5,691 steps, valley 2,431. A fresh
plan at the check's tol 1e-32 has 4,550, valley 3,026. Only the valley is short. `pilot.py --replan --replan_all --tol_step 1e-32`
makes the walk's plan the check's own plan.

## Runs (both side by side, as the lanes call the pilot: PJO = i1274-scratch/pjo_d.sh, NICE=10, 10 threads each)

    W49r: start W49's npz -> R3/W49r, tag nh309375h22wr (point 50, D 3.009375)
    W50r: start W50's npz -> R3/W50r, tag nh30934375h22wr (point 51, D 3.00934375)
    --threads 10 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8 --chord_from 1e-5 --chord_max 30
    --replan --replan_all --tol_step 1e-32 --hmax 0.05          (no --D, no --Delta0: pilot.py refuses them with --replan)

`launch_r3.sh` holds the commands; `DRY=1 bash launch_r3.sh` prints them.

## Bars (t5 m404; any failure: stop, report, the lanes stay stopped)

a. Each run converges to |F| <= 1e-26. Reported: its lines "replan at the state" and "every segment replanned" (expected near
   3,026 valley and 4,550 total; venv-1274's planner may differ in the last steps).
b. `hp/i1153/replan_check.py NEW.json STORED.json` exits 0 (converged, |dDelta| <= 1e-10 at M 320, tilt margins). First
   `--selftest` (exit 0) and `--selftest --mutate=bar` (exit 1): run 2026-12-16 12:55 UTC, rc 0 and 1. Its coarse-plan control
   (`--tol_step 1e-6`) is NOT run: too long.
c. `I1153-mac/replan_h22/replan_delta_check.py NEW.json STORED.json NEIGHBOUR.json` exits 0: |dDelta| <= 1e-20 and its control
   fires. Neighbour of W49r is W50's json, of W50r W49's. Checked on existing records first (12:55 UTC): W48 against W48 with
   neighbour W47 exits 0, W47 against W48 (neighbour W46) exits 1, and with neighbour = W48 itself exits 1 ("cannot fail").
d. `rii.py --check_only` on each new npz, `--plan stored` and `--plan own` (`planchk/point_check.sh` with PC_H, PC_Q and PC_STOP
   pointed here; `--sigma 7 --tilt --match out`, 4 threads): own |F| at most 1e-20. Expected: own = stored = the run's final |F|
   to four digits, since the plan is the check's own.

Reported, not bars: start |F| on the new plan, the Newton calls' seconds against W47/W48's 2,157-2,249 s, chords, wall, dDelta.

## Next (all four bars pass)

lane_a5.sh and lane_b5.sh from raw 4257a4116 into h22; `DRY=1` for each with FIRST_SRC set and report the printed command (START
must be the replanned npz, with --D and --Delta0 of W51/W52); then `lane_stop.txt` -> `lane_stop_m404.txt`; lane B (last point W49)
runs from n 52 with FIRST_SRC = W49r's npz, lane A (last point W50) from n 53 with FIRST_SRC = W50r's npz.

## Results (2026-12-16 15:12 UTC)

| Bar | W49r | W50r |
|---|---|---|
| a: converged \|F\| <= 1e-26 | 2.19e-27 (1 Newton call, 0 chords, wall 2,024 s) pass | 2.17e-27 (wall 2,020 s) pass |
| b: replan_check.py (selftest rc 0, mutate=bar rc 1, run 12:55) | rc 0 (\|dDelta\| 9.395e-23) pass | rc 0 (7.500e-23) pass |
| c: replan_delta_check.py (bar 1e-20, neighbour control) | rc 0, control 5.087e-4 fails the bar as it must, pass | rc 0, 5.087e-4, pass |
| d: rii own-plan \|F\| <= 1e-20 | 1.082e-17 FAIL (stored 2.187e-27, ratio 1.000) | 6.991e-18 FAIL (stored 2.166e-27, ratio 1.000) |

Bar d failed: per t5 m404 the lanes stay stopped. `point_check.sh` wrote `R3/own_stop.txt` (PC_STOP), not `h22/lane_stop.txt`, which holds only
the m404 line. Outputs: `bars_bc.txt`, `point_check_W49r_W50r.out`, `planchk/`.
The old states' own-plan \|F\| (W49 5.536e-22, W50 1.152e-21) equals the start \|F\| on the replanned plan (5.54e-22, 1.15e-21).
The new states converged on the replanned plan, which the check's stored plan reproduces (ratio 1.000), and have 1e-17 on the plan the check makes at
them: replanning at the state a replan made does not give the plan it converged on. Not yet tested why.
