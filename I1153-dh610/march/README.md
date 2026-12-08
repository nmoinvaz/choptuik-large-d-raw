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

## D 3.020: diagnosis at the fail state (no Newton call, no restart)

`hp/i1153/jac_diag.py` (rev 370236d4; `jac_components.py --selftest` and its mutations `field`, `harmonic`, `parity` fire) on
`mq_D3.0200_M320_fail.npz`, run by `run_jac_diag3020.sh fail` (units `i1153diag3020`, from 19:39 UTC 8 Dec, 10 threads, `--gmres 12`).
Control: `run_jac_diag3020.sh control`, the converged 3.022 state `mq_D3.0220_M320.npz` with a planted perturbation of 1e-7 (unit
`i1153diag3022c`, from 19:43; its sigma are those of the perturbed state and were not compared with the unperturbed one). The f64 step
took 4092 s and 4110 s while the two ran together. Outputs in `diag/` (`.log`, `.json`, `_F.npz` the residual, `_V.npz` the eight
weakest right singular vectors).

Smallest singular values of the Jacobian (sigma; the weight of a unit vector is the square root of its share of the norm; k is the
grid harmonic, the largest odd one being 319). Every vector has centre mass 1.0, Delta component below 1.1e-7 (3.020) and 1e-9 (control).

| # | 3.020 fail: sigma | largest (block, k) | 3.022 control: sigma | largest (block, k) |
|---|---|---|---|---|
| 0 | 2.106e-07 | p1 309, 307, 311 (w 0.38) | 1.516e-07 | p1 313, 311, 315 (w 0.44) |
| 1 | 2.131e-07 | p1 309, 307, 305 | 1.528e-07 | p1 313, 311, 315 |
| 2 | 2.819e-07 | p1 315, 317, 313 | 2.121e-07 | p1 293, 295, 291 |
| 3 | 2.862e-07 | p1 315, 317, 313 | 2.128e-07 | p1 293, 295, 291 |
| 4 | 3.657e-07 | p1 293, 295, 291 | 2.898e-07 | p1 303, 305, 301 |
| 5 | 3.673e-07 | p1 293, 295, 291 | 2.914e-07 | p1 303, 305, 301 |
| 6 | 4.881e-07 | p1 287, 289, 285 | 3.180e-07 | p1 285, 297, 287 |
| 7 | 4.887e-07 | p1 289, 287, 273 | 3.190e-07 | p1 285, 297, 283 |

Both states have the same family: pairs of the centre unknown p1 at harmonics 285 to 317, next to the grid's top. The control's
smallest sigma is the smaller. The 3.030 old-chart state had 1.4e-9 in the centre unknowns p1 and c0; nothing like that is here.

Residual at the fail state (|F| 1.136e-5): block 0 (the centre) 1.136e-5, in field a at k 8 (the log's share at k <= 8 is 0.49; p and
m 1.5e-7 at k 155 to 160; c 1.5e-10); every node block at or below 8.5e-9 (node 4 -> 5: p, k 160). The residual is one smooth
low-harmonic field of the centre block.

The f64 step dz of the first Jacobian (|dz| 4.509e-3, pivots 4.08e-05 to 3.77e+01) and its linear model, |F| 1.136e-5:

| lam | \|F + lam J dz\| / \|F\| | \|F(z + lam dz)\| / \|F\| | control (|F| 6.58e-6, |dz| 3.15e-5): model, actual |
|---|---|---|---|
| 0.5 | 0.5000 | 0.5026 | 0.5000, 0.5000 |
| 1.0 | 1.4e-11 | 0.0106 (1.203e-7) | 1.7e-12, 4.3e-5 (2.80e-10) |
| 1.5 | 0.5000 | 0.4897 | 0.5000, 0.5000 |

The control passes its bar (lam 1 below 1e-2) and the 1.5 step fails it, as it must. The GMRES exact step (3 products, converged)
differs from the f64 step by 3.0e-12, its |F + J x| is 6.9e-21 and its |F(z + x)| is 1.203e-7, the f64 step's value.

What this shows:

- The f64 solve is exact (the model holds to 1.4e-11; GMRES agrees to 3e-12), so a lost digit in the solve is not the cause.
- The weakest directions are the control's family at the same size, so a near-null direction is not the cause.
- The fail state is not a floor. The step the next call would take cuts |F| by 94 (to 1.203e-7), which passes the 10 bar. The
  remainder at lam 1, 1.2e-7, is the second-order term: the deviation from the linear model is 3.0e-8 at lam 0.5 and 1.2e-7 at lam 1.5,
  both within lam^2 times 1.2e-7.
- Call 3 stepped |dz| 0.0294, 6.5 times the step now. Scaling the remainder with |dz|^2 gives 5e-6 for it, against the 1.14e-5 it left.
  Read: call 3 left the range where the linear model holds, and the cut rule fired on that call, not on a floor.

What it does not show: the state before call 3 was not stored, so the step is not replayed, and the scaling uses one direction (the
control's planted direction has a remainder per |dz|^2 that is 50 times larger, so the constant is not one number). No Newton call ran. A
restart from `mq_D3.0200_M320_fail.npz` is t5's decision.

## D 3.020: restart from the fail state (t5, 8 Dec 2026)

t5 chose the restart (a): `run_mqf.sh`, unit `i1153mqf-m320`. pilot.py on `mq_D3.0200_M320_fail.npz` as a fresh solve (tag `mqf`; plan, chart and A
1.45e-3 from the state, 10 threads), with the march's rules for a last D: `--tol` 1e-28, `--min_cut 2`, `--gate_calls 3`, `--gate_F 1e-3`,
`--it_max 12`, and the floor_cut rule at its default 10 (not changed: a later call that cuts |F| by less than 10 stops the run, and that
is a floor), then one replan (tag `mqfr`). The state each call starts from is kept as `mqf_D3.0200_M320_pre<k>.npz` (`pre1` is the
fail state; `save_pre.py`, rev b9810d80, `--selftest` and its two mutations `off1`, `nocopy` fire; log `mqf_save_pre.log`).

Prediction for call 1, written before the run, from the f64 step at the fail state (`diag/diag3020_D3.0200_M320.json`):

| quantity | predicted | basis |
|---|---|---|
| max \|F\| after the call | 1.2e-7 (wrong if outside 0.96e-7 to 1.44e-7) | the f64 step and the GMRES exact step give 1.203e-7 at lam 1 |
| cut, line search | 94, lam 1 | the linear model holds at lam 1 |
| \|dz\| | 4.51e-3 | the same step |
| Delta change | \|dDelta\| 3e-9 to 1.4e-7, about 3e-8; sign not predicted | dDelta / \|dz\| of earlier calls, 6e-7 (3.022 call 3) to 3e-5 (3.020 call 1); jac_diag did not save the step vector |
| margin | 5.6095e-4 to 4 digits | 3.020's call 3 moved it by 3.5e-9 |
| call time | 2700 to 3100 s | 3.020's three calls took 2714, 2716, 3039 s at 10 threads; the machine is idle |

Call 1 measured (21:20 UTC, `mqf_D3.0200_M320.jsonl`): |F| 1.2026e-7 (inside the range), cut 94.5, lam 1, |dz| 4.509e-3, margin 5.60947e-4, all as predicted.
Two misses: dDelta -2.062e-7, 1.5 times above the top of its range (dDelta / |dz| 4.6e-5), and the call took 1305 s (t_jac 1297 s), under half of the
predicted time; the cause of the speed is not known (the earlier calls may have shared the machine).

Call 2 (21:41 UTC, not predicted): |F| 1.20e-7 -> 2.18e-14 (cut 5.5e6), lam 1, |dz| 8.03e-5, dDelta -1.115e-9, 1233 s, margin 5.60947e-4.

Calls 3 to 5 (not predicted): |F| 2.18e-14 -> 6.96e-24 (call 3, |dz| 2.36e-10, dDelta -1.8e-16), -> 1.05e-27 (call 4, 1.2e-19, +2.7e-26), -> 9.27e-28 (call 5,
2.0e-25, -8.4e-31); 1248, 1242 and 1243 s. Call 5 cut by 1.14, below the 10, with |F| below the accept level 1e-20: the rule's residual floor, which ends the
run as `floor`, converged True, as for 3.024 (4.8e-28 -> 2.4e-28). It is not the floor_cut stop (not converged, |F| above 1e-20) of the first attempt.

3.020 converged at M 320 on the re-noded tilted chart, A 1.45e-3 unchanged, 5 calls in 6395 s: Delta 2.2033045297805868301101566011983051689466395504310,
|F| 9.27e-28, margin 5.60947e-4, 1889 tilted steps against the converged state's own plan of 1778. The state each of the 5 calls began from, `pre1` to `pre5`, is kept (`pre6` is the state after call 5).

The replan (`mqfr`, 1778 steps, one call, 1184 s): |F| 9.27e-28 -> 6.09e-28 (cut 1.5, the same residual floor, `floor`, converged True), |dz| 1.8e-25,
Delta 2.2033045297805868301101566011986256436893855864769, margin 5.60947e-4. `delta_tilted.csv` has the three 3.020 rows (`mq`, unconverged;
`mqf`; `mqfr`); M 320 minus series -4.0329e-5 (series Delta 2.203344858646; sigma 5.881883e-08 is the model3x value, not a measurement).

## Files

- `run_mqf.sh`, `i1153mqf.{out,rc}`, `i1153mqf-replan.{out,rc}`: the 3.020 restart (unit `i1153mqf-m320`); `mqf_D3.0200_M320.{log,jsonl,json,npz}`: its solve; `mqfr_D3.0200_M320.{log,jsonl,json,npz}`: its replan; `mqf_D3.0200_M320_pre<k>.npz`: the state call k began from (pre6: after call 5); `mqf_save_pre.log`.
- `mq_D<D>_M320.{log,jsonl,json,npz,_ckpt.npz}`: the solve of each D (tag `mq`; the 3.020 solve has no `.npz`); `mq_done_D<D>.txt`: its end record; `mqs_D<D>_M320.{log,json,npz}`: its build (start state).
- `control_zero.out`, `control_sign.out`, `mqs_zero_*`, `mqs_sign_*`: the B1 controls (build only).
- `i1153mq.out` (first unit, to the swap), `i1153mq2.out` (second unit), `i1153mq3.{out,rc}` and `march3.sh` (the third unit, from 3.022),
  `swap_mq.{sh,log}`, `march_stopped.txt`, `mq_predictions.csv`.
- `mqr_D3.0240_M320.*`: the replan of the converged 3.024 state (kind `replan` in the CSV).
- `mq_D3.0200_M320_fail.npz`: the 3.020 state at the floor_cut stop (the run's last state; not a result).
- `run_jac_diag3020.sh`, `diag/`: the 3.020 diagnosis above (`diag3020_*` the fail state, `diag3022c_*` the control, `i1153diag*.{out,rc}`,
  `start_fail.txt`, `start_control.txt`).
- `delta_tilted.csv`: one row per solve, from `python3 i1153/delta_csv.py <this folder> series_march.csv delta_tilted.csv` (`hp/i1153`,
  rev aa8773b8; `--selftest` and its four mutations `probe`, `role`, `build`, `sigma` fire). Six rows: 3.028 and 3.026 (feeders, to
  1e-12), 3.024 (the solve and its replan, converged to the floor), 3.022 (feeder to 1e-12: `role` follows `--tol`, and its |F| is
  2.03e-17, Delta_err 7.0e-20), 3.020 (unconverged, not a result). `sigma` with `sigma_kind` model3x (the column pair of `I1206-mac/step1/tilted_points.csv`) is a model: 3 exp(a + b D), a 669.5437758564784, b
  -227.57986489508423, the tilted points' fit, which reproduces that file's eight model3x values to 1.5e-7 and extrapolates below
  3.031 unchecked; no row's sigma is measured.
- `series_march.csv`: the M512 series (k <= 8) rows at 3.028 to 3.020 and the five stored ones, from `python3 -I i1153/series_at.py
  I1067-dh610/series_D3.0475_M512_N12.npz I1153-mac/p3/pilot_predictions.csv 3.028 3.026 3.024 3.022 3.020 --csv series_march.csv`
  (rev cf72c71a).
