# I1177-win2: predicted times of the rerun's steps (written about 06:55 UTC 5 Dec 2026, after the relaunch, per t5's rule)

Rule (t5, 5 Dec): each step's predicted time stands beside it before the step is read; the log is read when a step reaches
twice its prediction. A step that finishes is entered in the last column. The prediction comes from the pilot's logs of the same recipe
(raw I1177-mm5, D 258.068 at 3 threads, Mac; D 259.8994 at 4 threads), scaled by what the first win2 step showed:
the jump iteration took 2.6 s against the pilot's 3.6 s, and the harmonic-5 step 47 s against 65 s (0.72). The qq stages
(M 32 h13, the M 48 tail) have no win2 measurement yet; their prediction is the pilot's time unscaled.

| step (per point, both at once, 3 threads each) | pilot, 3 threads | predicted, win2 | read the log at | started (UTC) | predicted end | actual |
|---|---|---|---|---|---|---|
| guess + jump (`form_s_lastnode.py guess`, `form_s.py jump`) | 22 s | 15 s | 1 min | 06:51:59 | 06:52:14 | 14 s (06:52:13) |
| M 32 release h5, h7, h9, h11 (dd/qd outer steps) | 16.5 min | 12 min | 24 min | 06:52:30 | 07:04 | D 259.903 8.2 min (07:00:43), D 259.0 11.0 min (07:03:33) |
| M 32 release h13 (qq outer steps) | 11.6 min | 12 min | 24 min | 07:00:43 / 07:03:33 | 07:13 / 07:16 | D 259.903 9.6 min (07:10:21), D 259.0 13.2 min (07:16:43) |
| M 48 resample + tail, release h13 to h23 (qq) | 90 min | 90 min | 180 min | | 08:46 | |
| k* stage (gain, reconv) | 14 min | 14 min | 28 min | | 09:00 | |
| whole job, to `job rc 0` | 133 min | 128 min | 256 min | 06:51:58 | 09:00 | |
| sv.py kfreeze 3 on each final state, 3 threads each | not run in the pilot at this size (the pilot's sv took about 45 min each) | 45 min | 90 min | after the job | about 09:45 | |
| grading, B1 to B5 and the fold test | | 20 min | | | about 10:05 | |

A stage that passes its threshold is read, and reported if it is not progressing; nothing is changed in a run in flight.
The thresholds are checked by `watch_stages.sh` (every minute; it prints one EVENT line and ends, to be re-armed after reading).

## Revision at 07:21 UTC (written before the tail's second outer step ends)

The first qq outer step of the M 48 tail took 337 s at D 259.903 against the pilot's 517 s (0.65), and the h13 step of the M 32 stages 47 s
against 65 s. The tail's prediction stands as written (90 min, read at 180 min) and a second one is added from that ratio:

| step | predicted (revised) | read the log at | D 259.903 starts 07:10:21 | D 259.0 starts 07:16:43 |
|---|---|---|---|---|
| M 48 tail, h13 to h23 | 70 min (the pilot's 90 min at 0.78: between 0.65 of the first step and 1.0) | 140 min | ends about 08:20 | ends about 08:27 |
| k* stage | 14 min | 28 min | | |
| job end | | | about 08:35 | about 08:41 |

`watch_stages.sh` reads at 140 min for the tail from here on.

## Actuals and the sv.py prediction (written 08:28 UTC, before sv.py's LU is read)

| step | predicted | actual |
|---|---|---|
| M 48 tail, h13 to h23 | 70 min (original 90) | D 259.903: 62.1 min (07:10:21 to 08:12:29); D 259.0: tail rc 0 at 08:21:10, 64.5 min |
| k* stage | 14 min | D 259.903: 9.6 min (08:22:02, `job rc 0`); D 259.0: running |
| whole job, D 259.903 | 128 min (06:52 to 09:00) | 90.1 min (06:51:59 to 08:22:02) |

sv.py at kfreeze 3 (the pilot's blob c9cf9248, `--w 6 --iters 16`, 3 threads): the pilot's octo-double LU took 1676 s at D 259.8994 and the whole run about 45 min;
at the 0.65 to 0.7 of the pilot's time that this machine has shown, the prediction is **40 min** (LU 20 to 25 min, 20 subspace iterations after), read at **80 min**.
D 259.903 started 08:22:04, so its prediction ends 09:02; D 259.0 starts when its job ends (about 08:31) and ends about 09:11. Grading takes about 20 min after both.

## Final actuals (09:00 UTC)

| step | predicted | actual |
|---|---|---|
| k* stage | 14 min | 9.6 min (D 259.903), 10.0 min (D 259.0) |
| whole job | 128 min | 90.1 min (D 259.903), 99.2 min (D 259.0) |
| sv.py at kfreeze 3 (LU, then the subspace iterations) | 40 min, read at 80 | 24.1 min (LU 1408 s) and 25.8 min (LU 1501 s) |

No step reached twice its prediction; no log was read for that reason. Every step ran at 0.6 to 0.8 of the pilot's time on this machine, and the original predictions (the pilot's times) were 1.3 to 1.6 times too long.

## The pilot at D 253.06821491606533 (step 3), 2026-12-05 09:21:47 to 11:00:49 UTC

| step | predicted (read at twice) | actual |
|---|---|---|
| guess + jump | 15 s (1 min) | 14 s |
| M 32 release h5 to h11 | 11 min (22) | 11.3 min |
| h13 at M 32 | 13 min (26) | 9.5 min |
| M 48 tail | 65 min (130) | 67.2 min |
| k* stage | 10 min (20) | 10.5 min |
| whole job | 100 min (200) | 99.0 min |

No step reached twice its prediction. The predicted guess distance (+4.046e-11 in Delta, less C) was 4.0459e-11 as found.
