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
