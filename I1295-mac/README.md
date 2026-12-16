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
