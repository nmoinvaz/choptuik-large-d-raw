# tangent_fd: the tangent start with dF/dD from the jet against central differences (M 320, D 3.0109375 to 3.011 and 3.010875)

Machine mm5 (macmini-m5-pro, 10 threads; D3.010875c2g runs on the other 8). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153 (order of t5, 19:55 UTC).
Code: main 449a59248 (tangent_start.py with --fd; worktree choptuik-1153m, venv-1274 kernel). Start: `../D3.0109375c/nh3109375cf_D3.010937_M320.npz`. Truth at 3.011: dh610's nh3110f (raw I1153-dh610/nh/D3.0110f/).
It repeats `../tangent/` (step 1, tag tan3109375, the jet's dF/dD) and forms the tangent with dF/dD by central differences at D0 +- 1e-7 on the same LU, prints the largest jet-minus-fd difference per block,
then measures both starts at both D, each with its copy and control. Exit 1 is expected (the check stays on the jet's tangent).
Reading (t5): an fd start at 3.011 within a tenth of the copy's centre-f0 error (0.86): the jet's dF/dD is wrong on the tilted chart. fd and jet agreeing to 1e-6 relative: dF/dD is right and the path's curvature is the cause.
Started 19:56 UTC. Forecast: `forecast_tangent_fd.md` (written before the run). Log: `run.log`.

Result (20:37:49 UTC): exit 1 (expected). The jet's and the fd tangent agree to 3.35e-6 of max|dz/dD| (1.377e5); the fd start equals the jet's start in max |F| (4.439e-2 at 3.011, 0.942 at 3.010875)
and in every error against the truth at 3.011 (centre f0 4.53, k/M <= 0.8 0.212, k/M > 0.8 0.303, Delta -1.26e-5). dF/dD is right; the first-order start fails by the path's curvature. Scores in `forecast_tangent_fd.md`.
