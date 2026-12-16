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
