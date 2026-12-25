# forecast.md (360close, dh610)

## step 5, before any run (M = 1, 3, 5, 7 against the Theorem A(M) enclosures, in ball arithmetic)
- Each second-program centre, with its radius rmin (<= 5e-18 per component), lies inside the enclosure of Theorem A(M)
  in every component (A, omega/omega_inf, B, C): 4 of 4 M. The enclosures are 1e-14 to 1e-15 wide, the centre is
  deep inside. Risk: M = 3 (the stored A_M.md enclosure is 2e-12 wide, still contains it) and the unit of B, C
  in the program (sign of B). If the sign convention of B is wrong the comparison fails at B3 only.
- Mutations: --mutate=shift (omega + 1e-9) fails at every M; --mutate=sign (B -> -B) fails at M >= 3; --mutate=swap
  (B <-> C) fails at M >= 3.

## M = 9 selection rule against the new way (same script)
- newton_p3_320.json p_out against the second program's centre: all 10 components agree to 1e-16 (the Newton
  iterate's own error is below the program's rmax 3.5e-10 by far); ten of ten inside centre +- rmax.
- Planted zero: second_zero_by_M.csv's M = 9 row (a different zero) and omega + 1e-9 fail in at least the A, omega
  components.
- Rerun of nk_cut_second.py at M = 9 on dh610 (centre from scratch is not needed, verify from stored centre): under
  2 min, under 2 GB; the table for M = 1..9 under 10 min with 3 procs competing with load ~25.

## 2026-12-25 01:25 UTC, before the first-program run at M = 9 (nk_point.py --cut=9, J 60, Jc 130, rho 41/1024)
- conv.py zero then nk_point: closes (exit 0) with Z 0.724 (trunc_cut.csv), Delta 1.64389466342629385 within 1e-20 of the
  stored row; whole run under 30 min on loaded dh610 (load 26) and under 2 GB. If Z differs from 0.724 in the
  third digit the build or the code at e59cdb719 differs from the stored run.

## 2026-12-25 01:45 UTC, scoring of the earlier forecasts
- second program M = 1..9 on dh610: 67 s, 0.48 GB (forecast under 2 min, under 2 GB: hit). CSV rows equal the stored
  rows in every column including the program's sha256. Centres of M = 5, 7 are byte-equal to macm3's, M = 1, 3, 9 differ
  in the last bits (float Newton).
- step 5, old boxes: the centre lies inside the printed enclosure of x* at every datum for M = 1, 3, 5 and 7, and its
  ball (r_min) does not at M = 7 B5, B7, C7: the printed endpoints are 1e-17 to 1e-18 wide, r_min is 2e-18 (miss: I
  forecast 4 of 4 M with balls). Cause: width of the typed endpoints, not a disagreement.
- the chart test of the box of uniqueness: the centre point sits at 1.4e-12 (M 5) and 1.4e-6 (M 7) of X_c's inner
  half-width, so the centre point is inside X_c; its ball (r_min) is 5e8 and 2e15 times too wide.

## 2026-12-25 01:46 UTC, before the run of the second program at M = 5, 7, 9 with block powers 100 (window 160)
- Y0 and r_min fall by about 0.4 decades per added power (M = 1: 4e-26 at 60 powers). At 100 powers: r_min(M=5) about 1e-33,
  r_min(M=7) about 1e-32, both within a factor 1e3 of those numbers; Z unchanged (0.65-0.67); under 5 min and 2 GB each.
- If r_min(M=7) < 1e-33 and r_min(M=5) < 1e-27, the whole ball lies in X_c at M = 5 and 7 and the identification
  with Theorem A(M)'s zero closes for M = 1..7. If not, the number is what is missing.

## 2026-12-25 01:50 UTC, scoring of the first-program run at M = 9 with the block of A_all_truncation.md section 9's recipe
- Recipe `nk_point.py START inf 60 <M-4> ...` (block M_b = 5 at M = 9) DOES NOT CLOSE (exit 1): Z = 3503 (column at j 15,
  mu 7 outside the block). Forecast "closes, Z 0.724" missed. trunc_cut.csv says block_M = 9 for its M = 9 row, so the
  recipe line is not what made the row. Rerun with M_b = 9; forecast: closes, Z 0.724, Delta equal to the row's, under 10 min.

## 2026-12-25 01:30 UTC, first program at M = 9, run 3 with the flags of the stored log (I361-cutrev-sprite/tablelogs/M9.log)
- Run 2 (block M_b 9, M2 20, goal 1e-20) closed, Z 0.7240, but radius 5.4e-16 against 1.3e-22 of the stored log: it stopped
  at the first centre under the goal. The note's recipe (M_b = M-4, M2 = 2M+2, goal 1e-20) is not what the stored log ran.
- Run 3 with --M2=9 --goal=1e-30 --dN=70 and M_b 9: forecast closes, Z 0.7240, Delta 1.643894663426293851867 +/- 2.1e-22, bits equal
  to the stored log, about 2 min, 0.15 GB.

## 2026-12-25 01:33 UTC, scoring of the block-100 run and forecast for block 130
- Block 100 (window 160), M = 1..9: 3.0 min, 0.94 GB (forecast under 5 min, 2 GB: hit). r_min 7.1e-31 (M 5), 8.9e-31 (M 7),
  8.4e-31 (M 9), against my forecast 1e-33 and 1e-32 (miss by 3 decades: 0.32 decades per power, not 0.4 by memory of
  60 powers). Z 0.366-0.375, down from 0.65-0.67 (forecast unchanged: miss; the larger block lowers Z).
  Result: the whole ball lies in the box of uniqueness at M = 1, 3, 5 (inner ratio 1.5e-15, 7e-4); at M = 7 it is 893 times
  too wide (inner half-widths 1e-30, 1e-32, 1e-33; ball radius 8.9e-31 times (1 + |C|)).
- Block 130 (window 200) at M = 7 only: r_min about 8.9e-31 * 10^(-0.32*30) = 2e-40; forecast 1e-41 to 1e-39, under 10 min, under 3 GB.
  If so the ball fits X_c at M = 7 (needs r_min(1+|C|) below 1e-33) and step 5 closes at M = 1, 3, 5, 7.

## (clock 01:40 UTC) block 130, M = 7: r_min 7.5e-31, Y0 5.3e-31, Z 0.28: forecast 1e-39..1e-41 missed (floor, not 0.32 decades per power)
- The three polish steps print |F| 2.6e-21 -> 4e-31 before the last step; Y0 sits at the 4e-31 level at J 100 and 130 alike, so the
  centre's polish may be what sets the floor. Scratch run (outside the repo, program and its sha256 unchanged): 3 more polish
  steps on the block-130 centre at M = 7, then verify. Forecast: |F| 1e-41 after them, r_min 1e-39 (floor 2^-128 = 2.9e-39), Z unchanged.

## (clock 01:48 UTC) scratch run: grid 2^-160 instead of 2^-128, M = 7, block 130 (window 200)
- Cause of the floor found: Y0 = sum of weights (up to 3.1e6) times the block residuals, which sit at 1e-38 = the grid 2^-128; the rows beyond
  the block add only 4e-43; 3 more polish steps change nothing (|F| 5.7e-36 each time). Y0 = 3.3e-31 (Y rows) + 2.0e-31 (c rows).
- Forecast: with S = 160 Y0 falls by 2^-32 = 2.3e-10 to 1.2e-40, r_min about 1.8e-40 (series terms to power 130 are 1e-43), Z 0.28, under 3 min.
  Then r_min (1 + |C|) < 1e-33 and the ball lies in X_c at M = 7. The change is the constant S (a module global), in a scratch
  driver; the program file and its sha256 are unchanged, and this configuration is not the one the stored table ran.

## (typed 01:55; the clock read about 01:35) scoring of the S = 160 run
- Hit: r_min 1.41e-40 (forecast 1.8e-40), Y0 9.7e-41 (1.2e-40), Z 0.2814, 52 s, 0.96 GB. Probe passes. The ball of M = 7 lies in X_c
  (inner ratio 1.4e-7; the centre alone 2.4e-16); with block 100 at S = 128 the balls of M = 1, 3, 5 lie in their sets (ratios 1.5e-15, 7e-4 and 0 for M 1).
- Note: the headers above of 01:30 to 01:46 were typed before the clock was read; the clock read 01:20 to 01:30 when they were written.

## (typed 01:57; the clock read about 01:36) M = 9 at block 130, window 200, grid 2^-160
- Forecast: closes, Z 0.28-0.30, r_min about 2e-40 (3e-40 at most), under 6 min, under 2 GB; Delta in [1.643894663426293851867 +/- 2.1e-22]
  of the first program (the second program's Delta radius about 1e-40, so the first's interval contains it).

## (typed 02:05; the clock read about 01:42) M = 1, 3, 5 at block 130 and grid 2^-160 (so the table has one setting for M = 1..9)
- Forecast: all close, r_min 1.3e-40 to 1.6e-40 (the grid sets it), Z 0.28 to 0.30 for M 3, 5 and lower for M = 1 (0.2), under 6 min in all, under 1.5 GB.

## Score (clock 01:45 UTC, read with date -u)
- M = 9 at block 130, window 200, 2^-160: closes, Z 0.2831 (forecast 0.28-0.30 hit), r_min 1.50e-40 (forecast about 2e-40 hit), 93 s and 1.38 GB (under limits).
  Delta_2 = 1.64389466342629385186715553642 +/- 3.4e-30 inside the first program's 1.643894663426293851867 +/- 2.12e-22 (hit).
- M = 1, 3, 5: close, r_min 3.2e-40, 1.06e-40, 1.26e-40 (forecast 1.3 to 1.6e-40: M = 1 and 3 outside, by a factor 2.4 and 0.8); Z 0.191, 0.266, 0.277 (hit).
