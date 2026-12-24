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

## Covering rows, scored and re-forecast (07:10 UTC 24 Dec)
- Measured (cumulative per row): row 13 17 discs 52 min, row 18 15 discs 54 min, row 19 18 discs 56 min, row 20 16 discs about 58 min, row 0 (r 24, n 70) 38 discs about 60 min. Disc cost 90-220 s, not the 220-240 s of the first forecast for all rows; the 14 h estimate was 3x too high.
- Remaining rows 1-12, 15-17, 21 plus the tails: about 15 rows x 55 min = 14 process-hours; on 4 processes at load 11, done by about 13:00 UTC (70%), by the cap 21:15 UTC (95%). All rows certified at first try: 40% (the far arc ends are not scanned); a failing row costs a new table and ray (60-80 min) plus the rows made with the old one.

## H3 (written 07:11 UTC 24 Dec)
- export6a + lemma6_jump_M.py --M=5 --rp=0.08 --k=20 (default xia 0.067), then the partial and swap mutations. Forecast: rho_6a < 1 with 55% (M = 3 gave 0.04-0.07 with xia chosen per zero; M = 5 has 12 harmonic rows and the default xia is untuned); time 1-3 h (unknown; M = 3 took under an hour). If rho_6a >= 1, retry with other xia and rp before any other change.
- The rows 7-12 chain (formerly rowsD) follows H3 in the same unit.

## Crosscheck at the default point (scored 08:11 UTC 24 Dec)
- `certify_M.py crosscheck 5` at XCHECK[5] (2.7, 1.0, 0.149, ...) ran 81 CPU-minutes without finishing (started 06:49:39, stopped 08:11). No forecast was written for it; the p^ run took under 10 min. It held a slot and delayed H3 by 60 min. Stopped by me. Replace by a crosscheck at p^ with A shifted by 1e-3 (near, not at, the zero), written down before running.

## H3 first run and retry (08:52 UTC 24 Dec)
- Scored: lemma6a on the full box (state radius 3.9e-7 at xi1, rp 0.08, k 20, xia 0.067) failed: step size underflow at t = 0.9944 ('no a priori enclosure'), 40 min; not rho_6a >= 1. Forecast 55% pass, missed.
- Cause: the state box of the full box is dominated by the inner widths w (3.9e-7 at w 1e-24/1e-25); the sub-box (h 1e-20, w 1e-26/1e-27) passes Krawczyk with margins +0.970..+1.000 and gives a state radius of 3.8e-9. Retry on that export (unit h3b). Forecast: passes with 60%, 40 min.

## H3 second retry (09:35 UTC 24 Dec)
- Scored: lemma6a on the sub-box (1e-20, 1e-26, 1e-27), state radius 3.8e-9: the backward flow now runs (697 steps, final state radius 3.2e-6) but G_slow is not proved invertible (max radius of B 0.31, ||I - R G_slow|| <= 4.05); partial mutation fails as it must. Forecast 60% pass: missed.
- Retry on sub-boxes (1e-22, 1e-28, 1e-29) and (1e-24, 1e-30, 1e-31) (both pass Krawczyk, margins +1.000; state radius 3.8e-11 and 3.8e-13; units h3c22, h3c24). B's radius should scale with the state box: forecast ||I - R G|| < 1 at 3.8e-11 with 55%, at 3.8e-13 with 80%; 40 min each.

## H3 scored (10:17 UTC 24 Dec)
- lemma 6a passes on the sub-box (1e-22, 1e-28, 1e-29): rho_6a 0.187 (2429 s), and on (1e-24, 1e-30, 1e-31): rho_6a 0.127 (2481 s), partial mutation fails as it must. The first retry (1e-20, 1e-26, 1e-27) missed (G_slow not invertible, B radius 0.31). Forecast 55% / 80%: met. The state-box radius must be below about 1e-10 here; B's radius scales with it (3.1e-1, 3.1e-3, 3.1e-5 for 3.8e-9, 3.8e-11, 3.8e-13). I take the (1e-24, 1e-30, 1e-31) ball as the certificate's sub-box; h3c22 stopped after its lemma 6a (its swap mutation is not needed).
- Rows: 14 of 22 done at 10:17 UTC; unit rowsD runs rows 11 and 12 beside the chains (rowsC: 4,5,6; h3rows: 8-12, skipping rows already saved). Forecast: all 22 by about 13:00 UTC (60%), by 15:00 (90%).

## Frame test plan (10:20 UTC 24 Dec)
- Frame test: review_1079/perturb_box_M2.py (new; perturb_box.py's patches, then certify_M2.main), six box runs (qr perturbation, seeds 1-6, same h 1e-16, w 1e-24/1e-25 as the certificate), each then krawczyk on the whole box and on the sub-box. One run costs a box run, about 4.4 h at nice 19 (M = 3: 35-40 min). Six runs are 26 process-hours.
- Slots: F1 (after h3c24, about 10:57): H1 at final p^, then seed 1, seed 5. F2 (after rowsD, about 12:10): seeds 2, 6. Seeds 3 and 4 go on the slots of h3rows (about 12:40) and rowsC (about 13:00), after the covering checks. Forecast: seeds 1-5 done by 20:00 UTC (75%); seed 6 by the cap 21:15 (45%). If seed 6 is not done, report 5 of 6 and say so. All margins stay within +0.96..+1.00 of the unperturbed run (80%).

## H0 scored (10:23 UTC 24 Dec)
- H0 (h0M5.py, start data over p^ +- 1e-9 at r0 0.0622): N 135, contraction 0.4356 (Cauchy box 0.4370), sup eta 3.14e-24, rc 0; the 0.5-wide real box fails ('fixed point not verified'), rc 1. A shift of p^ by 0.5 in A still verifies (N 137, 0.5149), so it is not a control.

## Sets check, maker and H0 (10:25 UTC 24 Dec)
- theorem_A_sets_M5_s2.py (X_c 9e-25, 1e-30, 1e-31; ball = Krawczyk sub-box): HOLD, rc 0; selftest PASS (null mutations HOLD; wide, centre, kbox, six_a FAIL), rc 0. Forecast was HOLD with the ball inside X_b by 1e-16: met.
- excited_echo_zeros_M3.py --M=5 written (90f00f02); M = 3 table byte for byte unchanged, its four mutations exit 1. The M = 5 row is not testable until frame, covering and sets logs are stored.

## Covering checks, mutate --j=11 (13:02 UTC 24 Dec)
- Scored: all 22 rows (476 discs) done by 12:54 UTC (forecast 13:00 at 60%). check PASS rc 0 (6 s). check --drop=5,6 rc 3; --mutate=droprow:0 rc 3 (C8: bands reach b_1 = 392.76 < g0 402). c1check PASS (largest excess 8.1e-15, inflation 1e-11); --mutate=far fires (off-centre points outside); --mutate=nov does not fire at h = 1e-16 (smallest excess 4.8e-16 < inflation), as the script's help says below h = 1e-13: report, far is the control.
- Forecast mutate --j=11: certifies 0 discs, 20-60 min on one process. Frame seed 4 starts after it.
- Scored (13:39 UTC): mutate --j=11 took 37 min (forecast 20-60), certified 0 of 12 discs, rc 0. Frame seed 4 started 13:39 UTC (unit F4).

## Crosscheck at p^ + 1e-3 in A (13:40 UTC 24 Dec)
- Wrong-centre control of the covering: check with --x moved by 1e-12 in A: rc 3, "C1 centre: FAIL" (same centre: PASS rc 0).
- Forecast: crosscheck 5 --p=p_cross.txt (A + 1e-3) AGREE (worst difference below 1e-9 max|y|), 40-90 min on one process; its --mutate DISAGREE, rc 1, similar time. Starts after unit F3 ends (about 17:20 UTC). Risk: the default point took over 81 CPU-min unfinished; if this one passes 120 min without a result I stop it (my own unit) and report it not done.
- Update 17:56 UTC: the crosscheck at p_cross has run 122 min without a result (forecast 40-90, my stop rule 120). Two slots are free, so I do not stop it: the mutation run starts now in a second unit (Xm), and both get until 19:30 UTC, then are stopped and reported not done. Chain unit X's own mutation step is dropped (X stopped when its crosscheck ends).

## Frame test scored (18:25 UTC 24 Dec, times from file mtimes converted to UTC)
- All six runs pass (box rc 0, Krawczyk rc 0, sub-box rc 0, margins as the record's). Forecast "6 of 6 pass with the same margins": right.
- End times in UTC, with the forecast: seed 1 14:16 (3.7 h, forecast 4.4 h), seed 2 15:23 (forecast 14:30-15:00, 23 min late), seed 3 15:54 (17:00), seed 4 16:45 (18:00), seed 5 17:27 (18:30), seed 6 18:14 (19:00-20:30). Seeds 3-6 ended 65 to 165 min before the forecast: the load was lighter than I assumed once the covering rows had finished.

## Crosscheck scored (19:28 UTC 24 Dec)
- Forecast AGREE in 40-90 min: MISSED. The crosscheck at p_cross ran from 15:54 to about 19:30 UTC (3.6 h) with no result, and its mutation run (unit Xm, from 17:56) none in 1.6 h. I stopped both units, as written above. Not done; the M = 5 crosscheck at p^ gave DISAGREE 1.3e-5 earlier (chk16b.log), unexplained.
