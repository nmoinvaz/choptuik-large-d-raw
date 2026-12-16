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
