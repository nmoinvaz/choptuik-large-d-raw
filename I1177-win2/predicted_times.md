# I1177-win2: predicted times of the rerun's steps (written 06:57 UTC 5 Dec 2026, after the relaunch, per t5's rule)

Rule (t5, 5 Dec): each step's predicted time stands beside it before the step is read; the log is read when a step reaches
twice its prediction. A step that finishes is entered in the last column. The prediction comes from the pilot's logs of the same recipe
(raw I1177-mm5, D 258.068 at 3 threads, Mac; D 259.8994 at 4 threads), scaled by what the first win2 step showed:
the jump iteration took 2.6 s against the pilot's 3.6 s, and the harmonic-5 step 47 s against 65 s (0.72). The qq stages
(M 32 h13, the M 48 tail) have no win2 measurement yet; their prediction is the pilot's time unscaled.

| step (per point, both at once, 3 threads each) | pilot, 3 threads | predicted, win2 | read the log at | started (UTC) | predicted end | actual |
|---|---|---|---|---|---|---|
| guess + jump (`form_s_lastnode.py guess`, `form_s.py jump`) | 22 s | 15 s | 1 min | 06:51:59 | 06:52:14 | 14 s (06:52:13) |
| M 32 release h5, h7, h9, h11 (dd/qd outer steps) | 16.5 min | 12 min | 24 min | 06:52:30 | 07:04 | |
| M 32 release h13 (qq outer steps) | 11.6 min | 12 min | 24 min | | 07:16 | |
| M 48 resample + tail, release h13 to h23 (qq) | 90 min | 90 min | 180 min | | 08:46 | |
| k* stage (gain, reconv) | 14 min | 14 min | 28 min | | 09:00 | |
| whole job, to `job rc 0` | 133 min | 128 min | 256 min | 06:51:58 | 09:00 | |
| sv.py kfreeze 3 on each final state, 3 threads each | not run in the pilot at this size (the pilot's sv took about 45 min each) | 45 min | 90 min | after the job | about 09:45 | |
| grading, B1 to B5 and the fold test | | 20 min | | | about 10:05 | |

A stage that passes its threshold is read, and reported if it is not progressing; nothing is changed in a run in flight.
The thresholds are checked by `watch_stages.sh` (every minute; it prints one EVENT line and ends, to be re-armed after reading).
