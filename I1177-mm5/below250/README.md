# I1177-mm5/below250: #1177 step 2, direct solves below D 250 (desk, pilots 1 and 2 at D 245.6366 and 228.13125, desk for pilot 3)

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
- `desk_below250_p2.{txt,json}` (and `_mutate_{var,seed,solved}`): the desk redone with pilot 1's solve in the pool, for pilots 2
  and 3: `desk_below250.py RAW delta_all_a6c12a59.csv desk_below250_p2 --solved=245.6366177558899:I1177-mm5/below250/D245.6366177558899/record.jsonl`.
  Checks A to C are unchanged (the seven stored solves); check P tests the solved pilot against the series from those seven
  (`--mutate=solved`, 1e-13 added to pilot 1's Delta, fails it, rc 1; `seed` fails B and C, `var` fails A). The first desk's files
  stay as written before pilot 1's run; the script has since gained `--solved`, the guess-weights line and `B3_bar`, and without
  `--solved` it reproduces that plan exactly (`B3_bar` 3e-20 aside, which is the grader's default).
- `delta_all_a6c12a59.csv`: hp/data/delta_all.csv of the code repository (main b9d5cd2e; last changed by a6c12a59).
- `run_below250.sh D THREADS S1,S2,S3`: `tools/run_point.sh` with the sources given and the output in `D<D>/`; same blob checks.
- `stage_watch.py`: sentinel beside the run (stage ends, each tail harmonic's state, 2x-predicted-time lateness, the guess-distance
  rule); `--selftest` (12 of 12), `--times JOBDIR` prints a finished job's events.
- `timing_below250.py RAW timing_below250.txt`: stage times of the reference job and the finished pilots, and the power-law prediction.
- `errsum_trend.py RAW`: err_sum from D 267 down, the stored M 48 solves (the Delta table's rows) and the pilots' records, as a table and as
  ratios to the largest above D 250 (`errsum_trend.txt`; `--mutate=drop267` leaves out D 267 and D 265.08 and changes the largest).
- `rss_sample.sh OUT PID`: the process tree's resident memory and the machine's headroom every 30 s into `OUT/rss.log`.
- `grade_below250.py PILOT JOBDIR RECORD [--desk=desk_below250_p2.json]`: grades a finished point against the bars; `--selftest`
  (13 of 13), `--mutate=delta|F`, `--stored RAW`.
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

## Stoppers as D falls (measured at D 250 to 263 and in pilots 1 and 2; below D 228 is a straight-line reading)

| item | D 263 | D 259.9 | D 255.055 | D 253.068 | D 245.64 (P1) | D 228.13 (P2) | reading below 250 |
|---|---|---|---|---|---|---|---|
| r = c21/c19 (`tools/kmax_rule.py`, bar 0.05) | 0.00883 | 0.00877 | 0.00868 | 0.00864 | 0.00848 | 0.00809 | falls, about 0.008 at D 216 (P2 on that line) |
| pending at h23, c23 (cap 1e-25 triggers h25) | -2.32e-26 | -2.45e-26 | -2.68e-26 | -2.79e-26 | -3.20e-26 | -4.49e-26 | rises, about 5.4e-26 at D 216 (a line through P1 and P2: -5.36e-26) |

c23 rises as D falls but stays under the 1e-25 cap on a straight line (1.9x margin at D 216). Other items, from the records and kstar.json files:

| item | D 263 | D 259.9 | D 258.07 | D 255.055 | D 253.068 | D 245.64 (P1) | D 228.13 (P2) |
|---|---|---|---|---|---|---|---|
| k* gain (qd) | 3.39e27 | 3.11e27 | 2.95e27 | 2.70e27 | 2.55e27 | 2.01e27 | 1.06e27 |
| err_xcheck_M | 1.1e-20 | 6.0e-21 | 8.6e-21 | 1.3e-20 | 1.4e-21 | 2.5e-20 | 5.6e-20 |

The gain falls with D, so the bound shrinks below 250 and the re-converge rule (gain x F > 1e-27, F about 1e-49) fires with
4 or more orders to spare (gain x F: P1 3.0e-22, P2 1.8e-22). err_xcheck_M, which sets err_sum, is the item that moves. Over the
stored solves from D 267 down to 253 it scatters 1.4e-21 to 2.4e-20 with no trend; P1 (2.5e-20) is at the top of that scatter,
and P2 (5.6e-20) is 2.2 x P1 and 2.3 x the largest stored value, a rise at the low-D end (`errsum_trend.txt`, below). The ks gate
lands at about 3.2 n (760 to 810), in steps of 100 from 1.2 n, and the horizon a = max(8, n/400) is 8 for every n below 3200.
No item stops form S above D 216 on these readings; err_sum is the one to watch.

err_sum from D 267 down (`errsum_trend.py`; the stored rows are the Delta table's, at the two digits stored there; the pilots'
are from their records):

| D | err_sum | from |
|---|---|---|
| 267 | 2.40e-20 | table (the record on raw main: 2.4424e-20) |
| 265.08 | 9.2e-21 | table |
| 263 | 1.2e-20 | table |
| 259.9 | 6.3e-21 | table |
| 259.0 | 2.9e-21 | table |
| 258.07 | 8.7e-21 | table |
| 255.055 | 1.4e-20 | table |
| 253.068 | 1.5e-21 | table |
| 245.64 (P1) | 2.56e-20 | record, 1.07 x the largest above D 250 |
| 228.13 (P2) | 5.58e-20 | record, 2.32 x the largest above D 250, 2.18 x P1 |

The rise is real: err_sum was at most 2.4e-20 at every solve above D 250 and went to 2.6e-20 and 5.6e-20 in the two pilots. The
first desk and the P1 result quoted "the stored solves' largest is 1.4e-20". That used the six solves of `--stored`, and left out D 267
(2.4e-20) and D 265.08 (9.2e-21), whose M 48 solves are in the Delta table and on raw main. The correct largest is 2.4e-20, so P1
was 1.07 x it, not 1.8 x. The B3 bar of 3e-20, set from 1.4e-20, was then too close to the scatter; B3 at 1e-19 for pilots 2 and 3
(t5 accepted it, set before their runs) is 1.8 x P2's err_sum. `errsum_trend.py --mutate=drop267` reproduces the 1.4e-20 reading
and shows the maximum depends on those two rows.

## Time per point (mm5)

| threads | machine | total | tail | k* |
|---|---|---|---|---|
| 4 | mm5, D 259.8994 | 91.8 min | 62.4 min | 10.1 min |
| 3 | mm5, D 255.055, D 258.068 | 131 to 133 min | 89 to 90 min | 14 min |
| 3 | win2, D 253.068 | 99 min | 67 min | 10.5 min |
| 4 | mm5, D 245.6366 (P1), alone on the machine | 72.3 min | 49.4 min | 7.7 min |
| 4 | mm5, D 228.13125 (P2), tail and k* beside P3 | 86.8 min | 57.7 min | 10.5 min |

Pilot 1 runs at 4 threads, as D 259.8994 did, with the other cores idle (nothing else runs on mm5). Predicted stage times
(from D 259.8994, except the jump: the 3-source runs' 14 to 21 s) and the 2x limits at which the sentinel wakes me:

| stage | predicted (s) | 2x (s) | actual P1 (s) | ratio |
|---|---|---|---|---|
| guess + jump | 25 | 50 | 10 | 0.40 |
| ks gate + h5-h11 | 690 | 1380 | 515 | 0.75 |
| h13 | 460 | 920 | 387 | 0.84 |
| tail h13 to h23 at M 48 | 3740 | 7480 | 2962 | 0.79 |
| k* | 610 | 1220 | 464 | 0.76 |
| total | 5525 (92 min) | | 4338 (72.3 min, 12:17:40 to 13:29:58 UTC) | 0.79 |

No stage was late. Against the reference job the total ratio is 0.79 (`timing_below250.txt`: total ~ D^p with p = 4.2 from the
two totals, which predicts 53 min at D 228.13 and 42 min at D 216.13, alone on the machine with 4 threads; an extrapolation
of two points, and the stage ratios spread 0.75 to 0.84). Thread scaling beyond 4 threads is unmeasured.

Pilot 2 (D 228.13125, 13:37:37 to 15:04:22 UTC) took 5205 s (86.8 min), 1.20 x P1 and 1.64 x the 53 min the power law
predicted. Cost per point does not fall monotonically with D:

| stage | P1 (s) | P2 (s) | P2 / P1 |
|---|---|---|---|
| guess + jump | 10 | 11 | 1.10 |
| ks gate + h5-h11 | 515 | 713 | 1.38 |
| h13 | 387 | 390 | 1.01 |
| tail h13 to h23 at M 48 | 2962 | 3462 | 1.17 |
| k* | 464 | 629 | 1.36 |
| total | 4338 | 5205 | 1.20 |

- The gate stage cost more because P2's guess is 40 x farther from its jump Delta (1.825e-8 against 4.5e-10): h11 needed one full
  outer step and h5 a second qd trial. Each outer step took the same 116 to 118 s as in P1. P2 ran alone through the jump,
  gate and h13 stages (until 13:56:11), so this is not contention.
- The tail and the k* stage ran beside P3 (4 threads each, 8 of 18 cores, 1.2 GB), and are 1.17 x and 1.36 x P1's. P1's tail
  harmonics took about 460 s each (h15 to h21); P2's took 522, 522, 557 and 594 s. Contention is confounded with the D
  dependence here and one pair of runs cannot separate them. The per-point cost to quote is P1's alone-on-the-machine 72 min,
  and P2's 87 min as the cost with a second job beside it.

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
- 12:26:25 ks gate + h5-h11 (515 s), 12:32:52 h13 at M 32 (387 s; octo-double gate change 2.88e-69, qd check max |F| 6.24e-53,
  held to full dDelta -7.258e-15). Tail at M 48 from the resampled h13 state: h13 12:50:02, h15 12:57:41, h17 13:05:19,
  h19 13:13:01, h21 13:20:43, h23 13:22:13 (the last harmonic is released at its first outer step, 0 steps taken); end of tail 13:22:14.
  k* stage 13:22:14 to 13:29:58 (464 s). `D245.6366177558899/run.log` has the stage lines.

## Pilot 1 result (graded by `grade_below250.py 1 D245.6366177558899 D245.6366177558899/record.jsonl`, `grade.txt`)

Delta 1.685676920135983106925320333861601737127; err_sum 2.56e-20 = err_xcheck_M 2.53e-20 (the M 32 to 48 shift of the h13
re-converge, the same measure as in the stored records) + err_resid 3.0e-22 (k* gain x F before the re-converge, as in the
stored records) + err_tail 2.2e-25. Kernel d40a9c62 (`pre.log`); the pinned-blob checks of `run_below250.sh` passed (it exits 9 on a mismatch).

| bar | measured | verdict |
|---|---|---|
| B1 \|direct - row\| <= 4.0e-11 | 2.364e-11, direct above the row, 0.59 of err (predicted 0.59) | HIT |
| B1s \|direct - series\| <= 7.05e-15 | 1.006e-16 (series above the direct; 70 x inside the bar) | HIT |
| B2a final od \|F\| <= 1e-48 | 1.349e-57 | HIT |
| B2b k* rc 0 | rc 0 13:29:58 | HIT |
| B2c gate's last change <= 1e-64 | 2.88e-69, gate ks 790 | HIT |
| B2d err_xcheck_M / err_sum >= 0.5 | 0.988 | HIT |
| B3 err_sum <= 3e-20 | 2.56e-20 (0.85 of the bar; the stored solves' largest was 1.4e-20) | HIT, close |
| G guess distance <= 4.28e-9 | 4.516e-10 = 1.06 x predicted 4.280e-10 | HIT |

The grader's mutations fail as they should on this record (`--mutate=delta` fails B1 and B1s, `--mutate=F` fails B2a, rc 1).

- The series, which does not enter the recipe, predicted the solve to 1.0e-16 from a step of 4.4 below the nearest solve (D 250
  to 245.64); the table's chain_fit row is 2.4e-11 below it. The row's err (4.0e-11, a fit spread over fit choices) covers
  that, and the solve says the row's value sits low by about 0.6 of its err. The direct solve is the reference for the weak-pivot
  rows between 245.7 and 250 (t5's).
- `tools/kmax_rule.py` (`kmax_rule.txt`): c19 +2.539e-21, c21 +2.153e-23, c23 -3.202e-26, r = 0.00848 (bar 0.05), h23 took
  0 steps with pending -3.20e-26 (cap 1e-25): kmax 23 suffices, no h25.
- k* stage (`kstar/kstar.json`): k* 15, gain 2.008e27, F before 1.5e-49, bound before 3.0e-22; gain x F exceeds the 1e-27
  rule by 5 orders, so it re-converged: F after 4.4e-75, Delta moved by 8.45e-32.
- Memory: peak 0.58 GB resident for the whole process tree (sampled every 30 s, `rss.log`, 142 samples) and 37.6 GB headroom at
  the least. Nothing in the run is near a memory limit.
- A state's own Delta differs from its record's final Delta by +9.6e-17 for P1's h13 state and +9.2e-17 for D 253.068's (measured
  from the npz vectors), and by 3e-40 for `D250_h31`. A guess source's Delta is the state's, so the desk's pool (final Delta)
  differs from the recipe's by 1e-16 at most, 9 orders under the guess distances.

## Pilot 2 (D 228.13125), log

- 13:37:37 UTC launch (`run_below250.sh`, 4 threads, alone on the machine). Sources: P1's h13 state, `inputs/D250_h31.npz`, win2's
  `release_ls_h13_D253.0682.npz`; kernel d40a9c62 (`pre.log`).
- 13:37:48: guess and jump done in 11 s. The jump converged in 3 iterations from start |F| 1.154e-7 (to 3.1e-29). The recorded guess
  is 1.8250e-8 from the converged jump Delta, 1.00 x the predicted 1.825e-8, under the 1.825e-7 limit. Rule G holds. ks gate landed at
  770 (octo-double change 1.23e-67, bar 1e-64).
- 13:49:41 ks gate + h5-h11 (713 s: h11 needed one full outer step and h5 a second qd trial), 13:56:11 h13 at M 32 (390 s).
  Pilot 3 started at 13:56:54 from this h13 state and ran beside P2 from here on.
- Tail at M 48 from the resampled h13 state: h13 14:15:18, h15 14:24:00, h17 14:32:42, h19 14:41:59, h21 14:51:53, h23 14:53:51
  (0 steps taken), end of tail 14:53:53. k* stage 14:53:53 to 15:04:22 (629 s). `D228.13125/run.log` has the stage lines.
- No stop rule fired and `stage_watch.py` raised no LATE flag. Its END lines (`watch.out`) read 1.80 x (gate), 1.48 x (h13), 1.61 x
  (tail) and 1.80 x (k*) of a prediction scaled from P1 alone (`--scale=0.574`), under its 2 x flag. I read the gate stage's log:
  extra outer steps, each cutting |F| by far more than 10 x.

## Pilot 2 result (graded by `grade_below250.py 2 D228.13125 D228.13125/record.jsonl --desk=desk_below250_p2.json`, `grade.txt`)

Delta 1.688846839837873778610112945047632363212; err_sum 5.58e-20 = err_xcheck_M 5.56e-20 + err_resid 1.83e-22 + err_tail 2.4e-25.
The record's Delta is the k* stage's Delta (1.688846839837873779095513440004917694572) plus the changes beyond k*
(-4.854e-19, `changes_beyond_kstar`). Kernel d40a9c62; the pinned-blob checks passed.

| bar | measured | verdict |
|---|---|---|
| B1 \|direct - row\| <= 3.9e-11 | 4.093e-12, 0.10 of err (the desk's series - row was -4.1e-12) | HIT |
| B1s \|direct - series\| <= 1.57e-12 | 6.693e-15 | HIT |
| B2a final od \|F\| <= 1e-48 | 5.116e-58 | HIT |
| B2b k* rc 0 | rc 0 15:04:22 | HIT |
| B2c gate's last change <= 1e-64 | 1.23e-67, gate ks 770 | HIT |
| B2d err_xcheck_M / err_sum >= 0.5 | 0.997 | HIT |
| B3 err_sum <= 1e-19 | 5.58e-20 (0.56 of the bar; 2.2 x P1, 2.3 x the largest above D 250, see the trend above) | HIT |
| G guess distance <= 1.825e-7 | 1.8250e-8 = 1.00 x predicted | HIT |

`--mutate=delta` fails B1 and B1s, `--mutate=F` fails B2a (both rc 1), and `--selftest` passes 13 of 13.

- B1s: the series, which is not part of the recipe, predicted the solve to 6.7e-15 from a step of 17.5 below P1 (D 245.64 to 228.13);
  the table's chain_fit row is 4.1e-12 above it, 0.10 of the row's err (3.9e-11, a spread over fit choices).
- `tools/kmax_rule.py` (`kmax_rule.txt`): c19 +3.024e-21, c21 +2.446e-23, c23 -4.485e-26, r = 0.00809 (bar 0.05), h23 took 0 steps
  with pending -4.49e-26 (cap 1e-25): kmax 23 suffices, no h25.
- k* stage (`kstar/kstar.json`): k* 15, gain 1.0645e27, F before 1.72e-49, bound before 1.83e-22; gain x F exceeds the 1e-27 rule by
  5 orders, so it re-converged: F after 3.5e-75, Delta moved by 6.65e-32.
- err_sum is 2.18 x P1's and 2.3 x the largest of the eight stored solves above D 250 (`errsum_trend.txt`). It sits in err_xcheck_M
  (the M 32 to 48 shift at h13), not in the tail. Pilot 3's h13 tail step already shows +5.3e-20 (not a prediction made before the run).
- Memory: peak 0.82 GB resident for the whole process tree (`rss.log`, 173 samples, sampled every 30 s) and 31.7 GB headroom at the
  least, with P3 running beside it.

## Pilots 2 and 3 with pilot 1's real Delta (`desk_below250_p2.txt`; written before their runs)

The first desk's rows for pilots 2 and 3 used the row's Delta for pilot 1. Redone with pilot 1's solve in the pool:

| pilot | D | row (err) | guess sources (M 32) | guess weights | guess - row (guess - series) | 10 x | series - row | B1 | B1s | B3 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 228.13125 | 3.9e-11 | P1 h13 state, 250 h31, 253.068 h13 | +19.5, -39.2, +20.7 | -1.825e-8 (-1.825e-8) | 1.83e-7 | -4.1e-12 (0.11 of err) | 3.9e-11 | 1.57e-12 | 1e-19 |
| 3 | 216.13125 | 3.4e-11 | P2 h13 state, P1 h13 state, 250 h31 | +2.9, -6.9, +5.0 | -2.976e-8 (-2.976e-8), P2 at its row's Delta | 2.98e-7 | -3.1e-12 (0.09 of err) | 3.4e-11 | 1.61e-11 | 1e-19 |

- Pilot 2's guess distance is 0.61 of the largest the recipe has converged (3.0e-8, D 259.8994). Pilot 3's is 0.99 of it: at the
  edge of what has been done, with the first jump of the recipe that may need more than 3 iterations. The same stop rule holds
  (10 x its predicted distance, or a jump that does not converge, stops the chain).
- B3 for pilots 2 and 3 is 1e-19 (4 x pilot 1's err_sum), since err_xcheck_M reached 2.5e-20 at pilot 1 and the first desk's bar
  (3e-20) was set from a largest of 1.4e-20. It can still fail: a 4 x jump in err_sum is not scatter. B1s is provisional for
  pilot 3 until pilot 2's Delta is in (the desk is rerun with `--solved` for both).
- Pilot 3 without pilot 2's state would take 245.637, 250, 253.068 as sources: guess distance -8.29e-8, 2.8 x the largest converged.
  So pilot 3 cannot start with pilot 2; it starts when pilot 2's `rls13/release_ls_h13_D228.13*.npz` is written, about 15 min
  after pilot 2's start (pilot 1's h13 state took 15.2 min). Pilot 2 needs only pilot 1's h13 state, which exists.
- The two together use 8 of the 18 cores and about 1.2 GB. Their times are confounded by running together (shared memory
  bandwidth); the per-point cost to quote is pilot 1's, which ran alone.
