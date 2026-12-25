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
- 2026-12-25 03:49 own walk: 15.5 (-2e-26) and 17.63 (1.4e-19) solved, 20.04 a false root (constraint 1.5e-7), stopped; restart with closer D's (job 17); D 100 qd running (job 15)
- 2026-12-25 04:21 D 40 M 48: constraint 4.6e-24 (M 32: 1.5e-15), Delta within 4.5e-16; 36 directions below 1e-31 against 16 at M 32. Last node test at D 20.04 running (job 19)
- 2026-12-25 04:28 last node at .7: refuted at D 20.04 (worse start, not solved); walk2 with closer D's started (job 20)
- 2026-12-25 04:50 own walk with closer D's: 18.44 (6.7e-20), 20.04 (1.7e-20) solved with nothing left out, 21.91 in its last stage; about 7 min a point
- 2026-12-25 05:18 D 25.83 failed from 1/D (start 4e-6 off in the weak directions). Predictor in D^-1/2 with 8 states misses by 3e-9 instead of 1e-7; coded, building, walk goes on with it (job 22)
- 2026-12-25 05:34 own walk: D 25.83 solved from the D^-1/2 start with nothing left out, Delta 2.4e-19 off, 9 min; going on to 49.4 (job 22)
- 2026-12-25 05:55 own walk: 28.06 (3e-18), 30.46 solved, nothing left out; 33.1 running; the walk to 100 is queued (job 23)
- 2026-12-25 06:25 own walk: 33.09 solved, 35.83 failed at stage 1e-22 (start 5e-9 off). 14 to 16 states instead of 8 make the start 500 times better; the walk goes on with them (job 23)
- 2026-12-25 06:42 own walk: 35.83 solved from 16 states in one step a stage (start 3e-16 off in Delta), 7.7 min; 38.86 running
- 2026-12-25 07:21 own walk: 37.28 and 38.86 solved; the start's miss grows 15 times a point from there; M 48 at 38.86 runs to see whether M 32's aliases do it
- 2026-12-25 08:06 M 48 at D 38.86 gives M 32's Delta to 27 digits, constraint 1.4e-17 to 3.9e-27. d4 at the center has a part that grows 20 times per 4% of D, which the predictor cannot follow; 40.02 runs with more stages and a finer Taylor plan
- 2026-12-25 08:26 walk in double-double alone drifts: Delta off by 1.8e-14 at D 42 to 5e-12 at D 54, since d4 harmonics 0.5 and 1.5 at the center are below its cut and pull on Delta by 2.7 and 0.1. The walk needs quad-double. Testing whether M 32's alias is what grows in d4
- 2026-12-25 08:52 D 38.86 solved a second time from the walk's list, same root to 5e-22 in Delta. The walk goes on in quad-double to cut 1e-36, one Jacobian kept over the stages (--chord=1)
2026-12-25 09:11 UTC: found D's constants rounded to double-double in the qd solves; fixed in eqs.rs, building; walk at 42.18 stopped
2026-12-25 09:28 UTC: walk with the new constants: 15.5 to 20.04 re-solved, 21.91 running, then 23.8 on; rebase on main started
- 2026-12-25 09:52 UTC: branch rebuilt on origin/main 7e0f794e7 (3 commits, tip a8708d6ec): constants hold an octo-double value for quad and octo lanes and the parameter's own for jets. Unit test passes, and fails (6e-33) on the old form; cli.rs 5 of 5; --slope against difference quotients at D 4 and 3.05: 1.5e-8 and 5.3e-7, a quarter of that at half the step, same digits before and after; dd state at D 3.05 same bytes as main. Walk at 23.83
- 2026-12-25 10:06 UTC: job 34 stopped at 23.83 (start too far for quad-double alone); job 35 re-solves the old walk's points to 38.86 and predicts from 42.18
- 2026-12-25 10:31 UTC: 9 points re-solved to 38.86 with the new constants; 42.18 stopped on a Jacobian kept from a poorer state, fixed in strong.rs, job 36 builds and walks on from 42.18. SOLVED line names what is left out; tests of --cut and --harm added, cli.rs 7 of 7
- 2026-12-25 10:50 UTC: D 42.18 solved from the predicted start: 11 left out below 1e-36, Delta 4.7e-16 from the table, constraint 6.2e-16, 8.5 min; walk goes on to 100 (job 36)
- 2026-12-25 11:02 UTC: D 45.63 stopped: noise in d4's last harmonics at the center (quad-double's floor over sigma), kept by the cut, grew 60 times a point through the predictor. They now start at zero (--center_top=12); walk again from 40.02 (job 37)
- 2026-12-25 11:28 UTC: starting d4's last harmonics from zero made it worse (off the solution by 6e-15, constraint 1.4e-14); option removed. Now the predictor takes the high harmonics from fewer states (--taper=7), walk again from 40.02 (job 39)
- 2026-12-25 11:45 UTC: D 40.02 with the cut falling from 1e-10 instead of 1e-20: 207 s, constraint 1.2e-17, Delta 3.3e-23 from hp's value without pins; walk on (job 40)
- 2026-12-25 12:06 UTC: walk at D 51.691398, 3 min a point, constraints below 1e-16
- 2026-12-25 12:31 UTC: walk at D 63.70336; a new Jacobian at cut 1e-20 and a last cut 1e-20 (t5) added (3eb32a5c2)
- 2026-12-25 12:49 UTC: walk at D 75, note text drafted, SOLVED count fixed (binary x), cli tests 7 of 7
- 2026-12-25 13:28 UTC: walk solved D 100 (13:26); --inner added; testing whether the weak directions break the constraint
- 2026-12-25 14:20 UTC: control at D 100 (prediction moved in Delta): 1e-6 fails at the cut 1e-40 (step accepted at 1/32), 1e-8 comes back to 7.4e-11 at 1e-40, lower cuts running; D 4, 6, 10 return their digits; cli tests 7 of 7
2026-12-25 14:36 note, tables and CSVs committed; all five lints exit 0; tip sent to t5. Next: the center-series test, then M 48 and 24 at D 100 (job 57 running).
2026-12-25 14:46 center-series test done: moved states' series grow, solved one's falls; d4's tail returns planted harmonics at D 30.46. Next --tail=J in strong.rs.
2026-12-25 15:17 CORRECTION: tail3's moved states moved d4(0) alone, off the light cone's regularity; along the true weak direction the order-12 coefficient is 1e6-1e7 times less sensitive; --centre=J at J 4-12 fails (steps 1e-2 to 1). t5 told.
2026-12-25 16:43 benchmark (1) sent (RT 202 s against Gundlach 27 s pinned, 805 s to harmonic 11); radius of the cone series 0.935 to 0.484 from D 20 to 105; layouts .8 and .7 judged by three numbers; Gundlach at D 1000 running since 16:33 (cap 17:03).
- 17:16 t5 asks for: the note with four parts (benchmark tables, why form S needs fewer digits, digits table, two dead ends). solver/rt/gundlach_sigma.py written: form S's weakest direction by number of harmonics solved; D 100: 2.0e-11 with 3, 6.3e-28 with 13. Walk: D 110 done 17:13.
- 17:34 .7 layout re-opened (low harmonics gain 28-33 decades at D 100); forecast at D 130-150 written; D 130 solved at .9 (+2.5e-14 off the table); seven.sh queued after the walk; note's four parts drafted (scratch/note.py).
- 2026-12-25 18:32 UTC: note with the four parts pushed; D 130 at last node .8 solves to the cut 1e-30 (Delta 2.53e-14 off, as at .9), stalls at 1e-34; building --leap for D 140
- 2026-12-25 18:55 UTC: first leap at D 140 on .8: Delta 7.2e-10 to -9.0e-11 off, |F| 1.3e-4; strong solve on .9 running. --leap needed a second build (option list in main.rs)
- 2026-12-25 19:12 UTC: D 140 by the loop: 7.2e-10, -9.0e-11, -2.6e-12 off; note and report pushed; round 3 running, D 150 next, test ends 20:00
- 2026-12-25 19:30 UTC: D 140 solved to -2.6e-13 (four rounds); D 150's strong solve running from the prediction
- 2026-12-25 19:55 UTC: D 145 -6.6e-11 after two rounds, D 150 not started; note, report and branch pushed; test ended
