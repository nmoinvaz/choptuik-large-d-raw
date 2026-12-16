# I1295-mac: profiles of hp's f64 Jacobian on tilted states (macOS sample), the measurements behind PR #1295

Machine: MacBook Air, Apple M5, 10 cores, 32 GB, macOS 27; the coordinator's interactive machine, loaded by other jobs.
Pull request: https://github.com/nmoinvaz/choptuik-large-d/pull/1295 (the tilted Taylor step one lane vector at a time).

Both files are `/usr/bin/sample PID` of a running `hp/fft_dmat_check.py` (kernel and runs in `I1294-mac/fft/`), taken
during one `newton_mixed` call each, at 1 ms intervals:

| file | run | call sampled | taken (UTC) | samples per thread |
|---|---|---|---|---|
| profile/sample_jacobian_M192_dense.txt | `I1294-mac/fft/speed_m192.log`, small_D3.0140_M192, tilted, 4 threads | pair 2's dense call | 2026-12-15 23:57:59 | 8,994 |
| profile/sample_jacobian_M320_fft.txt | `I1294-mac/fft/rate_m320.log`, W31 (D 3.0099375), tilted, 8 threads | the FFT form's call | 2026-12-15 23:58:46 | 4,750 |

Each is a window of seconds in a Jacobian of thousands of seconds, so its shares are those of the segment the threads
were in. The M 320 window holds only the tilted step's functions (`taylor_coeffs_tilted` and the field-wide sums it
calls, no `taylor_coeffs_cols`): it caught the tilted valley segment, which holds 2,431 of the plan's 5,691 steps on the
walk states, not the whole Jacobian.

## kernel_ab: old, mid and main kernels on this Mac (2026-12-16)

Local timings of hp's kernels, to find where the walk's slowdown on main's kernel lies (mm5: +4.8% for one 6-thread
process, +21% per Newton call with two 10-thread lanes side by side). The Mac (M5 MacBook Air, 10 cores, fanless), nice 10.

`run6.sh` (`run6.log`, `tilt_out/`): one tilted Newton step (`i1295/bench_step.py step`, worktree d1d5147d9) on the walk
state W37 (D 3.00975, M 320, stored plan, outward layout as the walk solves it, sha256 9e7a70a5), 4 threads, every kernel
through `oldshim.py` (drops the tilt grid argument, which the oldest kernel lacks). Kernels: old = `venv-1239s` (built
2026-12-10, multidouble 7.3.0, multishoot 7.2.0, multisolver 0.6.0), mid = `bench-lowd/venv-base` (hp 9781a75f, multidouble
9.0.0), main = `venv-fft` (multidouble 10.2.0, multishoot 10.1.1, HP_FFT_DMAT unset). Order old, mid, main, main, mid, old.

| order | kernel | call (s) | Jacobian (s) | user CPU (s) |
|---|---|---|---|---|
| 1 | old | 3,233.9 | 3,216.9 | 12,934.6 |
| 2 | mid | 3,347.9 | 3,330.7 | 13,395.8 |
| 3 | main | 3,342.6 | 3,324.6 | 13,372.4 |
| 4 | main | 3,361.3 | 3,342.7 | 13,451.5 |
| 5 | mid | 3,395.5 | 3,376.3 | 13,568.7 |
| 6 | old | 3,488.4 | 3,467.6 | 13,967.8 |

The times rise through the day whatever the kernel (the fanless Mac warming), so the pair means are the reading: old
3,361.2, mid 3,371.7, main 3,352.0 s, within 0.6%. Runs 5 and 6 overlapped a 1-thread diagnostic for about 7 and 11
minutes, and run 6 started at load 5.6 against about 4.6, so old's mean leans slow. No kernel difference above about 1% at
4 threads alone; the walk's slowdown needs its load to show. Bits (`bench_step.py compare`): mid and main give the same
step (4 runs), old's two runs the same step, old against mid differs in 29,441 entries (multidouble 9.0.0's divide).
`run5.log` is the first try on the valley match, which the old kernel refuses (its tilt runs outward only); stopped.
Earlier untilted runs: `run.sh`-`run3.sh` (step_timing_check at M 80 and M 256, under a load of 19 to 38 from other work)
and `run4.sh` (`m256/`, bench_step at M 256, highm15_D3.7000).
