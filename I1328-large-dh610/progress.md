2026-12-24 23:15 start; worktree and build0 taken over from the earlier start
2026-12-24 23:19 read the solver and the logs; working on the analysis page
2026-12-24 23:21 (a) written (reading.md, notes/RT_LARGE_D.md)
- 2026-12-24 23:36 map script rerun from a full tree; build of the sigma/Galerkin code waits on the first build
- 2026-12-24 23:47 base build done (31 min); building a (few sizes); mapping D 100, 200 in 140 bits; forecast (b) in forecast.md
- 2026-12-25 00:19 (b) nearly done: sigma levels off (M 32: 1.6e-22, 5.6e-25, 4.5e-27, 4.8e-25 at D 20, 30, 40, 100); forecast (c) written, pilot next
- 2026-12-25 00:34 cure 1 (harmonics up to H only) failed its forecast at D 30; cause found (truncation residual / sigma = 1e6 to 3e8); forecast of cure 2 (no weak directions) written, coding it
- 2026-12-25 00:37 cure 2 coded (strong.rs, --cut), building; cap now 19:15 UTC
- 2026-12-25 01:01 staged cut works at D 10 (all digits back from 1e-9 changes); D 30 pilot queued
- 2026-12-25 01:14 D 30.07 solved by cure 2 in dd, |F| 8e-29, Delta 2.3e-13 off; qd stage running
- 2026-12-25 01:36 natural test in: one Jacobian per stage at D 10; control (mu left out) misses by 1e-8 from 1e-9 changes; D 30 qd running
- 2026-12-25 01:44 planted D 10 from 1e-7: 27 digits. queue.sh running D 20 planted, then D 40, 100; an rtshoot-b job of mine ran beside from 01:26 to 01:45 (5 threads), ended
- 2026-12-25 02:13 D 40.02 solved in 84 s (dd); qd down to 1e-31 stable, 1e-33 breaks. Predictor in 1/D. D 100 and D 36 queued
- 2026-12-25 02:25 D 36 from D 20+30 failed at stage 1e-9 (start 6e-3 off). Queue: t5's three checks at D 40 (jobs 7-10), D 100 (11), walk from D 4, 6, 10 (12)
- 2026-12-25 03:00 M 48 at D 40 from the mapped start poor (1.7e-12, the map's own error); will start it from the M 32 solution. The walk from D 4, 6, 10 is running (job 11), then D 100 (12), M 48 (13)
- 2026-12-25 03:08 D 100 solved in dd from the mapped start: 7e-18 from delta_all.csv, constraint 5.9e-20, 214 s; low walk (plain Newton D 10 to 14) running
- 2026-12-25 03:24 plain walk reached D 14 (945 s); cut walk from 11, 12.5, 14 to 15.5 ... 40 running (job 14)
