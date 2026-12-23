# Forecasts (written before each run; scored below)

## Step 1: refine (23:17 UTC 23 Dec)
Command: `certify_M.py refine 5 --p=<raw I1272 zero, 59 digits> --iters=2 --tag=s2` (H step, then full step), then
`--p=<p_out> --iters=2 --tag=s2b`.
- Time: one iteration = one M = 5 point run. Forecast 12 min each (the box run is 33 min; a point run is the centre
  trajectory and the 6 columns, no second order), so 25 min for the first command, 25 min for the second. Machine is
  loaded (load 10 on 8 cores), nice 19: allow x1.5.
- Result: the raw zero was solved in the rho = xi1 = 0.12 system, the certificate's is xi1 = 0.3 with another path leg.
  Same truncated system, so the zero is the same. Forecast: first command moves the zero by < 1e-12 in A (85%), the
  acceptance is < 1e-8 (95%). g(p^) max radius after the second command: < 1e-25 (60%).

## Covering ray --c1, M = 5, h 1e-12 (written 23:33 UTC 23 Dec, before the run)
- Centre: s2 centre cut at 39 decimals (centre39.txt); the s2b refine must give the same cut (check).
- Time: 20-90 min one process (guess; the M = 3 ray runs were not timed in my notes). Result: ray.json written, rc 0 (75%).
- Risk: start data at r0 0.07 over h 1e-12 fails (20%); then try h 1e-13.

## FD points, M = 5 (written 23:52 UTC 23 Dec)
- 24 points at the fundamental zero's steps (1e-10, 1e-19, 1e-22), 3 at a time beside the ray: 2-3 min each unloaded, x1.5 under load, so 25-35 min wall (80%).
- combine's error estimate |D2(d) - D2(2d)|/3 below 1% of |D2| for every entry that matters (50%); otherwise rerun that K at a smaller step.
