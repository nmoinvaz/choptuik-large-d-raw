# hpbuild1284: build of hp at main 937cee01c (PR #1284, multishoot 10.1.0) on dh610

Machine dh610 (i7-12700, 20 threads, 62 GB, Fedora). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153 (t5's order of 14 Dec 2026,
beside stage 2 of h22). Worktree ~/Source/choptuik-large-d-1284 (detached at 937cee01c), venv ~/Source/venv-1284 (the pins of venv-1153:
numpy 2.5.4, scipy 1.18.1, python-flint 0.9.0, mpmath 1.3.0, sympy 1.14.0, maturin 1.16.0), unit i1284build, `run_build1284.sh`.
Recipe: `nice -n 19`, CARGO_BUILD_JOBS=4, CARGO_PROFILE_RELEASE_LTO=false, CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16, `hp/build.sh`.
`build.log` holds the build's output and its wall time, the largest process's RSS (`/usr/bin/time -v`) and the cgroup's memory peak.

Forecast (a guess, written 11:59 UTC 14 Dec before the result; dh170 took 15 min and 8.1 GB cgroup peak with this recipe at multishoot 5.3.2, an idle M5 Mac 19 min): 25 to 40 min wall at nice 19 with 4 jobs beside a 10-thread job, peak below 10 GB.

## Result (12:24 UTC 14 Dec 2026)

Forecast (guess, 11:59): 25-40 min, peak below 10 GB. Read: within it, at its low end, and well below the peak.

| quantity | value |
| --- | --- |
| started / ended | 11:58:25 / 12:23:54 UTC |
| wall (build.sh, /usr/bin/time -v) | 1529 s (25:28.6); cargo's own "Finished release" line 24m 40s |
| largest process (Maximum resident set size) | 5566816 kB (5.31 GiB) |
| unit cgroup memory.peak (all processes, incl. page cache) | 5625098240 B (5364 MiB) |
| CPU use | 203% (nice 19, CARGO_BUILD_JOBS=4, beside stage 2's last call and stage 3's start) |
| worktree after the build | clean (git status empty), HEAD 937cee01c39fd900ce4bae727b626507658b9ca6 |
| wheel | hp/dist/hpkernel-0.1.0-cp314-cp314-manylinux_2_34_x86_64.whl, sha256 1804d24abac9daf596544c16d0ada298ecc75243f654bb3b2d4c1fd098a43b21 |
| import check | hpkernel 0.1.0 (avx2), multidouble 7.2.0 (avx2) |
| multishoot | v10.1.0 (cargo fetched it) |

Venv: ~/Source/venv-1284. Worktree: ~/Source/choptuik-large-d-1284. No running unit, chain or venv was stopped, restarted or re-pointed. The multidouble uninstall that t5 allowed was not needed. The bit-identity checks (highm_check.py ref and scaled) were not run here: t5's order was the build only.
