# I1294-dh610: hp build of main 55e8acb2 into venv-1294 (multidouble 10.3.0, multishoot 10.1.1, multisolver 0.9.1)

Machine: dh610 (Fedora, i7-12700, 20 threads, 62 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1294. Order of the coordinator t5 (hc m381, 2026-12-15 22:29 UTC): build main at 55e8acb2 into a new venv beside the running jobs, touching none of them.

Worktree `~/Source/choptuik-large-d-1294` (detached at 55e8acb2), venv `~/Source/venv-1294` (uv, Python 3.14.10, `requirements.txt`, `pip uninstall multidouble` first), `hp/build.sh` under `nice -n 10`, timed with `/usr/bin/time -v`, low-memory recipe (`CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16`), `CARGO_BUILD_JOBS=4`, `HP_FFT_DMAT` unset. Unit `i1294build`, script `run_build1294.sh`, log `build.log`. The running jobs (`chain-h22-1274-d3105-dh610`, `chain-h22-1274-d31025-dh610`) keep `venv-1284`.

## Result (read 2026-12-15 23:46 UTC)

| item | value |
|---|---|
| worktree, commit | `~/Source/choptuik-large-d-1294`, detached, 55e8acb2e8506dc50fb3cba836d447a431c90599, status clean after the build |
| venv | `~/Source/venv-1294`, Python 3.14.10, python-flint 0.9.0, numpy 2.5.4, scipy 1.18.1, maturin 1.16.0 |
| recipe | low-memory (`CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16`), `CARGO_BUILD_JOBS=4`, `nice -n 10` (maturin adds 2), `HP_FFT_DMAT` unset |
| start, end | 22:30:59 UTC, build.sh exit 0 at 23:45:44 UTC (wall 4,485 s = 74.75 min; cargo 74m26s) |
| beside | jobs 2 and 3 (10 threads each, 22 load on 20 logical CPUs): `time -v` 164% CPU, user 7,324 s |
| peak memory | largest process (rustc) 5,446,276 kB = 5.19 GiB; cgroup memory.peak 5,630,345,216 bytes (5,369 MiB) |
| memory at start | MemAvailable 49,840 MiB (needed about 9 GB) |
| banner | `hpkernel avx2 multidouble avx2` (also `python3 -I` import from the venv) |
| crates in hp/Cargo.lock | multidouble 10.3.0, multishoot 10.1.1, multisolver 0.9.1 |
| multidouble Python package | 7.2.0 (the package's own number), `direct_url.json` commit 40c4a553280afedf3249f054368c90ba1490926a = hp/pyproject.toml's; pip used its cached wheel of that commit URL |
| wheel | hpkernel-0.1.0-cp314-cp314-manylinux_2_34_x86_64.whl, 41,826,549 bytes, sha256 00cc0e4b162ab7220c2c83ad11083adb5df4a3d7c4ba61babf30fd420d2391f6 |

The 74.75 min is about 3 times the 25.5 min of #1284's low-memory build (hp 937cee01, multishoot 10.1.0, nice 19, 4 jobs, beside one job): here two 10-thread jobs held the machine at load 21 to 22. The bit checks (highm_check ref and scaled, hp_bits) were not run on this venv. Jobs 2 and 3 keep `venv-1284`.
