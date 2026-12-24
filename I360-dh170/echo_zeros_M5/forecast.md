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

## Covering at h = 1e-16 (written 02:58 UTC 24 Dec)
- Ray h 1e-16 finished 02:49, 77 min (forecast 100-130 min: MET faster), state radius 1.05e-9 at |u| 23.46 (forecast about 1e-9: met). The h 1e-12 ray was 111 min.
- Row 17 disc 0 at r 6: Lam 3.0e24 (forecast "passes 65%": MISSED). Scratch test on the ray's saved state (disc0.py): Lam 3.0e24 (r 6), 37 (r 4), 0.526 (r 3), 0.171 (r 2); the box's 1e-9 radius changes Lam by 0.2% at r 3 and 0 at r 2. The cause is the disc radius (singularity nearer than at the fundamental zero), not the box. So the default design's r table (6 at |u| < 32) must go to 2-3, as at the M = 3 excited zeros (0:2:50).
- A new r table changes the design's rows, so ray.json must be redone for it (77 min or more, more rows). Plan: scan r by row on the default ray (scan_r.py, scanA), choose the table with a factor 1.5 margin, rerun the ray, then rows.
- Forecast for the scan, rows 17-14: 15 s per disc-try; 40 discs, 10 min. Expect inner rows r 2-3 (|u| below 32), r 4-6 at |u| 32-50.

## Disc table and new ray (written 03:26 UTC 24 Dec)
- Disc 0 of each row on the h 1e-16 ray (scan_first.py, logs/scanF.log): largest tried r passing, Lam: |u| 23.46 r 3 (0.526; r 2 0.171), 30.12 r 6 (0.39), 39.18 r 10 (0.416), 53.88 r 16 (0.391), 71.64 r 24 (0.536), >= 89 r 24 (<= 0.36). The default table (6 below 32) fails only at the innermost row.
- Table chosen: the M = 3 excited zeros' (115:24:70,65:12:60,45:8:50,36:6:50,27:4:50,0:2:50): 476 discs at M = 5, at least 1.5x under each measured limit. Risk: the far end of each arc (arg -3 pi/4) is not scanned; a failing row means a new table and a new ray (77+ min).
- New ray (unit covray16b, cov/s3): forecast 85 min (more rows), done about 04:55 UTC; state radius at the last row about 1e-9 again.
- Rows then: 476 discs; each row's Lohner stepping dominates. Forecast 14 h of process time at this load (M = 3 second zero: 4.7 h for 476 discs on a Mac), so about 4-5 h on 3-4 processes.

## Box pilots scored so far (written 06:12 UTC 24 Dec)
- Ray leg (2336 steps, 3.0 h at load 11): state radius ratio to h 0.227 (forecast: linear in h, met). Arc leg (999 steps, 1.3 h): ratio 8.5e3. V0 radius (the derivative columns' width, equal in all three runs): 1e-15 at the start, 2.4e-9 after the ray, 8.9e-3 after the arc; it does not depend on h.
- Real leg: at t 0.1355 (h 1e-16 run) V0 radius 0.139, V(X) radius 0.96 (W 1.9e12 x h). Forecast "radius of Y Dgt <= 0.5 at h 1e-16: 10%": it fails; stopped 06:12 UTC (log logs/box_1e-16_stopped.log). h 1e-18 and 1e-20 continue; the amplification of V0 may fail every h.

## Correction and resume of the h = 1e-16 box (06:20 UTC 24 Dec)
- Krawczyk at h 1e-20 and 1e-18: K(X) in int X, six relative margins +1.000 (logs/krawczyk_*.log); largest |K_i|/w_i contribution 7e-5. The intermediate V(X) radius of 0.96 at real t 0.14 that I used to stop the h 1e-16 run is not the test (V(X) of the finished h 1e-18 box is 1.1e7 and it passes). The stop was my error, not the stop rule.
- The covering is at h 1e-16 and X_c must lie in X_b, so the h 1e-16 box is the one needed. Resume from the checkpoint (steps/box_1e-16.cmd). Forecast: about 10 min for the real leg after reading the checkpoint; Krawczyk margins >= +0.2 with 60% (the 1e-18 margins are +1.000, the second-order terms scale as h^2/w).

## Scored 06:30 UTC 24 Dec
- Box forecast: Y Dgt radius <= 0.5 at h 1e-20 (65%), 1e-18 (35%), 1e-16 (10%). Result: all three pass, margins +1.000 (1e-20, 1e-18) and +0.969..+0.991 (1e-16, w 1e-24/1e-25). Forecast too pessimistic. The box needed 2336+999+117 steps; ray leg 3.0 h, arc 1.3 h, real 8 min at load 11. Resume from the checkpoint took 12 min.
- Next: controls, d2check (+mutation), hier at h 1e-16 (unit chk16); row 0 pilot (unit rowC0), forecast for 38 discs at r 24 n 70: 38 x 600 s = 6.3 h (guess from the 3x cost of n 70 vs 50 times the larger r).
