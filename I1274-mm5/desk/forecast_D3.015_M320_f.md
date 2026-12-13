# Forecast, D 3.015 M 320 on a fresh plan (nh3150r -> nh3150f, then rii.py), lane B (written 2026-12-13 11:04 UTC, before the run (pilot start 11:04:30); order of t5, 11:01 UTC)

Why: job 6 against job 5b showed a reading on an inherited-plan state off by 2.4e-7 relative in lam (2.8e-8 in gamma). F585 (D 3.015, `D3.015_M320_vs/`, state `nh3150r_D3.0150_M320.npz`, plan stored = inherited plan of 2366 steps, |F| 1.38e-22 on it) is the same kind of reading. Here the state is first re-solved on a fresh plan exactly as nh3115f (`pilot.py --replan --replan_all --tol_step 1e-32 --hmax 0.05 --it_max 8 --tol 1e-26 --floor_cut 10`, tag nh3150f, 8 threads, hp rev 59e8fc15), then `rii.py` runs on that state as job 5b (valley layout, `--plan stored` now the fresh plan, sigma 8.2355, no Newton, tol 1e-15, 8 threads).

Plan-only run (`D3.015_M320_f/chk/chk.log`, 2 threads, 54 s): steps per segment [3, 4, 9, 17, 37, 91, 1601, 65, ...] -> [4, 7, 14, 31, 72, 225, 1827, 78, 70, 58, 53, 45, 54, 47, 50, 63, 87, 145, 144, 144] (2366 -> 3218); tilted segment 1601 -> 1827; state 0 |F| 2.07e-16 (nh3115r was 2.24e-09 on its fresh plan), Delta 2.1386203576293861.

By the rule of nh3115f (call 1: |F| -> c |F|^2 with c = 174): 174 x (2.07e-16)^2 = 7.5e-30, below the 1e-27 floor, so one call should end at the floor and the solve stop by tol. The step the call takes scales with |F|: nh3115f's |dz| 7.8e-06 at |F| 2.24e-09 gives max|dz| about 7e-13 here, and dDelta about 4e-4 |F|0 = 8e-20.

## Pilot (pilot.py), nh3150f

| quantity | forecast | range |
|---|---|---|
| calls | 1, then reason tol | 1 to 2 (2 if call 1 ends above 1e-26, 15%) |
| \|F\| after call 1 | 1e-27 | 5e-28 to 1e-26 |
| max\|dz\| of call 1 | 7e-13 | 1e-13 to 1e-11 |
| dDelta of call 1 | 8e-20 in size, sign not forecast | 1e-21 to 1e-17 |
| final Delta | 2.1386203576293861 | 2.138620357629386 to 2.138620357629387 |
| seconds per call | 1500 s | 1100 to 2200 (3218 steps against nh3115f's 4158, 8 threads, nullvec.py's 10 threads beside) |
| whole run | 1700 s (start 11:04, end about 11:33) | 1300 to 2600 |
| peak memory (max RSS) | 2.3 GB | 1.7 to 3.0 |
| converged (reason tol) | yes | |

## rii.py on nh3150f (valley, stored plan = the fresh plan, sigma 8.2355, no Newton)

Per-step cost of the earlier block runs: job 4 rerun 2.63 s per plan step (6217 s, 2366 steps), job 5b 3.04 (13937 s, 4583), job 6 3.48 (8809 s, 2531; machine shared with the weak runs). Taken 3.0 s x 3218.

| quantity | forecast | range |
|---|---|---|
| layout steps | 3218 | 3218 to 3300 |
| chart check \|F\| on the layout | 1e-26 | 1e-27 to 1e-24 |
| pivots | 2.9e-05 .. 1e3 | min 1e-5 to 1e-4, max 1e3 to 1e4 |
| factor seconds | 9600 s | 7500 to 13000 |
| peak memory | 2.8 GB | 2.3 to 3.6 |
| steps | 3 | 3 to 4 |
| step 1 change in lam | -4.4e-05 or +4.4e-05 (sigma 8.2355 is 4.4e-05 above F585's lam) | 1e-5 to 1e-4 |
| seconds per step | 170 s | 110 to 260 |
| whole run | 10300 s (about 11:33 to 14:25) | 8000 to 14000 |
| lam | 8.2354556114722 | 8.23545 to 8.23546 |
| lam minus F585's lam (8.235455611472207770) | 1e-12 in size | 1e-14 to 1e-9 (80%); above 1e-8 (the size of job 6's gap) 3% |
| gamma = 1/lam minus F585's gamma (0.121426190265293096) | 1e-13 in size, same relative as lam | |
| last \|dlam\| / lam | 1e-17 | 1e-21 to 1e-15 |
| residual max\|M(lam)x\|/max\|x\| | 1e-23 | 1e-26 to 1e-19 |

Why the gap is small: F585's state solves its own plan to 1.4e-22, and the fresh plan sees it at 2.1e-16, so the state offset is about 7e-13 against job 6's 5e-06 (|F| 1.4e-9), and job 6's lam gap per unit of max|dz| (2.1e-06 over about 5e-06) was about 0.4. This holds only if the gap in job 6 is the state offset, which this run tests; a plan effect that is not the state offset would show as a gap above 1e-9.

## Score of the pilot (read 11:30 UTC; `D3.015_M320_f/nh3150f_D3.0150_M320.{log,jsonl}`, run.log)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| calls | 1, then reason tol | 1, then tol | hit |
| \|F\| after call 1 | 1e-27 (5e-28 - 1e-26) | 5.13e-28 | in range, at the low edge |
| max\|dz\| of call 1 | 7e-13 (1e-13 - 1e-11) | 6.57e-13 | hit |
| dDelta of call 1 | 8e-20 in size (1e-21 - 1e-17) | +8.56e-21 | in range, 10x below the point |
| final Delta | 2.1386203576293861 | 2.1386203576293861 | hit |
| seconds per call | 1500 (1100 - 2200) | 1525 | hit |
| whole run | 1700 s (1300 - 2600) | 1539 s (11:04:30 - 11:30:10) | in range |
| peak memory | 2.3 GB (1.7 - 3.0) | 1.82 GB (1824849920 B) | in range, below the point |
| converged by tol | yes | yes, own plan 1827 = 1827 used | hit |

nh3150f state: `nh3150f_D3.0150_M320.npz`, the plan 1827 tilted steps (3218 in all). The rii half of this file is scored when that run ends.

## Score of the rii (read 14:52 UTC; `D3.015_M320_f/rii_block{,.log}`, rc 0, 11:30:10 to 14:50:00)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| layout steps | 3218 | 3218 | hit |
| chart check \|F\| on the layout | 1e-26 (1e-27 to 1e-24) | 5.135e-28 (control 4.258e-05, check and control rerun at 14:51: same values) | below the range, 2x under the low edge |
| pivots | 2.9e-05 .. 1e3 | 2.83e-05 .. 9.50e+02 (job 4 rerun: the same) | hit |
| factor seconds | 9600 s (7500 to 13000) | 11252 s | in range, 17% over the point |
| peak memory | 2.8 GB (2.3 to 3.6) | 2.59 GB (max resident set size 2594013184 B) | in range |
| steps | 3 (3 to 4) | 4 | in range, at the top |
| step 1 change in lam | -4.4e-05 or +4.4e-05 (1e-5 to 1e-4) | -4.438e-05 | hit, sign and size (sigma 8.2355 is 4.4389e-05 above lam) |
| seconds per step | 170 s (110 to 260) | 216, 180, 143, 144 s (mean 171) | hit |
| whole run | 10300 s (8000 to 14000), about 11:33 to 14:25 | 11990 s, ended 14:50:00 | in range, 16% over |
| lam | 8.2354556114722 | 8.2354556114722078074 | hit |
| lam minus F585's lam (8.235455611472207770; job 4 rerun 8.2354556114722077698) | 1e-12 in size (1e-14 to 1e-9, 80%) | +3.756e-17 (relative 4.6e-18) | miss, below the range by 400x |
| gamma minus F585's gamma (0.121426190265293096) | 1e-13 in size, same relative as lam | -5.5e-19 (relative 4.6e-18, the same relative as lam) | below the point, relative equality holds |
| last \|dlam\| / lam | 1e-17 (1e-21 to 1e-15) | 5.7e-20 | in range |
| residual max\|M(lam)x\|/max\|x\| | 1e-23 (1e-26 to 1e-19) | 5.05e-27 | below the range, 2x |

What the miss says: the forecast took lam to carry the fresh plan's offset of F585's state (7e-13 in max|dz|) times a gain of 0.4
(job 6's). The reading moved by 3.8e-17 instead, a gain of about 5e-5: at a state converged on its own plan, lam does not see the
plan to 17 digits, at this D. The two readings at D 3.015 (inherited 2366-step plan, fresh 3218-step plan, each converged on its own)
agree to 4.6e-18 relative. This does not separate the two causes of job 6's 2.4e-7 relative gap at D 3.011 (state |F| of 1.4e-9 on
its inherited layout, or the plan): there the plan change alone left |F| at 6.4e-7, against 2.1e-16 here, 3e9 times more (t5, 14:54
UTC). Factor and whole run ran 17 and 16% over the point: 3.50 s per plan step here against 2.63 s for the job 4 rerun (6217 s over 2366
steps), with lane A's 10-thread pilot and nullvec runs beside it.
