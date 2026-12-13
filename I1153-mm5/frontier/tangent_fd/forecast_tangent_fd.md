# Forecast tangent_fd, written 19:56 UTC before the run starts

Basis: `../tangent/forecast_tangent.md` (step 1, 19:11:45): state |F| 1.27e-28, copies 3.957e-2 (3.011) and 3.919e-2 (3.010875), jet tangent |F| 4.439e-2 and 0.942, controls 0.948 and 7.97e-2,
max|dz/dD| 1.377e5, dDelta/dD +15.263, 37 min at 10 threads. The Newton step is the true one (g run: GMRES correction 2.5e-11), so J^-1 is cleared and dF/dD is the open input.
My reading: at h 6.25e-5 the tangent start is a displacement of 8.6, as large as the Newton steps that fail by nonlinearity (2 to 9); the tangent's 50% miss may be that, with dF/dD right.
The path's scale length from the 3.011 error is about h. So I expect the fd tangent to equal the jet's, and the fd start to fail like the jet's.
Truncation of the central difference: h^2/6 F''' / F' with the path's scale 6e-5 gives about 5e-7 relative in dF/dD; the solve amplifies the weak direction (sigma 7e-7), so the tangents differ by 1e-6 to 1e-4 of max|dz/dD| if both are right.

| Quantity | Mine (range) | t5 |
|---|---|---|
| state check, copies | the same as step 1 (1.27e-28; 3.957e-2, 3.919e-2), P 0.95 | |
| the jet's tangent \|F\| at 3.011 and 3.010875 | the same as step 1 (4.44e-2, 0.942) to 3 digits, P 0.9 | |
| max\|jet - fd\| / max\|dz/dD\| | 1e-5 (1e-9 to 1) | |
| P(that is > 1%) | 0.25 | 0.5 |
| P(that is < 1e-6) | 0.2 | |
| the block with the largest difference | nodes 45%, centre_f0 20%, end 15%, centre_f1 10%, Delta 10% | |
| fd tangent's dDelta/dD | +15.26 (within 1e-3 relative of the jet's, P 0.75) | |
| fd start at 3.011: \|F\| / jet start's | 1.0 (0.01 to 3) | |
| fd start at 3.011: centre f0 error | 4.5 (0.3 to 9; jet's 4.53) | |
| P(fd start's centre f0 error <= 0.86, a tenth of the copy's) | 0.15 | |
| P(fd start passes the 0.1 bar at 3.011) | 0.1 | |
| fd start's Delta minus Delta0 at 3.010875 | +1.4e-5 (-1e-4 to +1e-4) | |
| exit code | 1, P 0.95 | 1 |
| time | 41 min (36 to 55); the fd costs two chart builds and two residuals, and four more starts | |
| peak memory | 2.2 GB RSS (2 to 4) | |

## Scored (ended 20:37:49 UTC, exit 1, 2503 s, 10 threads; `run.log` and the four `_tan.json`, read by me at 20:38; scored 20:38 UTC)

The difference line (h 1e-7, 39 s): max|jet - fd| centre_f0 4.613e-01, centre_f1 6.799e-10, nodes 1.230e-04, end 5.410e-06, Delta 1.779e-08; 3.35e-06 of max|dz/dD| (1.377e+05 in both).
dDelta/dD: jet 15.2633164427, fd 15.2633164249 (1.2e-9 relative).

| D 3.011 (planted, truth nh3110f) | jet's start | fd start | copy | control |
|---|---|---|---|---|
| max \|F\| | 4.439e-02 | 4.439e-02 | 3.957e-02 | 9.483e-01 |
| centre f0 error | 4.53 | 4.53 | 8.60 | 17.2 |
| k/M <= 0.8 | 2.12e-01 | 2.12e-01 | 3.56e-01 | 7.10e-01 |
| k/M > 0.8 | 3.03e-01 | 3.03e-01 | 3.15e-02 | 3.35e-01 |
| Delta error | -1.26e-05 | -1.26e-05 | -9.67e-04 | -1.92e-03 |

| D 3.010875 (real) | jet's start | fd start | copy | control |
|---|---|---|---|---|
| max \|F\| | 9.421e-01 | 9.421e-01 | 3.919e-02 | 7.970e-02 |
| Delta minus Delta0 | +1.434e-05 | +1.434e-05 | | |

The two starts' Delta differ by 1.1e-12 at 3.011 (2.0802879772823921 jet, 2.0802879772812806 fd) and 1.2e-12 at 3.010875. Verdict by t5's rule: the fd start is not within a tenth of the copy's centre-f0 error (it is 0.53 of it),
and the two tangents agree to 3.4e-6 of max|dz/dD|: dF/dD of the jet is right on this chart, and the failure of the first-order start is the path's curvature.
The check on the jet's tangent (exit 1) is the same as step 1's.

| quantity | forecast | actual | score |
|---|---|---|---|
| state check, copies | the same as step 1, P 0.95 | 1.272e-28, 2366; 3.957e-2, 3.919e-2 | hit |
| jet's tangent \|F\| at both D | 4.44e-2, 0.942 to 3 digits, P 0.9 | 4.439e-2, 9.421e-1 | hit |
| max\|jet - fd\| / max\|dz/dD\| | 1e-5 (1e-9 to 1) | 3.35e-6 | hit |
| P(> 1%) | mine 0.25, t5 0.5 | no | mine right |
| P(< 1e-6) | 0.2 | no (3.35e-6) | miss |
| block with the largest difference | nodes 45%, centre_f0 20% | centre_f0 (4.6e-1 absolute; nodes 1.2e-4) | miss on my first pick |
| fd dDelta/dD within 1e-3 of the jet's | P 0.75 | 1.2e-9 | hit |
| fd start \|F\| / jet start's | 1.0 (0.01 to 3) | 1.000 at both D | hit |
| fd start's centre f0 error | 4.5 (0.3 to 9) | 4.53 | hit |
| P(<= 0.86) | 0.15 | no | |
| P(fd start passes the bar at 3.011) | 0.1 | no | |
| fd start's Delta minus Delta0 at 3.010875 | +1.4e-5 | +1.434e-5 | hit |
| exit code | 1, P 0.95 | 1 | hit |
| time | 41 min (36 to 55) | 41.7 min | hit |
| peak memory | 2.2 GB RSS (2 to 4) | 2.22 GB RSS (footprint 1.61 GB) | hit |
