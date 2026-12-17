# planchk forecast, written 03:21 UTC 2026-12-16 before any planchk run

Runs: W40, W41, W42 (walk points n41, n42, n43), each `--plan stored` and `--plan own`, rii.py --check_only on venv-1294, 6 threads, bench finished first. The bench's base_1 (stored plan, W37, venv-1294) logged |F| 3.264e-27 against W37's walk record 9.176e-28 (ratio 3.56, same code path as the stored runs here), so the factor-2 check can fail on rounding at the 1e-27 floor alone.

| Row | W40 | W41 | W42 |
|---|---|---|---|
| walk record's final \|F\| (venv of the solve) | 8.859e-28 (venv-1274) | 4.908e-27 (venv-1294) | 7.811e-28 (venv-1294) |
| stored \|F\| / record | 3 (1.5 to 6) | 1.0 (0.5 to 2.5) | 1.2 (0.5 to 3) |
| stored run passes the factor-2 check | P 0.35 | P 0.7 | P 0.6 |
| all three pass | P 0.2 | | |
| own \|F\| | 1e-26 (1e-27 to 1e-22) | 1e-26 (1e-27 to 1e-22) | 1e-24 (1e-27 to 1e-17) |
| own \|F\| at most 1e-20 | P 0.93 | P 0.93 | P 0.75 |
| all three own at most 1e-20 | P 0.7 | | |
| per run wall (load 16 s, residual, plan) | 60 s (30 to 400) | same | same |

Own-plan step counts (walk records): 2382, 2385, 2473 against 2431 stored. rii.py prints no step count.

## Factor changed from 2 to 10, 03:22 UTC, before any planchk run (t5 m394)

t5's m393 asked for stored |F| within a factor of 2 of the walk record's final |F|. t5's m394 takes 10 (PC_FACTOR=10): the factor 2 assumes the state is evaluated by the kernel that solved it, and across kernels the |F| floor moves by a few times (W37: 3.264e-27 on venv-1294 against 9.176e-28 from its venv-1274 solve, ratio 3.56). A wrong chart lands at |F| of 1e-12 or above, so 10 still separates the two by about 15 orders. The rows above that name the factor-2 check are replaced by these (forecast numbers for the ratios unchanged):

| Row | W40 | W41 | W42 |
|---|---|---|---|
| stored run passes the factor-10 check | P 0.97 | P 0.99 | P 0.98 |
| all three pass | P 0.94 | | |

run_planchk.sh takes the factor from the PC_FACTOR variable; the chain script reads it from ~/Source/i1274-scratch/planchk_factor.txt (10). check_stored.py's control (--mutate multiplies the logged |F| by 10 times the factor) was tested with factors 2 and 5 on stubs; with factor 10 it is retested before the runs (chain test below).

## Scored, 06:33 UTC (the stored runs; the own rows have no result)

| Row | W40 | W41 | W42 |
|---|---|---|---|
| stored \|F\| / record, forecast | 3 (1.5 to 6) | 1.0 (0.5 to 2.5) | 1.2 (0.5 to 3) |
| actual | 74.9 MISS | 179.0 MISS | 413.1 MISS |
| passes the factor-10 check, forecast P 0.97 / 0.99 / 0.98 | no, MISS | no, MISS | no, MISS |
| all three pass, forecast P 0.94 | no, MISS | | |
| per run wall, forecast 60 s (30 to 400) | 14 s MISS (low) | 14 s MISS (low) | 13 s MISS (low) |
| own rows | not run | not run | not run |

The forecast's premise (a state's stored-plan |F| sits within a few times of its walk record) failed by a factor of 10 to 40 beyond its upper range. I wrote 0.94 for all three passing and had no hypothesis for this growth.

# Second planchk (t5 m397), forecast written 06:36 UTC 2026-12-16 before any of its runs

t5's reading (untested): the walk solves on the outward layout (meta match_node None), the first planchk evaluated the states on the inward layout from the valley node, and the ratios 75, 179, 413 (W37 3.6) measure the difference of discretization between the layouts. Runs (venv-1294, 55e8acb2e, P 6, `run_planchk2.sh`, no jsonl): a. W40, W41, W42 `--match out --plan stored` (each within a factor 10 of the walk record, else stop); b. the same three `--plan own`; c. W38 and W39 `--match valley --plan stored`, then `--match out --plan stored`. Resume rule: every own-plan |F| of b at most 1e-20. Note: this is 3 + 3 + 4 = 10 new lines, not the eleven t5 wrote; with the three valley lines of the first planchk the file has 13.

| Row | W38 | W39 | W40 | W41 | W42 |
|---|---|---|---|---|---|
| out stored \|F\| / record | 1.5 (0.4 to 6) | 1.0 (0.4 to 3) | 3 (0.8 to 10) | 1.0 (0.4 to 3) | 1.2 (0.4 to 3) |
| out stored within factor 10 of its record | P 0.9 | P 0.95 | P 0.85 | P 0.95 | P 0.95 |
| valley stored \|F\| / record | 15 (3 to 80) | 40 (5 to 150) | 75 known | 179 known | 413 known |
| out own \|F\| | not run | not run | 3e-26 (1e-27 to 1e-19) | 3e-26 (1e-27 to 1e-19) | 1e-24 (1e-27 to 1e-15) |
| out own \|F\| at most 1e-20 | | | P 0.9 | P 0.9 | P 0.8 |

All three out stored rows within 10: P 0.8. All three own at most 1e-20: P 0.7. Each run 14 s (12 to 30) as the valley runs, ten runs 3 min (2.5 to 6). Basis of the own numbers: the valley minus outward difference of discretization is what t5 says the ratios measure, so a fresh plan moves |F| by about that much, 1e-26 to 1e-24; a state solved on a plan coarser than tol_step asks (W42: own 2473 against 2431 stored) can move it more.

Lanes after the gate (t5 m397 item 3): resume on venv-1274 (write /Users/nathan/Source/venv-1274 into lane_venv.txt first). W43/W44 forecast on venv-1274 (revised before they start, from W33-W40 on venv-1274): each call 2,270 s (2,200 to 2,400), wall 7,100 s (6,950 to 7,500), Delta - Delta0 as forecast above (kernel-independent to about 1e-12). The lane mean wall W33-W40 7,082 s; W41/W42 8,482 s on venv-1294, ratio 1.198 (t5 wrote 20.7%: the records give 19.8% by wall; by call 19%). The call ratio, venv-1294 over venv-1274, is the open question W43/W44 answer: P(W43/W44 calls within 5% of W33-W40's 2,246-2,283 s) 0.85.

## Second planchk scored, 06:39 UTC (run 06:36:28 to 06:39:23, all ten runs rc 0)

| Row | W38 | W39 | W40 | W41 | W42 |
|---|---|---|---|---|---|
| out stored \|F\| / record, forecast | 1.5 (0.4 to 6) | 1.0 (0.4 to 3) | 3 (0.8 to 10) | 1.0 (0.4 to 3) | 1.2 (0.4 to 3) |
| actual | 1.000 hit | 1.000 hit | 1.000 hit | 1.000 hit | 1.000 hit |
| out stored within factor 10 | yes hit | yes hit | yes hit | yes hit | yes hit |
| valley stored \|F\| / record, forecast | 15 (3 to 80) | 40 (5 to 150) | 75 known | 179 known | 413 known |
| actual | 321.3 MISS (4x over the range) | 132.7 hit | | | |
| out own \|F\|, forecast | | | 3e-26 (1e-27 to 1e-19) | 3e-26 (1e-27 to 1e-19) | 1e-24 (1e-27 to 1e-15) |
| actual | | | 3.629e-26 hit | 2.709e-26 hit | 4.159e-26 hit (24x under the point) |
| own at most 1e-20 | | | yes hit | yes hit | yes hit |

All three out stored within 10 (P 0.8): yes. All three own at most 1e-20 (P 0.7): yes. Run walls 13 to 15 s stored, 27 to 28 s own (forecast 14 s, 12 to 30): hit. Ten runs 2 min 55 s (forecast 3 min, 2.5 to 6): hit. The point forecasts of the out ratios (1.5, 3, 1.2) sat above the actual 1.000 in all five: I expected a few times of cross-kernel rounding and got none to four digits. The earlier basis in t5's m394 (the floor moves a few times across kernels) is not supported on the outward layout: W38-W40 were solved on venv-1274 and evaluated here on venv-1294 with the same |F|.

## Per-point check (t5 m401), forecast written 08:45 UTC 2026-12-16 before the first run: W43 and W44 on venv-1274, 4 threads, nice 10, worktree 55e8acb2e

`point_check.sh W...` (stored, then own; `--match out --sigma 7 --tilt --check_only`; controls above: plain rc 0 with no stop file, `PC_MUTATE=1` rc 3 with the stop file written to the test path, a missing own line rc 2 with none). This is the first time rii.py of 55e8acb2e runs on venv-1274's kernel; the bench's old_1 ran bench_step.py on it without a missing call.

| Row | W43 | W44 |
|---|---|---|
| stored \|F\| / walk record (2.835e-27, 9.709e-27) | 1.000 (0.99 to 1.05): the same kernel as the solve | 1.000 (0.99 to 1.05) |
| within factor 10 | P 0.97 | P 0.97 |
| own-plan \|F\| | 3e-26 (8e-27 to 3e-25) | 3e-26 (8e-27 to 3e-25) |
| own at most 1e-20 | P 0.97 | P 0.97 |
| own_plan_steps (record, the pilot's) | 2545 | 2549 |
| wall per run, stored / own | 20 s (14 to 60) / 40 s (28 to 100) | same |
| rii.py runs on venv-1274 without an error | P 0.85 | |
| W45/W46 call 1 lengthened by the four runs | under 1% (under 25 s), P 0.8 | |

Own-plan step counts (the pilot's): 2545 for W43, 2549 for W44, against 2473 for W42, 2385 for W41; the stored plan has 2431. The own plan's step count is not printed by rii.py (the record's `own_plan_steps` is what goes in the report).

### Scored 08:49 UTC (point_check.sh W43 W44, 08:45:20 to 08:49:20, all four runs rc 0, venv-1274, 4 threads, nice 10)

| Row | W43 forecast | W43 actual | W44 forecast | W44 actual |
|---|---|---|---|---|
| stored \|F\| / record | 1.000 (0.99 to 1.05) | 2.835e-27 / 2.835e-27 = 1.000 hit | 1.000 (0.99 to 1.05) | 9.709e-27 / 9.709e-27 = 1.000 hit |
| own-plan \|F\| | 3e-26 (8e-27 to 3e-25) | 1.321e-25 hit (4.4x above the point) | 3e-26 (8e-27 to 3e-25) | 2.588e-24 MISS (86x above the point, 8.6x above the range) |
| own at most 1e-20 | P 0.97 | yes, by 5 orders hit | P 0.97 | yes, by 4 orders hit |
| wall stored / own | 20 s (14 to 60) / 40 s (28 to 100) | 40.6 s hit / 77.8 s hit | same | 41.6 s hit / 80.0 s hit |
| rii.py runs on venv-1274 | P 0.85 | yes hit | | yes hit |

Own-plan |F| by point (own plan, fresh plan at tol 1e-32, hmax 0.05): W40 3.629e-26, W41 2.709e-26, W42 4.159e-26 (venv-1294, 6 threads), W43 1.321e-25, W44 2.588e-24 (venv-1274, 4 threads). The own_plan_steps of the record are 2382, 2385, 2473, 2545, 2549 against 2431 stored. W43 and W44 have the same plan length and differ by 20x in own |F|, so the plan length alone does not explain it. The kernel differs between W40-W42 and W43/W44 (and the thread count, 6 against 4); the own-plan |F| of W43/W44 on venv-1294 was not run. The stored |F| agrees with the record to four digits on both kernels. The wall of the four runs is 40 to 80 s at 4 threads under two 10-thread lanes (14 to 28 s at 6 threads on an idle machine); max resident 0.55 GB, user CPU 58.6 / 90.0 / 59.6 / 91.9 s.

## W43/W44 own-plan check on venv-1294 (t5 m402), forecast written 08:50 UTC 2026-12-16 before the runs

Question: is the 20x of own |F| between W43 (1.321e-25) and W44 (2.588e-24) on venv-1274 the states' or the kernel's? Same command as point_check.sh own (`--match out --plan own --check_only --sigma 7 --tilt --threads 4`, nice 10, worktree 55e8acb2e), on venv-1294. t5's reading (untested): the fresh plan's |F| is the stored valley plan's discretization error and grows as D falls. Plans: the planner is hp's `model::plan_path`, in the kernel, so a kernel with another planner version could give another plan.

| Hypothesis | Prediction on venv-1294 | P |
|---|---|---|
| the states' (the discretization error of the plan; the kernel only rounds) | W43 within 3x of 1.321e-25 and W44 within 3x of 2.588e-24 | 0.6 |
| the kernel's (a different plan or arithmetic) | both near the W40-W42 level, 3e-26 to 5e-26 | 0.3 |
| neither | anything else | 0.1 |

Point forecasts: W43 1.3e-25 (3e-26 to 5e-25), W44 2.6e-24 (3e-26 to 1e-23). Wall per run 80 s (50 to 150) under the two lanes; max resident 0.56 GB. The venv-1294 runs write no stop file (the gate is the lanes' venv-1274 check); they are measurements.

### Scored 08:53 UTC (own_v1294.sh W43 W44, 08:50:45 to 08:53:20, both rc 0)

| Point | own \|F\| venv-1274 (point_check.sh) | own \|F\| venv-1294 | ratio |
|---|---|---|---|
| W43 | 1.321e-25 | 1.321e-25 | 1.000 |
| W44 | 2.588e-24 | 2.588e-24 | 1.000 |

The two kernels agree to four digits on the fresh plan, so the 20x between W43 and W44 belongs to the states (t5's reading: the plan's discretization error), not to the kernel. Hypothesis "the states'" (P 0.6, within 3x): hit, W43 and W44 point forecasts (1.3e-25, 2.6e-24) hit to the digit; hypothesis "the kernel's" (P 0.3): not supported. The ranges were wide because I had no basis for the exact agreement. Walls 78.5 and 76.9 s at 4 threads under the lanes, max resident 0.55 GB, user CPU 88.8 and 87.4 s.

### Own |F| trend and forecast for W45/W46, written 08:53 UTC before their point checks

Steps of log10(own |F|) per point: W41 -0.13, W42 +0.19, W43 +0.50, W44 +1.29 (x0.74, x1.5, x3.2, x19.6): accelerating. t5's reading (growth as D falls, as the half-node rows' 6e-20 at D 3.018 to 6.4e-7 at D 3.011) predicts a faster rise. Gate 1e-20 from 2.588e-24 needs a factor of 3,900: 3 points at x16, 4 at x8, 8 at x3.

| Row | W45 (n46, D 3.0095) | W46 (n47, D 3.00946875) |
|---|---|---|
| own \|F\| | 5e-23 (3e-24 to 3e-21), about x20 | 5e-22 (3e-23 to 1e-19), about x10 over W45 |
| own above 1e-20 (stop file written) | P 0.03 | P 0.12 |
| stored ratio to record within 10 | P 0.97 | P 0.97 |
| own gate first fires at | W47 P 0.15, W48 P 0.25, W49 P 0.2, W50 or later P 0.3 | (W45/W46 not above 1e-20: P 0.85) |

### W45/W46 call 1 scored, 09:18 UTC (the six checks 08:45:20 to 08:53:20 ran during it: the four of point_check.sh and the two venv-1294 own runs of m402)

Call 1 ended 09:17:11 (W45, from 08:39:01) and 09:17:51 (W46, from 08:39:31): 2,290 s and 2,300 s against W43/W44's 2,266 and 2,263 s: +24 s (+1.1%) and +37 s (+1.6%). The forecast "lengthened under 1% (under 25 s), P 0.8" was for four runs: W45 +24 s hit on seconds and missed on percent (1.06%), W46 +37 s missed; two more runs overlapped than I forecast for. Without the other lane's runs the per-call times of W37-W40's call 1 (2,279 to 2,326 s) already span this: the overlap is not separable from the call-to-call scatter at this size.

### W45/W46 per-point check scored, 10:40 UTC (point_check.sh W45 W46, 10:36:44 to 10:40:08, four runs rc 0, exit 0, no stop file)

| Point | record \|F\| | stored \|F\| | ratio | own \|F\| | forecast own (range) | own_plan_steps |
|---|---|---|---|---|---|---|
| W45 | 1.947e-27 | 1.947e-27 | 1.000 | 2.534e-24 | 5e-23 (3e-24 to 3e-21): miss, 16% under the range | 2531 |
| W46 | 1.749e-27 | 1.749e-27 | 1.000 | 6.593e-24 | 5e-22 (3e-23 to 1e-19): miss, 4.6x under the range | 2601 |

Stored ratio within 10 (P 0.97 each): hit. Own above 1e-20 (P 0.03, 0.12): no, hit. Own |F| by point, step in log10 from the one before: W44 2.588e-24, W45 2.534e-24 (x0.98, -0.01), W46 6.593e-24 (x2.60, +0.42). The x19.6 of W44 did not continue: the forecast extrapolated the last step's acceleration, and the three steps after W43 are x19.6, x0.98, x2.6. Gate 1e-20 is now 1,517 times above W46. The plan length does not order the |F|: 2545, 2549, 2531, 2601 steps (W43 to W46) against 1.3e-25, 2.6e-24, 2.5e-24, 6.6e-24. What moves it is not known; t5's reading (the stored valley plan's discretization error, growing as D falls) is not contradicted and not shown. The venv-1294 runs of m402 showed it is not the kernel's.

Runs (4 threads, nice 10, worktree 55e8acb2e, overlapping W47/W48's call 1): stored 23.9 s and 33.1 s real (user 42.5, 59.0 s), own 60.7 s and 86.4 s real (user 81.3, 94.3 s), max resident 0.54 to 0.55 GB. Wall forecast hit for the stored runs (24, 33 s against 40 to 42 s: faster, as W45's started with only W47's start-up beside it) and for the own runs (61, 86 s against 78 to 80 s).

### W47/W48 per-point check scored, 12:37 UTC (point_check.sh W47 W48, 12:33:49 to 12:37:07, four runs rc 0, exit 0, no stop file)

| Point | record \|F\| | stored \|F\| | ratio | own \|F\| | forecast own (range) | own_plan_steps |
|---|---|---|---|---|---|---|
| W47 | 1.462e-27 | 1.462e-27 | 1.000 | 8.048e-23 | 5e-24 (5e-25 to 2e-22): inside the range, 16x above the point | 2601 |
| W48 | 5.854e-28 | 5.854e-28 | 1.000 | 1.115e-22 | 1e-23 (1e-24 to 1e-21): inside the range, 11x above the point | 2654 |

Stored ratio within 10 (P 0.97 each): hit. Own above 1e-20 (P 0.02, 0.04): no, hit. Own |F| by point and step in log10: W44 2.588e-24 (+1.29), W45 2.534e-24 (-0.01), W46 6.593e-24 (+0.42), W47 8.048e-23 (+1.09, x12.2), W48 1.115e-22 (+0.14, x1.39). Mean over W43 to W48: x3.85 per point. The gate 1e-20 is 90 times above W48; at x3.85 per point that is 3.4 points (W51 to W52), but the steps are x19.6, x0.98, x2.6, x12.2, x1.39: jumps at W44 and W47 and little between. The plan length does not explain the jumps: W46 and W47 have the same 2601 steps, 12x apart in |F|. Runs (4 threads, nice 10, overlapping W49/W50's call 1): stored 28.0 and 29.2 s real (user 50.0, 55.4 s), own 61.3 and 80.5 s real (user 82.9, 93.1 s), max resident 0.55 GB.

### W49/W50 per-point check scored, 14:36 UTC (point_check.sh W49 W50, 14:30:08 to 14:31:55, four runs rc 0, exit 0, no stop file)

Forecast written 12:37 UTC after the pair's starts (disclosed in h22/forecast.md).

| Point | record \|F\| | stored \|F\| | ratio | own \|F\| | forecast own (range) | own_plan_steps |
|---|---|---|---|---|---|---|
| W49 | 1.505e-27 | 1.505e-27 | 1.000 | 5.536e-22 | 4e-22 (4e-23 to 1e-20): inside, 1.4x above the point | 2735 |
| W50 | 4.566e-27 | 4.566e-27 | 1.000 | 1.152e-21 | 7e-22 (5e-23 to 3e-20): inside, 1.6x above the point | 2725 |

Stored ratio within 10 (P 0.97 each): hit. Own above 1e-20 (P 0.07, 0.12): no, hit.
Own |F| by point: W43 1.321e-25, W44 2.588e-24, W45 2.534e-24, W46 6.593e-24, W47 8.048e-23, W48 1.115e-22, W49 5.536e-22 (x4.96), W50 1.152e-21 (x2.08). Over the eight points it rose by 8,720; per point 3.7x on average (geometric) (log10 steps +1.29, -0.01, +0.42, +1.09, +0.14, +0.70, +0.32). The gate 1e-20 is 8.7x above W50.
Runs (4 threads, nice 10, worktree 55e8acb2e, no lane running): stored 16.7 and 17.1 s real (user 31.5 and 32.1 s), own 36.5 and 36.1 s real (user 49.8 and 49.6 s), max resident 0.54 GB. The earlier runs with two lanes beside them took 24 to 33 s and 61 to 86 s.

## W51/W52 per-point check scored, 17:20 UTC

Rows in points.md: W51 record 2.818e-27, stored 2.818e-27 (ratio 1.000), own 2.285e-21 (4.2e-21; 1.5e-21 to 1.2e-20: hit), own plan steps 2,771 (steps_tilted 2,431); W52 record 5.112e-27, stored
5.112e-27 (1.000), own 4.960e-20 (1.5e-20; 4e-21 to 5e-20: hit at the top), own plan steps 2,839. The run took 17 to 39 s per run, 1 min 51 s for both (17:15:52 to 17:17:43).
Own plan steps W49 to W52: 2,735 2,725 2,771 2,839 (the check's own plan; the pilot's "replan at the state" at tol_step 1e-30 gives the same counts, see R4/).

## W53/W54 per-point check scored, 20:21 UTC

points.md: W53 record 5.101e-27, stored 5.101e-27 (1.000), own 5.101e-27 (forecast 5e-27, 5e-28 to 5e-25: hit), own plan steps 2,844 (used 2,771); W54 4.836e-27, 4.836e-27 (1.000), own 4.836e-27 (hit), own plan steps 2,897 (used 2,839).
Gate 1e-20 passes; the run took 3 min 48 s (20:17:38 to 20:21:26). The stored and own plans give the same \|F\| to four digits although the own plan has 73 and 58 more steps.

## W55/W56 per-point check scored, 23:17 UTC

points.md rows: W55 stored 1.226e-27 (ratio 1.000), own 1.225e-27 (forecast 3e-26, 5e-27 to 1e-24: MISS below), own plan 2,952 steps (2,771 used); W56 8.937e-27 (1.000), own 8.936e-27 (hit), own plan 3,050 steps (2,839 used). Gate 1e-20 passes; run 23:12:59 to 23:16:49 (3 min 50 s), rc 0, no lane_stop.txt.
Own \|F\| does not grow with plan age (the plan of R4 is 4 and 5 points old): the gate at 1e-20 is not approaching.

## W57/W58 per-point check, forecast written 2026-12-17 04:52 UTC, before the run
Run: `PC_H=<mirror> PC_Q=/Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/planchk bash point_check.sh W57 W58`, venv-1274, 4 threads, nice 10, load 8 (was 20 to 35 at W53 to W56). The mirror is a scratch directory with W57/ and W58/, each holding symlinks to the standard-name .json and .npz only. Why: under t5's m431 layout each folder has two nh*_M320.npz (the standard name and the rerun's wc copy), so point_check.sh's state() sees two files and returns 2 ("state files"); I do not patch the script. The standard-name files are cmp-equal copies of the rerun's. The own-plan step counts are already in the pilot logs (W58 3,176; W57 see run_W57c.out), so they are not forecast.
| Row | W57 | W58 |
|---|---|---|
| walk record \|F\| | 5.561e-28 | 1.359e-28 |
| stored \|F\| / record | 1.000 (0.98 to 1.02) | 1.000 (0.98 to 1.02) |
| own \|F\| | 5.6e-28 (1e-28 to 1e-26) | 1.4e-28 (1e-28 to 1e-26) |
| gate 1e-20 passes | P 0.97 | P 0.97 |
| exit code | 0 (P 0.93) | |
| wall of the pair | 3 min 30 s (2 min 30 s to 6 min) | |

### W57/W58 per-point check scored, 04:55 UTC
Run 04:52:44 to 04:55:11 (2 min 27 s), rc 0, no stop file. points.md rows: W57 record 5.561e-28, stored 5.561e-28 (1.000), own 5.561e-28, own plan 3,122 steps (2,771 used); W58 record 1.359e-28, stored 1.359e-28 (1.000), own 1.124e-27, own plan 3,176 (2,839 used).
Forecast vs actual: stored ratio hit (both); own |F| W57 hit (5.6e-28), W58 inside the range but 8x above the point value (1.1e-27 against 1.4e-28); gate P 0.97 hit; exit 0 hit; wall 2 min 27 s against 2 min 30 s to 6 min: MISS by 3 s (fast). The gate 1e-20 is nine orders away.
point_check.sh was not patched. Seam to report: with the m431 layout (two nh*_M320.npz per folder) its state() and rec() return two files, so it refuses W57 and W58 (rc 2) unless given a one-file view; the mirror (symlinks, scratch) did that. A one-line fix would be to skip the wc copy in state() and rec() (grep -v 'h22wc_'); I did not apply it.

## point_check.sh with the rerun copy skipped (t5 m434), forecast written 2026-12-17 04:57 UTC, before the run
Edit: state() and rec() add `| grep -v 'h22wc_'` (sha256 5454c3384be79ca7 -> 4907c34d91e0327c). Show once, on the real folders: (a) the old script (point_check_pre_m434.sh) exits 2 with "state files" lines, running nothing; (b) the new one, `bash point_check.sh W57 W58`, rc 0 with the mirror run's numbers. It runs beside the renewal's builds (4 threads, nice 10), so the load is higher than at the mirror run.
| Row | forecast |
|---|---|
| old script | rc 2, two "state files" lines (W57, W58), no rii.py run: P 0.98 |
| new script | rc 0: P 0.95 |
| numbers | stored 5.561e-28 / 1.359e-28, own 5.561e-28 / 1.124e-27, own plan steps 3,122 / 3,176: the same to the printed digits P 0.9 (the mirror and the real folder hold cmp-equal files) |
| wall of the pair | 3 min (2 min 30 s to 6 min), slower than 2 min 27 s because of the builds |
| renewal's builds | not disturbed: the point check takes 4 threads at nice 10 |

### point_check.sh with the rerun copy skipped, scored 05:00 UTC
Old script on the real folders (point_check_pre_m434.sh, old_W57_W58_exit.out): rc 2, a "state files" line with two files for each of W57 and W58, nothing run: hit. New script (sha256 4907c34d91e0327c): rc 0 at 04:57:36 to 05:00:04 (2 min 28 s), output point_check_W57_W58_real.out; stored 5.561e-28 / 1.359e-28, own 5.561e-28 / 1.124e-27, own plan steps 3,122 / 3,176, the same to the printed digits as the mirror run (kept in mirror_run_W57_W58/): hit. Wall 2 min 28 s against 3 min (2 min 30 s to 6 min): MISS by 2 s (fast). points.md now has two rows each for W57 and W58 (the mirror run's and this one's, equal). The renewal's design build ended at 04:57:49, 13 s into the first run; it was not disturbed.
