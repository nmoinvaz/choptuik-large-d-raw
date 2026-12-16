# R4: the h22 walk's valley replanned at W51 and W52, outer segments kept (t5 m408)

Machine mm5 (Apple M5 Pro, venv-1274, pilot main d069412f in worktree choptuik-1153q). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
(walk: #1153). Written 2026-12-16 16:30 UTC, before the runs start; W51/W52 are still running (started 15:14:43/44, end about 17:10) and
`h22/lane_stop.txt` ("t5 m408: stop after W51/W52 for R4", written 16:29:27) keeps the lanes from starting W53/W54.

Why (t5 m408, raw 7074e3a5f, I1153-mac/replan_h22/plan_diag_*.log): R3's bar d failed because of the outer segments. On W49 only the valley carries
the fresh plan's |F| (5.536e-22); another segment's fresh plan, even at a fifth of the steps, leaves 1.504e-27. On W49r (solved on R3's coarse outer
segments) the 1.082e-17 is segments 16-19 (fresh 79, 109, 180, 144 steps against 46, 45, 68, 66 used). A coarse outer plan holds at a state solved
on the fine one, but a state solved on the coarse one is rough there. R4 replans the valley only (`--replan`, no `--replan_all`) at tol_step 1e-30,
so the outer segments keep the walk's plan.

## Runs (both side by side, as the lanes call the pilot: PJO = i1274-scratch/pjo_d.sh, NICE=10, 10 threads each)

    W51r: start W51's npz -> R4/W51r, tag nh3093125h22wr   (point 52, D 3.0093125)
    W52r: start W52's npz -> R4/W52r, tag nh30928125h22wr  (point 53, D 3.00928125)
    --threads 10 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8 --chord_from 1e-5 --chord_max 30
    --replan --tol_step 1e-30 --hmax 0.05          (no --replan_all, no --D, no --Delta0)

`launch_r4.sh` holds the commands; `DRY=1 bash launch_r4.sh` prints them. `bars_bc_r4.sh` runs bars b and c.

## Bars (t5 m408 = R3's; any failure: report and hold, the lanes stay stopped)

a. Each run converges to |F| <= 1e-26. Reported: its line "replan at the state" (the valley's steps) and the total, which must equal the old outer
   plan (5,691 - 2,431 = 3,260) plus the new valley.
b. `hp/i1153/replan_check.py NEW.json STORED.json` exits 0 (bar 1e-10 at M 320). `--selftest` rc 0 and `--selftest --mutate=bar` rc 1 first.
c. `replan_delta_check.py NEW.json STORED.json NEIGHBOUR.json` exits 0 (|dDelta| <= 1e-20 and its control fires). Neighbour of W51r is W52's json,
   of W52r W51's.
d. `planchk/point_check.sh W51r W52r` (PC_H, PC_Q, PC_STOP pointed at R4; rii.py --sigma 7 --tilt --match out, plan stored and own at tol 1e-32, 4 threads):
   own |F| at most 1e-20.

Reported, not bars: start |F| on the new plan, the Newton calls' seconds against W51/W52's call 1 (2,229/2,224 s), chords, wall, dDelta.

## Next (all four bars pass)

lane_a5.sh and lane_b5.sh (raw 4257a4116) with FIRST_SRC = W51r's and W52r's npz, DRY=1 first and report the printed command, then `lane_stop.txt` ->
`lane_stop_m408.txt` and the lanes: the lane whose last point was W51 (lane B) at W53's N (n 54), the other (lane A, last point W52) at W54's N (n 55).

## Results (18:03 UTC; runs 17:18:26 to 18:00:32 and 18:00:44; both pilots rc 0, venv-1274, 10 threads each, side by side)

| | W51r | W52r |
|---|---|---|
| replan at the state | 2431 -> 2771 tilted steps (15.3 s) | 2431 -> 2839 (15.7 s) |
| total steps (json seg_steps; only segment 6 changed) | 6,031 = 3,260 + 2,771 | 6,099 = 3,260 + 2,839 |
| start \|F\| (state 0) | 2.28e-21 | 4.96e-20 |
| Newton calls | 1 (2,428.7 s) | 1 (2,441.7 s) |
| final \|F\| (state 1) | 6.566e-28 | 1.062e-28 |
| chords | 0 | 0 |
| wall | 2,525.1 s | 2,537.4 s |
| Delta (new) | 2.0535143967143851174583 | 2.0530046912129311755777 |
| \|Delta(new) - Delta(stored)\| | 3.428e-24 | 7.961e-23 |
| user CPU / max resident | 21,238 s / 1.96 GB | 21,485 s / 1.99 GB |

Bars (exit codes in bars_bc.txt and point_check_W51r_W52r.out):

| Bar | W51r | W52r |
|---|---|---|
| a. converged to 1e-26, total = 3,260 + valley | pass (6.566e-28; 6,031) | pass (1.062e-28; 6,099) |
| b. replan_check.py NEW STORED, rc | 0 | 0 |
| c. replan_delta_check.py (neighbour control fires, 5.097e-4) | rc 0 | rc 0 |
| d. point_check.sh own |F| (limit 1e-20), stored ratio | 6.566e-28, 1.000 | 1.062e-28, 1.000 |

Bar d was first run with `PC_Q` pointing at `R4/planchk/`, which did not exist (rc 2, every output file failed to open; kept as `point_check_W51r_W52r_noqdir_failed.out`); `mkdir R4/planchk` and the same command gave rc 0 at 18:02:46.
The mean "call" of replan_check's info line (39 s / 34 s) is the evaluations of the check, not the Newton call.
Forecast and scoring: forecast.md. Lanes: next, per t5 m408 step 5.
