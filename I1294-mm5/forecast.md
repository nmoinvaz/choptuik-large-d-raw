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
