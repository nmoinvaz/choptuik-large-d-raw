# I1294-macm3: build of main 55e8acb2 into a new venv, hp low-memory recipe, on macm3 (#1294)

Machine: macm3 (MacBook Air M3, 4P+4E cores, 24 GB, macOS 26.3.1), terminal t42.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1294
Order: t5's hc of 2026-12-15 22:29 UTC (Nathan's rollout). Main at 55e8acb2 holds multidouble 10.3.0, multishoot 10.1.1 and
multisolver 0.9.1 and D's FFT form (off unless HP_FFT_DMAT=1; left unset).

Setup (2026-12-15 22:32 UTC)
- Worktree: ~/Source/choptuik-1294, detached at 55e8acb2 (new, read by no running job).
- Venv: ~/Source/venv-1294, Python 3.14 (uv is not installed on this machine, so `python3.14 -m venv`, as for the earlier
  venvs here; installing uv would change the package manager, so I did not).
- Recipe: low-memory (CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16), because free memory was
  11.1 GB (free + inactive + speculative, vm_stat) against the 18 GB the fat build needs. CARGO_PROFILE_RELEASE_STRIP=false
  is for macOS 27 only; this is 26.3.1, so it is not set.
- Running job, untouched: the D 3.01075 rii factor (pid 45280, rss 2.64 GiB, 6 threads at nice 10), in
  I1274-macm3/d3107500_m320_h22/. The build shares its cores at nice 10 (build.sh adds 2), so the factor's time
  carries the overlap.
- Script: build_1294.sh (venv, requirements.txt, pip uninstall multidouble, hp/build.sh under caffeinate -is, nice 10 and
  /usr/bin/time -l; tree RSS and load sampled every 15 s into build_rss.log).

Result (from build.log; scored in forecast.md)
- Worktree ~/Source/choptuik-1294 at 55e8acb2e8506dc50fb3cba836d447a431c90599; venv ~/Source/venv-1294 (Python 3.14.3).
- venv, requirements.txt and the multidouble uninstall: 22:32:29 to 22:32:58 UTC (29 s).
- hp/build.sh: 22:32:58 to 22:58:15 UTC, exit 0, 25.3 min (time -l real 1517.01 s, user 3212.03 s).
- Peak memory: largest process 9.09 GB (time -l); tree RSS 8.83 GB in the 15 s sampler.
- Banner: hpkernel neon multidouble neon.
- hp/Cargo.lock: multidouble 10.3.0, multishoot 10.1.1, multisolver 0.9.1.
- The multidouble Python package (its dist-info says 7.2.0, a number that does not change between commits) was installed
  from commit 40c4a553280afedf3249f054368c90ba1490926a in direct_url.json, equal to hp/pyproject.toml's.
- HP_FFT_DMAT is not set in the environment.
- The D 3.01075 factor job ran throughout: its CPU averaged 522% (lowest 307%) against about 590% before, so its factor
  time carries the overlap.
