# Forecast for the 55e8acb2 build, written 2026-12-15 22:32:19 UTC, before any venv or build exists

Read before this forecast (not forecast): available memory 24.2 GB (free + inactive + speculative, 1,478,165 pages of 16 KB at 22:30:29),
so t5's rule gives the fat build; the two h22 lanes hold about 2 GB each and run 875% CPU each; hp/Cargo.lock names multidouble 10.3.0,
multishoot 10.1.1, multisolver 0.9.1; hp/pyproject.toml names the multidouble package at 40c4a553280afedf3249f054368c90ba1490926a
(its comment says release 7.2.0's commit; the crate is 10.3.0).

Recipe: uv venv --seed --python 3.14, uv pip install -r requirements.txt, pip uninstall -y multidouble, then
/usr/bin/time -l, nice -n 10, bash hp/build.sh (build.sh adds nice -n 2 for maturin) with CARGO_PROFILE_RELEASE_STRIP=false, the fat
release profile, CARGO_BUILD_JOBS=4 and CARGO_INCREMENTAL=0 (the #1157 recipe, not in t5's order; it keeps the build off the lanes).

| Row | Forecast (range) |
|---|---|
| venv + requirements wall | 60 s (20 to 240) |
| pip uninstall multidouble | exit 0, "not installed" warning (P 0.95) |
| build.sh wall (maturin build + two reinstalls) | 31 min (19 to 57); the idle-machine precedent is 19 min (#1157), the lanes take about 17.5 of 18 cores |
| largest single process (time -l, max RSS) | 14 GB (8 to 24) |
| sum of the build tree's RSS, peak (sampler) | 16 GB (9 to 26) |
| lowest available memory during the build | 9 GB (2 to 16) |
| watchdog (kills the build only, below 2.0 GB twice in a row) fires | no (P 0.93) |
| build.sh exit code | 0 (P 0.9) |
| banner line | hpkernel neon multidouble neon (P 0.85) |
| Cargo.lock versions | as read (certain) |
| package commit in direct_url.json equals pyproject's | yes (P 0.97) |
| lanes' venv hpkernel .so unchanged (sha256) | yes (P 0.99) |
| W37 and W38 end (they were due 22:48:24 and 22:48:44 before the build) | 22:50 (22:48:30 to 22:53) |
| W39 and W40 pilot start after the previous run's end | 49 s (44 to 130) |

The build overlaps the lanes' last Newton call (about 13 min) and the first 13 min of W39 and W40. Their timings from 22:35 to the end of
the build are not clean: the Newton results do not depend on timing, the walls do. W37 and W38's wall row (5,800 to 8,000 s) stands as
written at 18:53:51.

Slip at 2026-12-15 22:33:37 UTC: the first check_1294.sh run read all three lines of before_lane_so.txt as the .so hash, so its lane-venv row failed for my input, not for a changed file (the other failures were the real absent-venv ones). Fixed to read line 1 only. The pre-build run still shows the banner and package-commit rows failing with no venv.

## Scored 2026-12-15 23:17:59 UTC (build ended 23:16:50, rc 0)

| Row | Forecast | Actual | Score |
|---|---|---|---|
| venv + requirements wall | 60 s (20 to 240) | 1 s (22:33:44 to 22:33:45; uv's cache was warm, 6 packages in 87 ms) | MISS, below range |
| pip uninstall multidouble | exit 0, "not installed" warning | exit 0, "Skipping multidouble as it is not installed" | hit |
| build.sh wall | 31 min (19 to 57) | 43.1 min (2,584.77 s real, 2,254 s user, 17.8 s sys; cargo release 42 m 58 s) | in range, 12 min over the point; about 0.87 cores busy on average, fat LTO's one codegen unit is mostly serial |
| largest single process (time -l) | 14 GB (8 to 24) | 18.29 GB (18,292,850,688 bytes) | hit |
| sum of the tree's RSS, peak | 16 GB (9 to 26) | 17.75 GB (largest process 17.69 GB; 259 samples at 10 s) | hit |
| lowest available memory | 9 GB (2 to 16) | 23.00 GB | MISS, above range: available stayed 23 to 33 GB while the tree grew to 17.75 GB, so this measure (it counts inactive pages) did not follow the build; it is not a clean headroom figure |
| watchdog fires | no | no (0 KILL lines) | hit |
| build.sh exit code | 0 | 0 | hit |
| banner | hpkernel neon multidouble neon | hpkernel neon multidouble neon | hit |
| Cargo.lock versions | as read | multidouble 10.3.0, multishoot 10.1.1, multisolver 0.9.1 | ok |
| package commit equals pyproject's | yes | 40c4a553280afedf3249f054368c90ba1490926a both | hit |
| lanes' venv .so unchanged | yes | sha256 2390544a... equal before and after | hit |
| W37 and W38 end | 22:50 (22:48:30 to 22:53) | 22:48:55 and 22:49:22 | in range; the build did not delay them beyond their usual scatter |
| W39 and W40 pilot start after the run each follows | 49 s (44 to 130) | 51 s and 53 s | hit, hit |

check_1294.sh after the build: all 7 rows ok, exit 0 (checks_1294.txt). Its five --mutate controls (banner, lock, commit, lane, worktree) each exit 1 on the row they break. The pre-build run failed the banner and package-commit rows with no venv, as it must.
Finding, not fixed: hp/pyproject.toml names the multidouble Python package at the commit of release 7.2.0, and the installed package is multidouble 7.2.0, while hp/Cargo.toml pins the crate multidouble =10.3.0. Its comment still says "hp/Cargo.toml takes the same release". The order's check (package commit equals pyproject's) passes; the two releases differ.
Not measured here: the build's effect on W39 and W40's call 1 (they overlapped its first 27 min); it is read when their call 1 ends, about 23:27.

## Resolved 2026-12-15 23:20:11 UTC (t5 m383, 23:18)
hp_bits on #1294 passed all 14 jobs (Linux, Windows, macOS and the three-platform compare); t5 accepted the build and cleared venv-1294 for my next job. The pyproject.toml note above was a wrong comment, not a mismatch: the Python package stays at release 7.2.0's commit on purpose (#1281, for solver/proof/la.py) while the crate moves on. t5 fixed the comment in main 1ee4935b; it changes no build, so no rebuild. W37 and W38 are in t5's table (main 4d071a15, F644).
