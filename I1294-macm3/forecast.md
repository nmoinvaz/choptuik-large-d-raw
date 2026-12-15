# forecast, written 2026-12-15 22:32 UTC before the build starts

From the build of main cb6c9ab96 on this machine (2026-12-08: multidouble 6.9.0, 468 s real, 1273 s user, largest process
8.29 GB, banner "hpkernel neon multidouble neon"). Main now holds multidouble 10.3.0 (much more code), and the factor job
takes about 6 of the 8 cores while the build runs.

| quantity | forecast |
|---|---|
| venv + requirements.txt + uninstall | 3 min (1-8) |
| hp/build.sh wall | 13 min (8-30) |
| largest process (time -l maximum resident set size) | 9.5 GB (7.5-14) |
| tree RSS peak (sampler) | 9.5 GB (7.5-14) |
| exit code | 0 |
| banner | hpkernel neon multidouble neon |
| multidouble package commit equals pyproject.toml's | yes (40c4a553280afedf3249f054368c90ba1490926a) |
| Cargo.lock | multidouble 10.3.0, multishoot 10.1.1, multisolver 0.9.1 |
| the factor job | still alive after the build, rss under 3.6 GB |

Not explained: whether the peak grows with multidouble's code or stays near the 2026-12-08 value.

## scored 2026-12-15 22:59 UTC (numbers from build.log, build_rss.log and build_load.log)

| quantity | forecast | actual | result |
|---|---|---|---|
| venv + requirements.txt + uninstall | 3 min (1-8) | 29 s | below the range (pip's packages were cached) |
| hp/build.sh wall | 13 min (8-30) | 1517 s = 25.3 min (time -l real 1517.01 s, user 3212.03 s) | inside the range, 1.9x the point forecast |
| largest process (time -l) | 9.5 GB (7.5-14) | 9.09 GB | hit |
| tree RSS peak (sampler, every 15 s) | 9.5 GB (7.5-14) | 8.83 GB at 22:54:54 | hit; a 15 s sampler can miss a spike, the time -l figure is the maximum |
| exit code | 0 | 0 | hit |
| banner | hpkernel neon multidouble neon | hpkernel neon multidouble neon | hit |
| package commit equals pyproject.toml's | yes | yes (direct_url.json and hp/pyproject.toml both 40c4a553280afedf3249f054368c90ba1490926a) | hit |
| Cargo.lock | 10.3.0, 10.1.1, 0.9.1 | 10.3.0,10.1.1,0.9.1 (multidouble, multishoot, multisolver) | hit |
| the factor job alive after the build, rss under 3.6 GB | yes | alive, rss max 2.64 GiB during the build | hit |

Against 2026-12-08 (multidouble 6.9.0): real 468 s, user 1273 s, largest process 8.29 GB; now real 1517.01 s, user 3212.03 s,
largest process 9.09 GB. The user time is 2.5x and the peak 9.7% higher, so the peak grows a little with
multidouble's code; the wall is 3.2x, which includes the factor job's 6 threads on the same 8 cores.

CPU and memory during the build: highest 1-min load average 32.36; the factor job's CPU mean 522%, min 307%; lowest
free + inactive + speculative memory 10.2 GB.
