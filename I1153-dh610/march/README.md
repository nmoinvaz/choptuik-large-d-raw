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
Then the coordinator's detached unit `i1153mq3-m320` (`march3.sh`, log `i1153mq3.out`, rc `i1153mq3.rc`) ran the same driver at the same
rev from 6 Dec 19:18 UTC with the ladder 3.028 3.026 3.024 3.022 3.020 3.018 ... 3.002 (finished D skipped, so 3.022 was the first
solve): 3.022 converged, 3.020 stopped (`march_stopped.txt`: "D 3.020: pilot.py rc 1, reason floor_cut (2026-12-06 23:32 UTC)"), and
the ladder ended there. `march3.sh` also pushed this folder every 3 h.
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
| 3.024 | 2.2499424415683923887 | 6 + 1 replan | 3.58e-2 | 2.44e-28 (replan 9.65e-29) | 5.464e-4 | 2051 / 1791 | -9.0005e-6 | 9.01e-6 |
| 3.022 | 2.2271229748996523929 | 4 | 4.10e-2 | 2.03e-17 | 5.534e-4 | 1991 / 1812 | -1.9583e-5 | 1.97e-5 |
| 3.020 | not converged (the state's Delta 2.2033047371336760) | 3 | 5.88e-2 | 1.14e-5 (`floor_cut`) | 5.610e-4 | 1889 / not reached | not a result | 4.07e-5 |

3.028 and 3.026 ran to `--tol 1e-12`, 3.024 to `--tol 1e-28` (reason `floor`: call 6 at 2.44e-28, call 5 at 4.84e-28; the replan of the
converged state, `mqr_*`, gives the same Delta to 20 digits), 3.022 to `--tol 1e-12`. The 3.024 value is the one at the call that
reached |F| below 1e-12 (call 4, |F| 5.95e-20): it equals the floor value to 20 digits (2.2499424415683923887385 against
...887393).

"M 320 minus series" is the M 320 solve's Delta minus the M 512 series (k <= 8) Delta; it is not shown to be M 320's discretization
error. Its ratio to the series tail is -1.0016 (3.031, `../renode/`), -1.0039 (3.028), -1.0020 (3.026), -0.9989 (3.024) and -0.9941
(3.022): an observation, not a claim. The series Delta and tail come from `series_march.csv` (`hp/i1153/series_at.py ... --csv`, its
five stored M512 rows recomputed to 1e-12, its `--mutate` control fails).

| D | call | call time | \|F\| after |
|---|---|---|---|
| 3.028 | 1, 2, 3 | 1921, 1631, 1660 s | 1.64e-5, 2.06e-8, 1.42e-15 |
| 3.026 | 1, 2, 3 | 30, 37, 35 min | 5.39e-5, 3.03e-7, 4.89e-14 |
| 3.024 | 1-6 | 1717, 1546, 1657, 1600, 1516, 1531 s | 1.53e-4, 2.27e-6, 3.12e-12, 5.95e-20, 4.84e-28, 2.44e-28 |
| 3.022 | 1-4 | 1502, 1379, 1512, 2133 s | 2.17e-4, 5.86e-6, 5.28e-10, 2.03e-17 |
| 3.020 | 1-3 | 2714, 2716, 3039 s | 3.99e-4, 1.71e-5, 1.14e-5 |

Predictor (`mq_predictions.csv`, written before each run): predicted start \|F\| 0.0324 (3.028, K3 1.2e6) measured 0.01002, K3 3.71e5;
0.01485 (3.026) measured 0.02105, K3 5.26e5; 0.02947 (3.024) measured 0.03579, K3 6.39e5; 0.0576 (3.022, K3 1.2e6 carried over) measured
0.04105, K3 8.55e5; 0.04105 (3.020) measured 0.05881.

## D 3.020: floor_cut

All three calls took lam 1. |F| fell 5.88e-2, 3.99e-4 (cut 147), 1.71e-5 (cut 23), 1.14e-5 (cut 1.5): the cut rule (a call that cuts
|F| by less than 10 below the accept level stops the run) fired at call 3. Delta moved -1.97e-4, +1.57e-4 and +2.15e-7 in the three
calls. The chart was not the stop: the margin stayed positive (5.61e-4 at the fail state). 3.022 and 3.024 cut by 1e4 or more at their
third call. The state is `mq_D3.0200_M320_fail.npz`.

## Files

- `mq_D<D>_M320.{log,jsonl,json,npz,_ckpt.npz}`: the solve of each D (tag `mq`; the 3.020 solve has no `.npz`); `mq_done_D<D>.txt`: its end record; `mqs_D<D>_M320.{log,json,npz}`: its build (start state).
- `control_zero.out`, `control_sign.out`, `mqs_zero_*`, `mqs_sign_*`: the B1 controls (build only).
- `i1153mq.out` (first unit, to the swap), `i1153mq2.out` (second unit), `i1153mq3.{out,rc}` and `march3.sh` (the third unit, from 3.022),
  `swap_mq.{sh,log}`, `march_stopped.txt`, `mq_predictions.csv`.
- `mqr_D3.0240_M320.*`: the replan of the converged 3.024 state (kind `replan` in the CSV).
- `mq_D3.0200_M320_fail.npz`: the 3.020 state at the floor_cut stop (the run's last state; not a result).
- `delta_tilted.csv`: one row per solve, from `python3 i1153/delta_csv.py <this folder> series_march.csv delta_tilted.csv` (`hp/i1153`,
  rev aa8773b8; `--selftest` and its four mutations `probe`, `role`, `build`, `sigma` fire). Six rows: 3.028 and 3.026 (feeders, to
  1e-12), 3.024 (the solve and its replan, converged to the floor), 3.022 (feeder to 1e-12: `role` follows `--tol`, and its |F| is
  2.03e-17, Delta_err 7.0e-20), 3.020 (unconverged, not a result). `sigma` with `sigma_kind` model3x (the column pair of `I1206-mac/step1/tilted_points.csv`) is a model: 3 exp(a + b D), a 669.5437758564784, b
  -227.57986489508423, the tilted points' fit, which reproduces that file's eight model3x values to 1.5e-7 and extrapolates below
  3.031 unchecked; no row's sigma is measured.
- `series_march.csv`: the M512 series (k <= 8) rows at 3.028 to 3.020 and the five stored ones, from `python3 -I i1153/series_at.py
  I1067-dh610/series_D3.0475_M512_N12.npz I1153-mac/p3/pilot_predictions.csv 3.028 3.026 3.024 3.022 3.020 --csv series_march.csv`
  (rev cf72c71a).
