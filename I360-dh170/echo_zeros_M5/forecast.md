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

## Scoring: ref1/ref2, covering ray (01:25 UTC 24 Dec)
- refine: 8 min per iteration measured against 12 x 1.5 forecast (better); move 3.2e-46 (forecast < 1e-12: met); g(p^) radius not yet read (Krawczyk log).
- covering ray: 111 min (forecast 20-90: MISSED, load 11 and 8 cores); rc 0, X radius grows 1e-12 -> 9.7e-6 at |u| 23.46.
- FD points: about 590 s each at load 11 (forecast 2-3 min x1.5: MISSED by about 2.5x).

## Covering rows, M = 5, default disc table, 366 discs (written 01:26 UTC 24 Dec)
- Pilot row 17 (|u| 23.46, 10 discs, r 6, n 50, widest X 9.7e-6) first, one process: 10 discs in 20-60 min; all certify (60%). Its first disc time sets the per-disc cost.

## Covering at h 1e-12 FAILS at the inner rows (01:35 UTC 24 Dec)
- Row 17 disc 0 (X radius 9.8e-6): Lam 3.7e37. Row 16 disc 0 (X radius 5.4e-7): Lam 2.15. The ray amplifies the box by about 3e6 from |u| 405 to 23.5. probe is no guide: its double-precision y0 gives a plateau Lam 1e28 at the ray point for any radius 1e-9..1e-14, and every (r, n) tried (4..6, 50..70).
- Next: ray --c1 at h 1e-16 (X radius at row 17 about 1e-9, at row 16 about 5e-10), 100-130 min at the present load (80%). Rows 16 and 17 then pass at disc 0 (65%).
- The h 1e-12 ray (cov/s2_h12) is kept; the rows of rows 0-15 at that width are not run.

## FD combine, chart, box pilot grid (written 01:49 UTC 24 Dec)
- FD combine: relative error estimates 2e-9 to 2e-8 on every large entry (met "below 1%"); chart needs --mp=1 (float64 solve cond 1e9 refused); widths needs --mp=1 (cond D1 1.2e19, fundamental 3.5e15).
- Structure (second-order part only): inner rows need w3 < 1e-21, w5 < 1e-23 at least; P_A = 3.8e29 w3^2 / h, so a smaller h needs a smaller w. Largest box with max P <= 0.12: h 1e-12, w (1e-23, 1e-24).
- Real-leg amplification is not in P. The M = 3 excited zeros' Y Dgt radius is about 5e16 h (second, Z1). Assumed M = 5 constant c = 5e16 x (1 to 1e4), so radius(h) = c h linear in h.
- Pilot grid, three full box runs in parallel (h; w3, w5): (1e-16; 1e-24, 1e-25), (1e-18; 1e-26, 1e-27), (1e-20; 1e-28, 1e-29). P max 3e-2, 3e-5, 3e-7.
- Time per run: 1.5-4 h at load 11 (the fundamental zero's run took 33 min on the Mac). Result: radius of Y Dgt <= 0.5 at h 1e-20 (65%), at 1e-18 (35%), at 1e-16 (10%). The covering's h (1e-16) bounds the box's h from above: X_c must lie in X_b.
