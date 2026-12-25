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

## Crosscheck follow-up for t5 (written 19:33 UTC 24 Dec, before any run)
Task: find the cause of crosscheck 5's 1.3e-5 at p-hat. Cap 21:45 UTC. At most 4 threads.
- Step 1 (inner_np at p-hat, J1/J3/J5 at xi 0.2, 0.25, 0.3; variants rtol/atol x10 and /10, A + 1 ulp, A + 1e-13, r0 x0.95, x1.05): rounding hypothesis. Forecast: base J as in chk16b.log (J1 1e-6, J3 5e-6, J5 1.2e-5 at 0.2). If rounding, the variants (b)-(d) move J by order its own size (not 1e-9 of it). My probability: rounding 65%; a systematic (the variants all give the same J to 3+ digits: inner_np is stable and differs from the exact zero) 35%. If systematic, the cause is a model difference or the series start at r0, not rounding.
- The crosscheck's docstring says it is for a point near, not at, the zero (J natural size). At p-hat the exact J is 1e-41 and the comparison is of rounding noise with zero, so the AGREE bar 1e-9 max|y| is a test of inner_np's absolute noise, not of the model.
- Step 2 (value_mp.py at 30 and 40 digits at p-hat; bar |J|/max|y| <= 1e-20 at both; at A + 1e-3 the two codes' J agree to 1e-10; control A + 1e-6 must fail the first bar). Forecast: bar met at both digits with 70% (p-hat from the rigorous box is a zero to 1e-30); if value_mp's own floor is above 1e-20 at M = 5 (value_mp_floor_check.py exists), it fails with 30%. Time 10-40 min per run on one process (guess; value_mp at M = 5 is untried by me).
- Step 3 (d2check): the finite difference is below the working precision at h 1e-16..1e-20 (a ratio of 122 identical at three h means the difference is not h-limited, so more likely the derivative or the comparison is wrong, not rounding). Forecast: not solved by smaller h: 60%; solved at h 1e-8..1e-12: 40%.

### Scored at 19:35 UTC: inner_np variants (step 1)
Forecast: rounding 65%. Result: J moves by its own size or more in every variant (table in cc/*.json). Hit.

### Added 19:46 UTC, before the next runs
- value_mp step 2 scored: p-hat J at 30 digits max 3.7e-21 rel, at 40 digits 5.4e-31; bar 1e-20 met; control A + 1e-6 gives 3e-3..7e-2 (fires). Forecast 70% met: hit; my time forecast 10-40 min: hit (5-6 min).
- Forecast now: mp code at p-hat rounded to float64 (all six parameters) gives J1,J3,J5 at 0.2 of order 1e-6..1e-5, matching inner_np base to about 1 digit (60%); the 1.3e-5 is then the rounding of p-hat to doubles, not a defect of inner_np's integrator (but integrator noise from rtol is comparable, 1e-7..1e-6, per the tight variant).
- d2check: the failing entries all involve direction k = 4 or 5, where delta was 1e-22. Forecast: with delta 1e-18 the worst midpoint ratio falls below 1 (55%); else the derivative or the chart conversion is wrong.

## d2check at delta 1e-18 and the 1e-20 run (2026-12-24 20:21 UTC)
Measured before this block: at delta 1e-18 for k = 4, 5 (k 0-3 as before) d2check exits 0 (worst midpoint ratio 0.067), --mutate=fd exits 1; but the Richardson err/|FD| rose from 2e-9 to 0.19 and the deviation from the box midpoint did not fall (5.4e-7 -> 1.1e-6 of |FD|, worst entry).
Forecast for delta 1e-20 (k = 4, 5): if the deviation is rounding noise ~ 1/delta, it falls to about 5e-9 of |FD| and the worst ratio is below 1 (25%). If it stays near 5e-7 of |FD|, it is not noise in the FD and the midpoint form is judging something else (box variation or a small error in D2) (65%). Truncation at 1e-20 spoils it (10%).

Tolerance test (2026-12-24 20:22 UTC): k = 5, delta 1e-20, s = +-1 only, numerics tol 1e-42 and order 36 (stored runs: 1e-32 and 30), against the fd20 points. Forecast: the central quotient of Dg changes by a relative amount that matches the 5e-7 deviation, if the deviation is integration error (40%); it changes by under 1e-9 (45%); the run is more than 2x slower (60%).

## Scores of the d2check block (2026-12-24 20:48 UTC)
- "delta 1e-18: worst midpoint ratio below 1 (55%)": it fell (0.067), but because the Richardson error grew 10^8-fold, not because the deviation fell. Right on the number, wrong on the reason.
- delta 1e-20 forecast: deviation stays near 5e-7 |FD| (65%): hit (5.37e-7 at 1e-22 and 1e-20, same entry). Noise ~ 1/delta (25%): miss. Truncation spoils it (10%): partly (err/|FD| 1.9e-5 at 1e-20), but the check passed.
- Tolerance test: quotient changes by under 1e-9 (45%): hit (2.4e-33). Changes by the 5e-7 deviation (40%): miss. More than 2x slower (60%): miss (728 s against 478 s, 1.5x).
- I had also expected the hypothesis "FD below working precision at 1e-22" (t5's wording) to be the cause; the data refute it.

## Box reruns for t5's two cuts (2026-12-24 20:52 UTC)
Task: box (1e-16, 1e-24, 1e-25) rerun with (a) the second variation's Taylor order 16 -> 22 (CERTIFY_M_NJAC=22, NTAY 28), (b) start data N 135 -> 160 (run_M N_in=160), then d2check with the stored 1e-22 differences; deviation at entries (0,0,5), (0,1,5), (1,1,5), (1,1,4).
Forecast: (a) makes the deviation fall at least 100x and d2check exit 0: 40%. (b): 15%. Neither: 45%. Either run fails to start or is refused (the N = 135 start is tied to a checked path): 20%. Each takes 12 to 20 min (box run was 737 s; order 22 costs more).

### Scoring (2026-12-24 21:10 UTC)
N 160 stopped by t5 at 21:10 UTC (no result). Order 22 pending. My "12 to 20 min each" was wrong by a factor of 15 to 20: I took 737 s (the resumed real leg's log) for the run; the stored log gives 15521 s. t5's "about 12 minutes" had the same error.

### Order 22 forecast, written 2026-12-25 05:31 UTC while the run (i360s5-boxj22b) is at arc step ~450 (before any result)
Forecast: the deviation falls at least 100x at (1,1,5) and d2check exits 0: 35%. Falls 10x to 100x: 15%. No change (within 2x of 3.5e-8, 2.8e-8, 5.3e-7, 9.6e-9): 50%. Reason: remJ/remH are balls whose midpoint may miss the cut, but a deviation that is identical in boxes of h 1e-16 to 1e-20 points to a part independent of the start box, which fits a per-step cut only if the cut is not amplified by the box. Hard stop 10:00 UTC (t5).

## H fit of t5's 05:46 UTC hypothesis (written 05:47 UTC 25 Dec by the clock, before the fit; I had already looked at step 1)

Step 1 first, what I saw before writing this: the chart file (`boxes/chart_M5_s2b.json`), the box and the FD file's chart all take
the same C (the first-order chart's H, 4 x 2) as the same strings; the chart's p^ and the refinement's p^ differ only in the 50th
digit of component 4. So dH from different H in the two files is, to 1e-50, zero by construction.

Forecast of step 2 (the 24-equation fit of mid - FD for each j in {0, 1}, 4 unknowns dH[., j]): the residual stays near the
offsets (hypothesis dead), 85%. Falls to the size of 3 Y err (fit absorbs it): 10%. In between: 5%.
Scored as: residual / offset norm >= 0.5 for both j: dead; <= 0.01 and max residual / tol (3 yerr + 1e-10 |FD|) <= 1: absorbed.
Controls: a planted dH on a copy must come back (to 1e-6 relative); a random vector of the offsets' norm must keep a
residual above 0.5 of its norm.

## Start and transport test of t5's 05:52 UTC message (written 05:5x UTC 25 Dec by the clock, before either result)

Question: is the ~5e-9 relative bias of the box midpoint in the 8 mixed entries (j in 0, 1; k in 2..5) already in the start (W0 midpoint
against the differenced first-variation columns of the start data), or in the transport (outer first-variation columns at the end)?
My forecast: start agrees to 1e-12 or better, start cleared 60%; start gap of about 5e-9 (3e-9 to 1e-8) 25%; in between 15%.
Since the first variation's outer columns of the box differ from the (delta^2-corrected) FD means by less than 1e-9 in my
d1cmp.py (3.8e-10, 8.5e-10 before the delta^2 correction), I expect step 2's outer-column gap at the end to be below 1e-9 (65%).
The end-point comparison cannot see a 5e-9 gap if the first variation is accurate to 1e-9: then the transport of the mixed
second variation itself (remainder, source assembly) is left.
Scoring: gap/|W0| entrywise: <= 1e-12 start cleared; 3e-9 to 1e-8 start is the cause; end outer column gap >= 3e-9: transport cause.

Step 2 (outer first-variation columns at the end point): the means of the +-delta points carry a delta^2 term (7.7e-10, 1.7e-9 in my d1cmp.py), so
I use D0 = (4 m(delta) - m(2 delta)) / 3 with the s = +-1 and +-2 point files (error delta^4). Forecast: the box's LV0 midpoint columns 0, 1 agree with
D0 to 1e-12 or better (inner columns agree to 7e-14 at the plain mean); a 5e-9 gap 15%.
Scoring: column gap / column max <= 1e-11 clears the transport's first variation; >= 3e-9 is the cause. Control: D0 with column 0 scaled by 1 + 5e-9
must show 5e-9; the plain mean (no Richardson) must show 7.7e-10 (it did).

Scored 06:14 UTC 25 Dec: start cleared (forecast 60%): all eight (j, k) pairs agree to <= 1.6e-24 of max|W0| (worst entry relative 1.1e-22); planted 5e-9 shows as 5.00e-9 in all.
Step 2 (forecast 85% agree to 1e-12): LV0 columns agree with the Richardson D0 to 2.6e-16 (column 0), 7.0e-16 (column 1), 2.7e-26 (inner); planted 5e-9 fires.
So neither the start nor the end value of the first variation carries the 5e-9; it is in the transport of the mixed second variation, or in the FD points' own second derivative.

## Bisection test of t5's 06:15 UTC message (written 06:18 UTC 25 Dec by the clock, before any result)
Reading (b), no cost: entries (i, j, k), j in 0, 1, k in 2..5, 48 in all, where |mid - FD| >= 10 |FD_(j,k) - FD_(k,j)| (Y-transformed, as d2check).
Forecast: the 4e-12 to 6e-9 disagreement is the max over rows; per entry most of the 48 qualify (the offsets are 5e-9 typically): 38 or more of 48; the
j = 1 pairs (disagreement 3e-9 to 6e-9, offsets 9e-9 to 5e-7) lose several. Reading (a): the FD points follow another path (217, 104, 35 steps of its own legs,
plain Taylor integration) than the box (999 arc steps, Lohner), so a bias in the box's transport is not shared with the FD.

Result of reading (b), 06:2x UTC: 34 of 48 entries qualify (offset >= 10 x copy disagreement): all 16 j = 0 entries; 18 of 32 j = 1 entries (14 do not, all j = 1:
rows 0, 1, 2, 3, 4, 5 of (1,2)..(1,5) with disagreement 5e-10 to 7e-9). Forecast "38 or more of 48": MISSED (34). Median offset/|FD| of the 34: 5.6e-9.
Reading (a): same path (CS.legs_for(CM.path_for(5)): ray, arc, real, leg parameter t 0 to 1). Box: Lohner steps on the 2^-30 grid, 2336 / 999 / 117 steps at order 16.
FD points: Taylor integration (certify_M_lohner.numerics_run, N 30, tol 1e-32), steps on the 2^-40 grid, 217 / 104 / 35 steps. So the two programs do not share steps, and a transport bias of the
box is not shared with the FD points; the FD's V agrees at the end (d1rich), so its difference quotient is expected to agree too, and the FD's two copies (j,k), (k,j) agree to 4e-12..7e-9.

Bisection (t5 06:15): stations are the arc-leg checkpoints of the RUNNING order 22 box (h 1e-16, same box; order 22 vs 16 differs by a remainder estimated at 1e-21): A = arc t 0.335583 (step 374 of 999),
B = arc t 0.692637 (step 803), both on the box's 2^-30 grid, so also on the FD's 2^-40 grid; no new box integration. FD: the stored points of direction 5 (s = +-1, +-2, delta 1e-22, the stored 60-digit p strings),
run to A and B in one pass (clamped steps), W_05 = Richardson d/dx_5 of the chart column V_0 (Wm T), compared with the box's W midpoint (cW + Q qW) entry by entry in y, with V_0, V_5 and the centre beside it.
Forecast: gap in W_05 / max|W_05|: at A <= 1e-12 50%, about 5e-9 30%, between 20%; at B <= 1e-12 35%, about 5e-9 35%, between 30%. Scoring: <= 1e-12 clean; 2e-9 to 1.2e-8 is the full bias.
Controls: the FD side times 1 + 5e-9 shows 5e-9; V_5 and the centre y must agree at 1e-14 or better (else the stations differ and the comparison means nothing).

Scored 06:38 UTC (stations E, A, B; logs/station_E.log, station_AB0.log, station_AB1.log). Stations: E = ray t 0.00352 (box 25 steps, order 16; FD 3 steps), A = arc t 0.335583 (box step 374, FD 38), B = arc t 0.692637 (box 803, FD 75).
Gap in W_05 / max|W_05| (box midpoint vs Richardson d V_0 / dx_5 of the FD points, delta 1e-22): E 8.1e-25, A 2.9e-20, B 1.2e-18. V_0, V_5, y agree to 1e-34 or better at all three. Controls fire: scaling by 1 + 5e-9 shows 5.00e-9 at all three.
Forecast (A <= 1e-12 50%, B <= 1e-12 35%): both hit the <= 1e-12 band, so the bias is NOT early. The gap grows with the steps (x3.6e4 from E to A, x40 from A to B) like W itself, not a jump.
Next station C = the arc end (order 22 checkpoint, the end-of-leg save), written before its result: <= 1e-12 45%, about 5e-9 35%, between 20%.

Scored 06:53 UTC: station C (arc end, order 22, 999 arc steps): gap 2.8e-15 (forecast <= 1e-12 45%: hit). Real leg: D (t 0.6268, box step 83) 1.7e-11, end (t 1.0) 6.7e-10 at order 16 AND order 22 (the order does not move it).
So the 5e-9 grows inside the real leg (relative gap, max over rows): 2.8e-15 -> 1.7e-11 -> 6.7e-10; arc end is clean. FD self-consistency at the end (central +-1 vs +-2) 5e-13, far below it.
Next, written before the result: real-leg stations R10 (box step 10, t 0.03325) and R30 (step 30, t 0.17359) restarted from the arc-end checkpoint at order 22; the FD restarted from its own arc-end state.
Forecast: gap at R10 <= 1e-13 70%; at R30 between 1e-13 and 1e-11 60%.

## R10 and R30 scored (2026-12-25 06:57 UTC)
Forecast (written before the FD finished): gap at R10 <= 1e-13 (70%); gap at R30 between 1e-13 and 1e-11 (60%).
Result (logs/station_R.log): R10 1.62e-15 (hit). R30 5.30e-14 (MISS: below 1e-13). Controls 5.00e-9 fire at both.
Gap in W_05 along the real leg: arc end 2.8e-15, R10 (t 0.033) 1.6e-15, R30 (t 0.174) 5.3e-14, D (t 0.627) 1.7e-11, end 6.7e-10.
Growth is smooth, no jump at a station, and it follows max|W_05| (4e13, 6e14, ..., 1e19). The gap is not early and not at the leg boundary.
Displacement test (station_shift.py, end of the leg): the per-row x = (box - FD) / (d2 V_0/dx_5^2) is not one value across rows (spread 22 x the median), so the gap is not one shift along x_5. The script has no planted control and its +-2 vs +-1 line (6e-88) is not trusted: not quoted.

## t5's seed test (written 2026-12-25 06:59 UTC, before the search and the run)
t5's reading: a fixed seed of about 1e-15 (one float64 conversion of a mixed-pair value) that the real leg amplifies by about 2e5.
Notes against it, from the stations: the gap is 1.2e-18 at arc t 0.69 and 2.8e-15 at the arc end, so the arc end is not where a seed enters at a fixed size; the gap in W_05 rises 2000x in the last third of the arc.
1. Search for a float64 conversion on a path of a mixed pair W_jk (j in 0,1; k in 2..5), box side and FD side: finding one that touches the mixed source (D2F[V_j, V_k]) or the chart at a point that depends on x_5: 40%. Finding any conversion at all (also harmless ones): 90%.
2. Amplification: box_real.py resumed from the arc-end checkpoint with the W_05 midpoint of each entry moved by a random relative 1e-15 (seed fixed, entries independent, signs random), the real leg run to step 30. Compare W_05 against the unperturbed station R30 (the box with the same code, same checkpoint). Forecast: the relative difference (over max|W_05|) at R30 is between 1e-13 and 1e-11 (t5's 2e5 would be ~1e-10 at the end, R30 sees part): 35%; below 1e-14 (amplification below ~10, relative): 45%. The end-of-leg amplification of 1e3 or more (t5's reading holds): 30%.
3. If a conversion is found and fixed, d2check passes unchanged: 50% given a conversion is on the mixed path.

## Hypothesis S: the start series differ, the flow amplifies it (written 07:03 UTC, before the run)
Reasoning (from the stations, not a new run): the gap is not zero before the arc end: E 8.1e-25 (ray t 0.0035), A 2.9e-20, B 1.2e-18. A conversion at the arc end cannot give the gap at B, E, A, so the seed is earlier. startcmp's start mismatch (box W0 against the FD start at 5e-9-free control) is 1.6e-24 of max|W0|, worst entry 1.1e-22, the size of E's gap. The FD points run the placeholder start (certify_M.start_mode with CERTIFY_M_START=placeholder: a truncated series with an assumed error ball); the box's W0 midpoint is D^2 Y_N from fixed_point_M's series (start_data2), with D^2 eta (the true remainder, a ball of radius up to e_k) not in the midpoint. Both midpoints then miss the true start by about the series error, and the flow amplifies that by 1e14 or more for W (not for V_0: its gap at the arc end is 1e-30).
Test: FD points s = +-1 of direction 5 (central, delta 1e-22: the s^2 term is 1e-44), start mode fpm (CERTIFY_M_START unset: fixed_point_M.start_data_M, the box's own series function), same N, tol, steps rule, stops at E, A, B, C, R10, R30, D, F. Compare against the same box stations with the central-difference version of station_cmp.
Forecast: gap at F (real leg end, order 22 box) falls from 6.7e-10 to <= 1e-12: 55%; to <= 1e-10: 70%; unchanged within a factor 3: 20%. At C: <= 1e-17: 50%.
If it falls: the cause is the start: the two midpoints are both approximations of the start (series truncation, different programs), the true W0 lies in the box's radius; d2check's midpoint form compares two different truncations. Then a d2check threshold from the radius is not loosened by me; t5 decides. The rerun of d2check with the fpm-start FD file is the item 3 test.
If unchanged: S is wrong, the box side owns the seed; go to step 4.

## S scored, and the next test (written 07:17 UTC, before the run)
S (FD with the fpm start instead of the placeholder start): the FD station files are bit for bit equal to the placeholder ones at station E (max relative W difference 0, max |y| difference 0 in the stored 35 digits), and the gaps at all 8 stations equal the earlier ones to 3 digits (E 8.08e-25 ... F 6.75e-10). Direct check at the FD point: fpm and placeholder start values differ by 6e-76 (y) and 1.6e-76 (columns). S is refuted: the FD's start is not the cause. Forecast was 70% for a drop to <= 1e-10: missed.
Seed amplification (seed15, W_05 of the arc-end midpoints moved by 1e-15 relative, uniform random per row): W_05 gap to the unseeded box 7.4e-16 at R10, 5.6e-16 at R30, 5.9e-16 at D (step 83). Amplification of the seed along the real leg: 1 (not 1e5). By t5's criterion (>= 1e3) his reading, a 1e-15 seed at the arc end amplified 2e5, is wrong. (Step 117 not saved by box_real_seed.py's stop rule: end value not measured; the three stations show no growth.)
Remaining place for the 1e-24: the box's W0 midpoint is the midpoint of D2 Y_N over the hull of p(X) (certify_M2.start_data2), not the value at x = 0. The hull of p(X) is not centred on p^ (the chart term Gamma[x_o,x_o]/2 shifts it by w^2 Gamma/4, w = 1e-16 outer), and the D2 eta ball enters the midpoint when it is not symmetric. startcmp's FD side is at p^ itself (a point).
Test W (start data only, 2 x 286 s): start_data2 at the stored widths (outer 1e-16; inner 1e-24, 1e-25, 1e-24, 1e-25) and at widths scaled by 1e-3 (outer 1e-19; inner 1e-27, 1e-28, 1e-27, 1e-28). Compare the W0 midpoints of the 8 mixed pairs (0,k), (1,k), k = 2..5, with each other and with the FD-differenced start columns (delta 1e-10, Richardson +-1, +-2, as startcmp).
Forecast: W0 mid at scaled widths agrees with the FD-differenced start to <= 1e-30 of max|W0|: 55%; the gap falls by a factor between 1e2 and 1e7 (scaling like w^1 to w^2): 25%; unchanged within a factor 3: 20%.
If it agrees: the cause is the box's midpoint offset by the hull centre (a property of the C2 midpoint form); the enclosure is unaffected, d2check compares a hull-centre midpoint against a p^ finite difference. The fix is the box midpoint at x = 0 (the centre of the chart) for W0, with the radius widened to cover the shift, not a threshold change; then the real leg needs the rerun (about 8 h at order 22: t5's word).

## Absolute seed (written 07:18 UTC, before the run)
Why: the row-relative seed (eps u_i |W_05,i|) stays 6e-16 of max at R10, R30, D; an absolute error in rows where |W_05| is small and the flow grows it is not covered. startcmp's start mismatch is 1.6e-24 of max|W0|, absolute.
Run: seed eps 1e-15 x max|W_05| x u_i (u uniform in [-1, 1], same rng) at the arc end, order 22, steps 10, 30, 83, 116.
Forecast (gap to the unseeded station, W_05 / max): R10 about 1e-15 (certain); D >= 1e-13: 45%, between 1e-15 and 1e-13: 45%, below 1e-15: 10%. End amplification of the abs seed >= 1e3: 25%.
If D >= 1e-13: the real leg amplifies absolute errors by >= 1e2 and the observed gap can be an absolute seed of about 1e-15 (the arc-end gap is 2.8e-15): t5's reading stands in the absolute form, the seed is earlier than the arc end (E 8e-25 absolute 1e-24).

## W scored in part, and the limit test (written 07:23 UTC, before the runs)
Result of W (start data only, widths x1 and x1e-3, N 135 both): the W0 midpoints of the 8 mixed pairs differ by 6e-26 to 1.3e-24 of max|W0|; the same size as startcmp's gap to the FD (1.6e-24 of max). The enclosure radii (1.6e-11 to 7e-11 of max) do not change with the widths.
Abs seed (eps 1e-15 x max|W_05| x u_i at the arc end): gap 9.8e-16 at R10, 1.5e-15 at R30 (the unseeded gap R10 to R30 grows 33x, seeded 1.6x): the transport does not amplify an absolute seed either.
Test L: start_data2 at widths x1e-6 and x1e-9 (units startW1e-6, startW1e-9) and the FD-differenced start columns (startFD.py, delta 1e-10, Richardson +-1, +-2, placeholder = fpm to 6e-76), the 8 mixed pairs, 70-digit strings.
Forecast: |mid(1e-3) - mid(1e-6)| is <= 1e-3 of |mid(1) - mid(1e-3)| (a linear or quadratic term in the widths): 65%; mid(1e-9) agrees with the FD-differenced start to <= 1e-28 of max|W0| for all 8 pairs: 55%; stays at about 1e-24: 25%.
If it agrees: the 1e-24 is a width-dependent midpoint (the box midpoint is not the value at x = 0): the start W0 is the seed, amplified by 1e14 to 1e15 over the whole path (E 8e-25 to F 6.7e-10; the earlier seed tests only seeded at the arc end and the transport there amplifies by 1x, so the amplification happens before the arc end: E to C 3.5e9, C to F 2.4e5).

## Step-1 centre error (written 07:41 UTC 25 Dec)
Reading: the box centre of each step is poly_N(h) + mid(h^(N+1) c_(N+1)(Yt)) (certify_M_lohner.py:165, certify_M2_lohner.py:326), so its orbit carries the remainder's midpoint error each step; the flow amplifies it 1e36. Test: step 1 of the ray from the start centre c, h = 0.0001250002533197403, against a Taylor step of order 60 from the same c (truth to ~1e-100).
Forecast: box centre vs truth, max|dy|/max|y| = 5e-48 to 7e-48 (65%); the N = 28 polynomial alone is at least as far (80%); the FD (N = 30) is within 1e-60 of truth (60%), so the 6e-48 is the box's. If the box centre is within 1e-60 of truth, the gap is the FD's and the box is exonerated.

## Step-1 centre scored, and the real-leg-only test (07:48 UTC 25 Dec)
Scored: the box centre at ray step 1 is within 1.3e-77 of an order-60 step from the same c; remainder midpoint 7e-51; so my 65% forecast of 6e-48 missed. Also: station_S used central +-1 means, whose y, V0, V5 gaps carry the delta^2 bias; the Richardson logs (station_F22, D, C) give y 1.6e-24, V0 5e-22, V5 6e-26 at the end against W05 6.7e-10. So y, V0, V5 agree and only W05 does not.
Test: from the box's own arc-end midpoints (stationC_arcend_j22.ckpt: y, V0, V5, W05, W55), differentiate the real leg numerically (y = c + s d V5 + s^2 d^2 W55 / 2, V0 = V0 + s d W05, s = +-1, +-2, d = 1e-22, plain Taylor N = 30 as fd_station), W05 end = Richardson; compare with boxfinal_1e-16.json (W05, V0, V5, y at t = 1).
Forecast: (A) it reproduces the box end W05 to 1e-12 relative or better (50%): the real leg is right and the error is in the arc-end data or earlier. (B) it shows the 6.7e-10 (45%): the box's W transport on the real leg disagrees with the numerical derivative of its own V0. Either way y and V0 end gaps stay under 1e-20.

## Real-leg-only test scored (07:50 UTC 25 Dec)
Outcome B: from the box's own arc-end midpoints the numerical derivative of the real leg gives box vs Richardson W05 6.74e-10 (central +-1 6.75e-10; +-1 vs +-2 5.35e-13; control x(1 + 5e-9) 4.8e-9 fires); y 1.59e-24, V0 2.9e-16 (even-order term of V0 not seeded, irrelevant for the odd difference). Forecast B 45%, A 50%: A missed. So the whole 6.7e-10 is made inside the real leg (117 box steps vs 35 FD steps) from identical data; the 2.8e-15 arc-end gap and the early path play no part.
Next: gap along the real leg from the same start, at R10, R30, D (t 0.0333, 0.1736, 0.6268). Forecast: it starts at 0 and reaches 1e-15 (R10), 3e-14 (R30), 1.7e-11 (D) like the full-path numbers (70%), growing as |W05| and the flow do, no jump.

## Stations along the real leg from the box's own arc end (07:55 UTC 25 Dec)
Scored: from identical start data the gap is 1.48e-15 (R10), 5.57e-14 (R30), 1.715e-11 (D), 6.74e-10 (end), the same as the full-path numbers (1.6e-15, 5.3e-14, 1.7e-11, 6.7e-10); forecast hit. So the gap is made inside the first 10 real-leg steps (from 0 at t = 0), then follows the growth; the arc-end gap of 2.8e-15 is forgotten. Controls (x(1 + 5e-9)) fire at 5e-9.
Next: the pattern of the entrywise relative gap at R10 (uniform ~1e-15 = float64-level, or concentrated in some rows or entries), and the box steps 1, 2, 4 of the real leg against the FD to the same t. Forecast: the entrywise gap is not uniform; the large rows are the big-|W05| rows (60%).

## Entrywise pattern at R10, and the per-step test (07:58 UTC 25 Dec)
Scored: at R10 the relative gap is spread over all rows (10/50/90% quantiles 5e-16, 2e-15, 9e-15; the largest rows 4e-16 to 1.5e-15), no row dominates; forecast "not uniform, big rows dominate" missed. Growth: the relative gap grows x4.5e5 from R10 to the end while max|W05| grows x2.7e5, but a relative seed does not grow, so the gap is sourced all along the leg.
Test: per-step local error. Run the box real leg from the arc end with a callback at every step that keeps the midpoints (y, V0, V5, W05, W55); then for each step k differentiate the flow from the box's state k to the box's t_(k+1) (same method as real_fd: +-1, +-2, d = 1e-22) and compare W05 with the box's state k+1 relative to max|W05|. Seed gap is 0 by construction, so e_k is what step k makes.
Forecast: e_k is below 1e-15 for k <= 10 (80%); the sum of e_k over the leg is within a factor 3 of 6.7e-10 (60%); the late steps (k > 80) carry more than 90% of it (55%) or a few steps spike (30%).

## Per-step local error scored, and ball vs point midpoint (08:18 UTC 25 Dec)
Scored (real_local.py, 96 of 150 steps read, rc pending): local relative W05 error e_k of one box step against the FD from the box's own state: 1.5e-17 at step 1, 5e-16 at step 10, 1.6e-14 at step 36, 6e-14 at step 61, 6.6e-13 at step 82, 4e-13 at step 96. Forecast 'e_k below 1e-15 for k <= 10' hit; 'late steps (k > 80) carry > 90%' missed (the error is spread, growing with |W05|); sum e_k about 5e-11 by t 0.55, consistent with the cumulative 1.7e-11 at t 0.63. The FD's own +-1 vs +-2 spread is 1e-17 to 1e-17 of that, so e_k is the box's.
The box's step midpoint is a point calculation in exact ball arithmetic, so a local error of 1e-13 at order 22 should not exist; candidate: arb routines (block / threaded multiplication, series products) that keep midpoints only as accurately as the radii allow (W's relative radius is 500-1000).
Test (step_probe.py): from one stored state, JX*cW + H with the box's ball X and VX, and again with X and VX replaced by their midpoints (zero radius), then both against the FD over the same step.
Forecast: ball version differs from point version by 1e-13 to 1e-12 relative (65%); the point version is within 1e-16 of the FD (65%); otherwise (25%) the two versions agree and the error is in the formulas.

## Cause found, fix forecast (08:20 UTC 25 Dec)
Found (step_probe2.py at real-leg step 31, boxR_s30.ckpt): one step's W05 gap box vs FD 1.47e-14 relative; the same step in point arithmetic (X, V(X) replaced by midpoints) gives 7.5e-18 against the FD (FD +-1 vs +-2 6.8e-22); ball vs point differs only in H, and only through the ball V(X) columns (ball X alone 8e-25, ball V(X) alone 1.47e-14), in the pairs with an outer direction ((0,4) 3.6e-12, (1,4), (1,5), (0,1) of their own max|H|), not (4,5), (5,5) (1e-21). mulmid.py: acb_poly / acb_series product of two series with relative radius r shifts the midpoint of the product by about 2e-9 r (r 1e-16 .. 1e-3), a python loop of ball products does not (0). So the library's polynomial multiplication keeps the midpoint only to 2^-30 of the radius; every shifted midpoint is still inside its ball, the enclosure is unaffected.
Fix: the centre cW of the new W is taken from the same step in point arithmetic (centre X, centre V(X) = cV, plus the midpoints of remJ and remH); JW (ball) still encloses, and w2n's q-part is formed from JW - cWn, so the enclosure stays rigorous.
Forecast: one step at R30 then agrees with the FD to 1e-16 (80%); the real leg from the arc end gives the final W05 gap against the FD of 5e-15 or less, from the arc end's 2.8e-15 (70%); d2check on a box ending with that real leg passes with the thresholds unchanged, 24 entries (70%). Step time 1.5x to 2x.

Run: boxes/box_M5_s2b_1e-16_j22fix.json = the order-22 box with the fixed centre, resumed from the stored arc end (leg 2, t 0, 2336 + 999 steps from the old code), real leg only. Forecasts above stand: end W05 gap vs the FD about 5e-15 or less; d2check exit 0 with the 24 entries passing; time about 250 s start data + 1400 s real leg. Control: --mutate=ballmid (old centre) must reproduce 6.7e-10 (not run in full; the one-step control gave 5.3e-15 against 6e-23).

Per-step forecast scored (real_local.py, 150 entries incl. 33 zero-length checkpoint entries, rc 0): sum e_k 8.85e-10 against the cumulative end gap 6.74e-10 (within a factor 3: hit); e_k <= 1e-15 for steps <= 10: hit; 'late steps (k > 80) carry > 90%': the sum over k > 80 is not > 90% by a spike; the largest single e_k is 1.4e-10 at the last step, and e_k grows with |W05| (1.5e-17 at step 1 to 1e-10 at the end), i.e. the shift is a fixed fraction of the (growing) relative radius of V(X), not a spike (forecast 'spike' missed, 'late' approximately hit).

08:5x UTC 25 Dec. Result of the first fixed real leg (boxj22fix): W05 end gap vs the FD 2.0e-10 (was 6.7e-10; forecast 5e-15 or less: MISSED), d2check exit 1, worst midpoint ratio 309 (forecast pass: MISSED). Reading: _step put JW - cWn into the q part, so c + Q q still has the ball midpoint of JW; the shift only moved from c to q. The 3.3x drop comes from the transport term.
Second fix (_zero_mid): the new q's midpoint goes into its radius (rigorous, same set), so the W midpoint is cWn. Forecasts: end gap vs the FD <= 5e-15 (75%, 1e-13 or less 90%); d2check exit 1 -> 0 with the 24 entries passing and thresholds unchanged (65%); --mutate=fd still fails (95%); the enclosure radius grows by <= 1e-10 relative (90%).

Scored 09:11 UTC (second fix, j22fix2): end gap vs the FD 6.7e-26 (forecast <= 5e-15: hit, far better); d2check exit 0, worst midpoint ratio 1.33e-4, 0 of 126 over 1 (hit); --mutate=fd exit 1 (hit); radius growth: mixed pairs rad/|FD| equal to the stored box to printed digits (hit). Selftest of certify_M2_lohner.py PASS. Step time: real leg 1065 s against 1299 s for j22fix and ~840 s stored (forecast 1.5-2x: this is 1.27x).

## Full order-22 rerun with the fixed code (t5 accepted 09:3x UTC 25 Dec), forecasts written before the start
Pinned: certify_M2_lohner.py sha256 fe66dd204d97f7b6510a7b336dbc64287fd06ccb04c3c2cb0fe3843f54e2e421 = the pushed file (wip/i360-echo-m5 719621e27); python-flint 0.9.0, FLINT 3.6.0 (written again to boxes/box_M5_s2b_1e-16_fix.env by the unit). Unit i360s5-boxfix, nice 10, one process (BLAS/OMP 1 thread), checkpoint every 600 s, orders [28,22], out boxes/box_M5_s2b_1e-16_fix.json.
Reference: stored order-16 data file / the j22 box / the hybrid j22fix2 (cmp_final.py): end max q radius 2.280e-22 in all three, V radius 4.314e+03, W radius 1.205e+26 (j22 1.192e+26; hybrid 1.205e+26), centres equal to 1e-61 absolute, V midpoints to 5e-27 relative.
- Final constants of the new file against the stored ones: q radius, V radius and W radius within 2% (90%; W radius 1.19e26 to 1.22e26); centre c within 1e-40 (80%); V within 1e-20 (85%).
- d2check: exit 0 (92%); worst midpoint ratio within a factor 3 of 1.3e-4 (80%; it may be lower, the arc end carried a 2.8e-15 offset in the hybrid); 0 of 126 entries over 1 (92%); --mutate=fd exit 1 (97%); selftest exit 0 (97%); sets check with the new box PASS, its five mutations fail as before (95%; the hybrid passes already, 09:14 UTC).
- Time: the stored order-22 run took 24924 s on a shared machine; the fix cost 1.27x on the real leg (1065 s against 840 s); forecast 8.8 h (7 to 14 h, 80%); ray about 50%, arc 40%, real leg 4%.
- End gap of W05 against the real-leg finite difference (real_fd_final.py from the new arc-end state): 1e-15 or less (70%), that is the hybrid's start gap (2.8e-15) gone.

Own short test (t5 step 3), real leg from the stored arc end with --mutate=ballmid (old centre and old q) at the pinned code, unit i360s5-ballmid, out boxes/box_M5_s2b_1e-16_ballmid.json (ckpt key patched to mutate ["ballmid"]): forecast d2check exit 1 (95%), worst midpoint ratio 100 to 150 (70%; the stored order-22 box gave 122), W05 end gap against the finite difference (real_fd_final.py) 5e-10 to 9e-10 (80%), time 700 to 1000 s (70%).

Scored 09:25 UTC, ballmid control (unit i360s5-ballmid, real leg from the arc end, 485 s): d2check exit 1 (hit), worst midpoint ratio 122, the four entries 122/114/91/55 and 24 entries over 1, the same as the stored box (hit, 100 to 150), W05 end gap against the FD 6.74e-10 (hit, 5e-10 to 9e-10), control (x 1 + 5e-9) 4.8e-9, time 485 s (forecast 700 to 1000 s: missed, the machine was less loaded than for the fixed run's 1065 s). So the old code at the box level gives the stored failure and the fixed code removes it, from the same start and the same finite difference. mulmid.py: exit 0 (series 2.67e-9, poly 2.67e-9, loop 0 of the relative radius), --mutate=shift exit 1, --mutate=enclose exit 1.
Full run i360s5-boxfix started 09:14:54 UTC; at 09:24 the ray leg is at step 100 (585 s). Expected end about 18:00 UTC (8.8 h, range 16:30 to 23:30).

10:23 UTC check of the full run: ray step 600 (t 0.103668, h 2.23e-04) at 4064 s; the stored order-22 run had the same t, h and radii (state 1.30e-17, V0 8.29e-16, W 8.15e-12) at 4646 s. So the fixed run is on the same path; the end estimate stays 8.8 h (about 18:00 UTC), the pace so far points to 15:30 to 18:00.

Scored 15:25 UTC 25 Dec, the full order-22 rerun with the fixed code (unit i360s5-boxfix, 09:14:54 to 15:19:04 UTC, box 21839 s; orders [28,22], steps [2336, 999, 117], mutate []): all five rc as forecast (box 0, d2check 0, d2check --mutate=fd 1, selftest 0, sets check 0).
- constants within 2% of the stored ones: HIT (q radius 2.280e-22 equal, V radius 4.314e+03 equal, W radius 1.192e+26 against 1.205e+26 = 1.1%; same as the j22 box); centre c within 1e-40: HIT (6e-62); V within 1e-20: HIT (5e-27).
- d2check exit 0: HIT; worst midpoint ratio 1.39e-4 (within a factor 3 of 1.3e-4: HIT); 0 of 126 over 1: HIT; the four entries 1.39e-4, 1.12e-4, 9.66e-5, 9.26e-5; --mutate=fd exit 1: HIT; selftest exit 0: HIT; sets check PASS with its five mutations failing: HIT.
- time: forecast 8.8 h (7 to 14 h): MISSED, 6.07 h box + 4 min checks (the machine was lighter than for the 24924 s run, and the ray leg ran 12% faster at equal steps).
- W05 end gap against the finite difference from the new run's own arc end: not measured (no arc-end checkpoint kept); the d2check ratio and the real-leg tests above stand in for it.
New file sha256 prefix fa0fe2d860fbfb7c.
