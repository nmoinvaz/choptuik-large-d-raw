# I1177-mm5/below250: #1177 step 2, direct solves below D 250 (desk, then pilot 1 at D 245.6366)

Machine: mm5 (Mac mini, M5 Pro, 18 cores, 48 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1177

Question (t5): does the pilot's recipe (form S, `tools/ladder_new.sh`, kernel d40a9c62, ks_gate 3b3bfc60) reach below D 250,
where the table's chain_fit rows carry fit spreads of 1.4e-15 to 4e-11, and at what cost per point? Order: desk first, then
the first D only, a report before the next. The folder did not exist on origin when the order came; this README starts it.

## Files

- `desk_below250.py`: the desk. `python3 -I desk_below250.py RAW delta_all_a6c12a59.csv desk_below250` from this folder
  (RAW: a raw-data checkout holding the stored solves; needs mpmath). Writes `desk_below250.{txt,json}`, exits 1 if a
  check fails. Controls: `--mutate=var` (x = 1/D for 1/(D-2): check A fails, rc 1, `desk_below250_mutate_var.*`) and
  `--mutate=seed` (1e-12 added to the D 259.0 seed: B and C fail, rc 1, `desk_below250_mutate_seed.*`). B and C do not
  fail under `var`: at degree 4 to 5 the series does not depend on the variable, so they do not test it.
- `delta_all_a6c12a59.csv`: hp/data/delta_all.csv of the code repository (main b9d5cd2e; last changed by a6c12a59).
- `run_below250.sh D THREADS S1,S2,S3`: `tools/run_point.sh` with the sources given and the output in `D<D>/`; same blob checks.
- `stage_watch.py`: sentinel beside the run (stage ends, 2x-predicted-time lateness, the guess-distance rule); `--selftest`.
- `grade_below250.py PILOT JOBDIR RECORD`: grades a finished point against the bars below; `--selftest`, `--mutate=delta|F`.
- `D<D>/`: one pilot each (the layout of `../D259.89943950473935/`).

## What the desk established

The guess of `ladder_new.sh` is the degree-2 Lagrange interpolant in 1/(D-2) through the three nearest M 32 states, Delta
included, so its distance from the final Delta is that interpolant of the sources' final Delta minus the point's. Check A:
it reproduces the distance each stored jump.log recorded, at the four stored pilots, to 5 digits (ratios 1.00002, 1.00000,
1.00000, 1.00000). The same interpolant at degree 4 to 5 through the seven stored direct solves (D 250 to 263) is a series
estimator of the final Delta below 250. It is not part of the recipe, and its spread over degrees is a spread over fit
choices, not a bound. Check B (planted): it predicts D 250 from the six solves above to 2.2e-17 and D 253.068 from the
five above to 1.4e-16. Check C: it agrees with every fit-spread row between D 214.5 and 245.64 within the row's err
(worst 0.59 of it, at D 245.6366; elsewhere 0.04 to 0.12).

## Pilots, predicted distances, bars (written before the run)

| pilot | D | row (err, kind) | guess sources (M 32) | guess - row | stop if guess off by more than (10 x) |
|---|---|---|---|---|---|
| 1 | 245.6366177558899 | 4.0e-11 (fits d10 interp) | 250 h31, 253.068, 255.055 | -4.280e-10 | 4.28e-9 |
| 2 | 228.13125 | 3.9e-11 (fits d6) | 245.637, 250, 253.068 | -1.871e-8 | 1.87e-7 |
| 3 | 216.13125 | 3.4e-11 (fits d6) | 228.131, 245.637, 250 | -2.960e-8 | 2.96e-7 |

Pilot 1's guess is 4.28e-10 off the row's Delta and 4.52e-10 off the series. Pilots 2 and 3 are provisional: their
sources enter at the rows' Delta until solved, and the series bars there (B1s 2.7e-12, 2.3e-11) come from a thin pool.
Each is redone with the previous pilot's real Delta before its run. Each step is chosen so the predicted guess distance
stays within the largest one the recipe has converged (3.0e-8, D 259.8994: start |F| 1.4e-8, 3 jump iterations).

Bars of pilot 1 (`grade_below250.py 1 JOBDIR RECORD` prints each):

| bar | statement |
|---|---|
| B1 | \|direct - row\| <= 4.0e-11, the row's err (a fit spread over fit choices) |
| B1s | \|direct - series\| <= 7.05e-15 (3 x \|degree 5 - 4\| + the seeds' err_sum carried; an estimator, not an enclosure) |
| B2a | final od \|F\| <= 1e-48 |
| B2b | k* stage rc 0 |
| B2c | ks gate's last octo-double change <= 1e-64 |
| B2d | err_xcheck_M / err_sum >= 0.5 (the six stored M 48 solves: 0.70 to 0.99, `grade_below250.py --stored RAW`) |
| B3 | err_sum <= 3e-20 (the stored solves' largest is 1.4e-20) |
| G | the recorded guess's distance (jump.log start Delta minus converged Delta) <= 4.28e-9, and the jump converges |

B2d as first written (err_xcheck_M <= err_sum, step3_plan.md 4's wording) could not fail, since err_sum contains
err_xcheck_M. t5 pointed this out at 12:18 UTC on 12-05, with pilot 1 running (started 12:17:40) and its result unread; it is replaced by the
share bar above. A share under 0.5 means another term of err_sum (err_tail, err_resid) has outgrown the M cross-check.

Predicted: the series is 2.36e-11 above the row, so B1 passes at 0.59 of its bar if the series is right, and the direct
value sits near the top of the row's band. A B1 miss by more than that means the row, not the solve, is off.

## Stoppers as D falls (all measured at D 250 to 263; below 250 is a straight-line reading)

| item | D 263 | D 259.9 | D 255.055 | D 253.068 | reading below 250 |
|---|---|---|---|---|---|
| r = c21/c19 (`tools/kmax_rule.py`, bar 0.05) | 0.00883 | 0.00877 | 0.00868 | 0.00864 | falls, about 0.008 at D 216 |
| pending at h23, c23 (cap 1e-25 triggers h25) | -2.32e-26 | -2.45e-26 | -2.68e-26 | -2.79e-26 | rises, about 4.5e-26 at D 216 |

c23 rises as D falls but stays under the 1e-25 cap on a straight line. Other items, from the records and kstar.json files:

| item | D 263 | D 259.9 | D 258.07 | D 255.055 | D 253.068 |
|---|---|---|---|---|---|
| k* gain (qd) | 3.39e27 | 3.11e27 | 2.95e27 | 2.70e27 | 2.55e27 |
| err_xcheck_M | 1.1e-20 | 6.0e-21 | 8.6e-21 | 1.3e-20 | 1.4e-21 |

The gain falls with D, so the bound shrinks below 250 and the re-converge rule (gain x F > 1e-27, F about 1e-49) fires with
4 orders to spare at every stored point. err_xcheck_M scatters 1.4e-21 to 1.3e-20 over the six M 48 solves with no trend and
sets err_sum. The ks gate lands at about 3.2 n (800 to 810), in steps of 100 from 1.2 n, and the horizon a = max(8, n/400) is
8 for every n below 3200. No item stops form S above D 216 on these readings.

## Time per point (mm5)

| threads | machine | total | tail | k* |
|---|---|---|---|---|
| 4 | mm5, D 259.8994 | 91.8 min | 62.4 min | 10.1 min |
| 3 | mm5, D 255.055, D 258.068 | 131 to 133 min | 89 to 90 min | 14 min |
| 3 | win2, D 253.068 | 99 min | 67 min | 10.5 min |

Pilot 1 runs at 4 threads, as D 259.8994 did, with the other cores idle (nothing else runs on mm5). Predicted stage times
(from D 259.8994, except the jump: the 3-source runs' 14 to 21 s) and the 2x limits at which the sentinel wakes me:

| stage | predicted (s) | 2x (s) | actual (s) |
|---|---|---|---|
| guess + jump | 25 | 50 | |
| ks gate + h5-h11 | 690 | 1380 | |
| h13 | 460 | 920 | |
| tail h13 to h23 at M 48 | 3740 | 7480 | |
| k* | 610 | 1220 | |
| total | 5525 (92 min) | | |

Cost at n = 243.6 against n = 257.9 should be the same or 5 to 15% lower (a guess, not measured). Thread scaling beyond
4 threads is unmeasured.

## Stop rules (step3_plan.md 4, as adapted)

1. Every Newton stage stops at its floor, and no stage is restarted with other settings.
2. The recorded guess off the converged jump by more than 10 x its predicted distance, or a jump that does not converge,
   stops the chain (G; `stage_watch.py` raises it when the jump ends).
3. B1, B1s, B2 and B3 are graded by `grade_below250.py` after `tools/make_records.sh`; a miss is reported and the next D waits.
4. The sentinel wakes me at each stage end and at twice a stage's predicted time. Nothing runs under 12 GB of headroom.

## Pilot 1 (D 245.6366177558899), log

- 12:16:51 UTC: the first launch exited at once on `run_below250.sh`'s usage check (macOS `wc -l` pads its count with spaces,
  so `= 3` failed); no solve ran. Fixed (`tr -d ' '`), relaunched at 12:17:40. Sources: `inputs/D250_h31.npz`, win2's
  `release_ls_h13_D253.0682.npz`, mm5's `release_ls_h13_D255.0550.npz`. 4 threads.
- 12:17:50: guess and jump done in 10 s (predicted 25 s). The jump converged in 2 iterations from start |F| 1.296e-8:
  the recorded guess is 4.516e-10 from the converged jump Delta, 1.06 x the predicted 4.28e-10 (the series' 4.52e-10), under
  the 4.28e-9 limit. Rule G holds. ks gate landed at 790 (3.2 n).
