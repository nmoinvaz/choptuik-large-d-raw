# I1153-dh610/march: the M 320 march below D 3.031 on the re-noded chart, h designed again at each D

Machine: dh610 (Fedora, 20 threads shared, nice 10). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153

Code: `hp/i1153/march_rn.py` on origin/wip/i1153-renode. Start: `../renode/rnpr_D3.0310_M320.npz` (re-noded D 3.031, converged).

## Commands

    python3 i1153/march_rn.py <this folder> ../renode/rnpr_D3.0310_M320.npz ../pilot/p5y_D3.0300_M320.npz ../pilot/p5x_D3.0325_M320.npz \
        3.028 3.026 3.024 --tag mq --threads 10
    python3 i1153/march_rn.py --build <this folder> <Z1> <Z2> <Z3> <D> [--mutate sign|zero]          # one build, its own process

Z1 is the re-noded D 3.031 state (a designed chart), Z2 and Z3 are the old-layout 3.030 and 3.0325 states (node 0.01 dropped).
The first run's ladder was 3.028 3.026 3.024 3.022 3.020. At D 3.026's end (00:13:16 UTC 6 Dec) the unit `i1153mq-m320` was stopped and
`i1153mq2-m320` started with the ladder 3.028 3.026 3.024 (finished D skipped), so that 3.024 is the last D (tol 1e-28, then a
replan): a D takes about 1.5 h and 3.022 and 3.020 do not fit the budget. The swap's waiter is `swap_mq.sh` (log `swap_mq.log`).
Per D: the quadratic predictor from the three latest converged states, the predicted state marched on Z1's designed chart, h
designed on that profile (eps0 5e-4, kmax 80), the segment planned on the new chart, then `pilot.py --it_max 12 --start_max 0.4
--min_cut 2 --gate_calls 3 --gate_F 1e-3 --tol 1e-12` (feeders), floor_cut 10 on.

## Checks (bars written before the first run)

| check | bar | its control |
|---|---|---|
| B1 the designed chart on the predicted state | model margin >= 0.8 eps0 (4.0e-4), min x_xi >= 0.2 | `--mutate zero` (h = 0) margin -9.31e-4 and `--mutate sign` -3.19e-3 both fail B1 (rc 1) |
| B2 the kernel on that chart | margin >= 0.7 eps0, within 0.1 eps0 of the model | |
| run stops | a non-converged D, or a converged final margin < 3e-4 | |

## Results (M 320, A 1.45e-3, 10 threads, load 6-22 on 20 cores; hp rev 27a20667)

| D | Delta | calls (all lam 1) | start \|F\| | final \|F\| | margin (final) | steps used / own plan | M 320 minus series | series tail |
|---|---|---|---|---|---|---|---|---|
| 3.028 | 2.2929411656406281688 | 3 | 1.00e-2 | 1.42e-15 | 5.483e-4 | 2142 / 1855 | -1.546e-6 | 1.54e-6 |
| 3.026 | 2.2718554641530189244 | 3 | 2.11e-2 | 4.89e-14 | 5.381e-4 | 2084 / 1874 | -3.878e-6 | 3.87e-6 |

"M 320 minus series" is the M 320 solve's Delta minus the M 512 series (k <= 8) Delta; it is not shown to be M 320's discretization
error. Its ratio to the series tail is -1.0016 (3.031, `../renode/`), -1.0039 (3.028) and -1.0020 (3.026): an observation, not a claim.

| D | call | call time | \|F\| after |
|---|---|---|---|
| 3.028 | 1, 2, 3 | 1921, 1631, 1660 s | 1.64e-5, 2.06e-8, 1.42e-15 |
| 3.026 | 1, 2, 3 | 30, 37, 35 min | 5.39e-5, 3.03e-7, 4.89e-14 |

Predictor (`mq_predictions.csv`, written before each run): predicted start \|F\| 0.0324 (3.028, K3 1.2e6) measured 0.01002, K3 3.71e5;
0.01485 (3.026) measured 0.02105, K3 5.26e5.

## Files

- `mq_D<D>_M320.{log,jsonl,json,npz,_ckpt.npz}`: the solve of each D (tag `mq`); `mq_done_D<D>.txt`: its end record; `mqs_D<D>_M320.{log,json,npz}`: its build (start state).
- `control_zero.out`, `control_sign.out`, `mqs_zero_*`, `mqs_sign_*`: the B1 controls (build only).
- `i1153mq.out` (first unit, to the swap), `i1153mq2.out` (second unit), `swap_mq.{sh,log}`, `mq_predictions.csv`.
