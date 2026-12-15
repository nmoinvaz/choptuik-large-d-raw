# I1153-dh170/m55ebuild: hp release build of main 55e8acb2 into venv-m55e (low-memory recipe)

Machine dh170 (i7-7700, 4 cores / 8 threads, AVX2, 32 GB). Order: t5, m381 (hc 22:29 UTC 15 Dec), Nathan's rollout of main 55e8acb2 (multidouble 10.3.0, multishoot 10.1.1, multisolver 0.9.1, #1294; D's FFT form stays off, HP_FFT_DMAT unset).

- Worktree `~/Source/choptuik-m55e`, detached at 55e8acb2. Venv `~/Source/venv-m55e` (uv, Python 3.14.10), `uv pip install -r requirements.txt`, then `pip uninstall multidouble` (it was absent).
- Recipe: `CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 CARGO_BUILD_JOBS=4`, `nice -n 10 bash hp/build.sh` under `/usr/bin/time -v`, unit `m55ebuild`, script `build_m55e.sh` (in ~/Source/i1274-scratch).
- Start 22:30 UTC 15 Dec, end 23:42 UTC, wall 1:11:45 (71.75 min), exit 0, peak 8.03 GB (8,028,068 kB). Free memory before: 10.4 GB (26.4 GB available). The D 3.01 job (8 threads, 3 GB) and its venv ran beside it, untouched.
- Banner: `hpkernel avx2 multidouble avx2`; `hpkernel.__file__` in venv-m55e.
- hp/Cargo.lock: multidouble 10.3.0, multishoot 10.1.1, multisolver 0.9.1.
- Package commit (direct_url.json) 40c4a553280afedf3249f054368c90ba1490926a = hp/pyproject.toml's.
