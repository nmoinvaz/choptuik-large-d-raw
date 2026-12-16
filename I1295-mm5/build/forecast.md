# Forecast for the build of PR #1295 (d1d5147d94eaa3d955e4240745c1a21a1b8e5b49) into venv-1295, written 2026-12-16 00:46:41 UTC, before the build starts

Basis: the build of main 55e8acb2 (I1294-mm5, 22:33:45 to 23:16:50): 43.1 min, largest process 18.29 GB, sampled tree peak 17.75 GB, machine available stayed 23 to 33 GB, venv step 1 s. Same recipe (fat when 18 GB or more is available, CARGO_PROFILE_RELEASE_STRIP=false, CARGO_BUILD_JOBS=4, CARGO_INCREMENTAL=0, nice 10 around build.sh). The PR changes hp, so the compile is not identical. It runs beside the walk pair W41/W42 (venv-1294), which start about 00:50 to 00:51; the build starts after their state 0 lines are read.
Available memory now: 29.9 GB (free + inactive + speculative). P (perflevel0 physical cpu) = 6.

| Row | Forecast |
|---|---|
| recipe | fat (P 0.97) |
| venv + requirements wall | 3 s (1 to 30) |
| pip uninstall multidouble | exit 0, "not installed" warning (P 0.95) |
| build start | 00:51 (00:50 to 00:56) |
| build.sh wall | 44 min (36 to 58) |
| largest single process (time -l) | 18.3 GB (15 to 23) |
| sampled tree RSS, peak | 18 GB (15 to 24) |
| lowest available memory | 18 GB (8 to 28) |
| watchdog fires (below 2 GB twice) | no (P 0.97) |
| build rc | 0 (P 0.9) |
| banner | hpkernel neon multidouble neon (P 0.85) |
| Cargo.lock | multidouble 10.3.0, multishoot 10.1.1, multisolver 0.9.1 (read: ok) |
| package commit equals pyproject's | yes, 40c4a553280afedf3249f054368c90ba1490926a (P 0.97) |
| venv-1294 and venv-1274 .so sha256 unchanged | yes (P 0.99) |
| new .so sha256 differs from venv-1294's | yes (P 0.9) |
| W41 and W42 call 1 duration, with the build running throughout | 2,340 s (2,280 to 2,450) against 2,271 to 2,283 s without a build and 2,326 s with 27 min of the m381 build |
| W41 and W42 call 2 duration, the build running for its first 5 to 10 min | 2,290 s (2,240 to 2,380) against 2,246 to 2,272 s without a build |

## Scored, 2026-12-16 01:47:52 UTC (build 00:51:25 to 01:47:19, rc 0)

| Row | Forecast | Actual | Score |
|---|---|---|---|
| recipe | fat | fat (31.1 GB available before) | hit |
| venv + requirements wall | 3 s (1 to 30) | 2 s (00:51:23 to 00:51:25) | hit |
| pip uninstall multidouble | exit 0, "not installed" warning | exit 0, "Skipping multidouble as it is not installed." | hit |
| build start | 00:51 (00:50 to 00:56) | 00:51:25 | hit |
| build.sh wall | 44 min (36 to 58) | 55.9 min (3,353.9 s real, 2,839 s user, 26.8 s sys; cargo release 55 m 48 s) | hit, at the top of the range, 12 min above the point; m381 took 43.1 min |
| largest single process (time -l) | 18.3 GB (15 to 23) | 18.43 GB (18,428,559,360 B) | hit |
| sampled tree RSS, peak | 18 GB (15 to 24) | 17.92 GB (334 samples at 10 s) | hit |
| lowest available memory | 18 GB (8 to 28) | 22.86 GB | hit |
| watchdog fires | no | no (no kill line) | hit |
| build rc | 0 | 0 | hit |
| banner | hpkernel neon multidouble neon | the same | hit |
| Cargo.lock | multidouble 10.3.0, multishoot 10.1.1, multisolver 0.9.1 | ok (check_1295.sh) | hit |
| package commit | 40c4a553280afedf3249f054368c90ba1490926a | the same | hit |
| venv-1294 and venv-1274 .so unchanged | yes | yes (ef0caf8d..., 2390544a...) | hit |
| new .so differs from venv-1294's | yes | d2cc37df75eb43ecdd5827c785b600bf003b11335230b25a321eeb7bf6319016 against ef0caf8d... | hit |
| W41 and W42 call 1 duration | 2,340 s (2,280 to 2,450) | 2,770 s and 2,748 s | MISS, 320 and 298 s above the range (scored 01:36 in I1153-mm5/frontier/h22/forecast.md) |
| W41 and W42 call 2 duration, build over the first 5 to 10 min | 2,290 s (2,240 to 2,380) | open; the build ended 11.5 min into call 2, and the forecast of 01:36 (2,450 s) replaces this row | open |

check_1295.sh: 8 rows ok (checks_1295.txt); its 5 --mutate controls (lock, commit, banner, lane, worktree) each exit 1. The build used the pip cache for the multidouble 7.2.0 wheel ("Using cached multidouble-7.2.0"), the same commit as pyproject's; PIP_NO_CACHE_DIR applied to the uninstall only, as in the m381 build.
The build ran 12 min longer than the m381 build for the same recipe, with the pair's call 1 and 11 min of call 2 beside it (m381: the pair's call 1 for 27 min). The compile is not identical (the PR changes hp), and the machine was busier, so the cause of the 30% is not separated.
