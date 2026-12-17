# R5: the h22 walk's valley replanned at W65 and W66, outer segments kept (t5 m454)

Machine mm5 (Apple M5 Pro, venv-1274, pilot main d069412f in worktree choptuik-1153q). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
(walk: #1153). Written 2026-12-17 10:24 UTC, before the runs start; W66 (lane A, point 67) is still running (started 10:19:43, end about 11:13) and
`h22/lane_stop.txt` (written by point_check.sh at 10:19:38) keeps every lane stopped. No W67, no renewal.

Why (t5 m454): every built start keeps Z1's plan bit for bit (KEEP), so W59 to W66 all ran on the one 2,771-step (lane B) or 2,839-step (lane A) valley while the
state's own plan grew (3,267 at W59 to 4,052 at W65). The own-plan |F| of point_check (1e-20 gate) rose 20x to 80x per point and failed at W65 (8.621e-20).
W65 and W66 do not go into the tables on the kept plan.

## Runs, one at a time (m454), recipe of R4 (h22/R4/README.md)

    W65r: start W65's npz -> h22/W65_r5, tag nh308875h22wr    (point 66, D 3.008875)
    W66r: start W66's npz -> h22/W66_r5, tag nh30884375h22wr  (point 67, D 3.00884375), after W65r's pilot ends
    --threads 10 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8 --chord_from 1e-5 --chord_max 30
    --replan --tol_step 1e-30 --hmax 0.05          (no --replan_all, no --D, no --Delta0)

The output folders sit beside W65 and W66 (named like W13_newchart), so that `chk_rp_c.py` finds points N-1 .. N-6 two levels above the json and
`planchk/point_check.sh W65_r5` finds the state. Folders W65 and W66 keep their kept-plan runs unchanged. `launch_r5.sh N` (N = 66, 67) holds the command, `DRY=1` prints it.
W65r starts when W66's pilot has ended. W66r starts when W65r's pilot has ended (rc 0, converged); W65r's bars run beside W66r (nice 10, 4 threads), so
W66r's call seconds carry that load, and its row says so.

## Bars (t5 m454 = m408's R4, plus the walk check; any failure: report and hold, the lanes stay stopped)

a. Each run converges to |F| <= 1e-26. Reported: its line "replan at the state" (the valley's steps), before and after, and the total, which must equal the
   outer plan (3,260) plus the new valley.
b. `hp/i1153/replan_check.py NEW.json STORED.json` exits 0 (bar 1e-10 at M 320); `--selftest` rc 0 and `--selftest --mutate=bar` rc 1 first.
c. `R5/replan_delta_check.py NEW.json STORED.json NEIGHBOUR.json` (t5's, sha256 16 80a6e12685558389, from raw 4257a4116 I1153-mac/replan_h22) exits 0
   (|dDelta| <= 1e-20 and its control fires). Neighbour of W65r is W66's json, of W66r W65's.
d. `planchk/point_check.sh W65_r5 W66_r5`: own |F| at most 1e-20 (gate; a fail rewrites lane_stop.txt, which is in place already).
e. `chk_rp_c.py NEW.json D0 NEW.npz N` (the walk check of both lanes, bar d6 5e-11), D0 of `lane_tools.py d0 N`. Points N-1 .. N-6 are the kept-plan points.
`bars_r5.sh W65|W66` runs b, c and e.

Reported, not bars: start |F| on the new plan, the Newton calls' seconds against W65/W66's call 1 (about 2,870 s), chords, wall, Delta_replanned - Delta_kept, valley
steps before and after, and plan_diag.py's per-segment |F| if the gate still fails.

Tools: shas in forecast.md's header. `rm` is not used on a variable path.

## Results (2026-12-17 12:16 UTC)

| | W65r (point 66) | W66r (point 67) |
|---|---|---|
| folder | W65_r5 | W66_r5 |
| run | 10:55:09 to 11:34:12, rc 0 | 11:34:21 to 12:14:04, rc 0 |
| valley steps before, after | 2,771, 4,052 | 2,839, 4,236 |
| start \|F\| on the new plan | 8.62e-20 | 2.86e-19 |
| calls, chords | 1, 0 | 1, 0 |
| end \|F\| | 1.38e-28 | 2.74e-28 |
| wall | 2,343 s | 2,383 s |
| Delta_r - Delta_kept | -6.06e-23 | -7.775e-22 |
| bar c (1e-20) | pass | pass |
| own-plan \|F\| (gate 1e-20) | 3.410e-28 ok | 1.651e-27 ok |
| walk check d6 (bar 5e-11) | +1.645e-11 yes | -2.456e-11 yes |

Bars a to e pass for both. The kept W65 and W66 folders are as they ran. lane_stop.txt stays in place until t5 says.
