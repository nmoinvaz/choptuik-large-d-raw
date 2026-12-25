# Forecasts, scored after each run (times from date -u)

## F1, written 2026-12-25 00:19: centre at rho 1/48
rescale_centre_361.py, then second_361_run.py centre --blk=90,41,40 --steps=3 (n = 7554), mm5, load about 60.
Forecast: 10 to 25 min wall, 5 to 6 GB peak, block |F| below 1e-20 after three steps (dh370 p15/cen_c2.log).
Score (centre48.log): 147 s wall (forecast 10 to 25 min, 4 to 10 times too long), 5.26 GB max RSS and 7.24 GB peak
footprint (forecast 5 to 6 GB: low on the footprint), block |F| 1.120e-22 (as forecast).

## F2, written 2026-12-25 01:05: the block in double-double at rho 1/48, kappa (5,4,16)
Before the n = 5734 result is read.  Measured so far (mm5 under load average 33 to 42, 4 Accelerate threads): n = 1334 passes with
rounding part 1.1e-7, leave 1.2158; n = 3844 (the two-split code) passed with rounding part 1.0e-4, block 0.644891.

| n | rounding part | block class | wall of the block command | peak RSS |
|---:|---:|---:|---:|---:|
| 3844 | 1e-6 | 0.6449 | 2 to 4 min | 3 to 4 GB |
| 5734 | 3e-6 | 0.438 (second_nk note, section 5 leave) | 3 to 8 min | 4 to 6 GB |
| 16465 | 5e-5, at most 1e-3 | 0.3953 (section 4 leave) | 25 to 60 min | 18 to 26 GB |

## F3, written 2026-12-25 01:16: the first solution at its certificate's setting (section 9)
conv.py state (Delta 1.64389374512537) -> start_first.csv -> nk_second.py centre -> verify, rho 5/128, block (60,51,50)
(n = 6284), kappa 4,4,16, Jw 120, Mw 600.  Forecast: without --dd Z 0.7243, block 0.5987, |A| 3.119e6 as recorded; with
--dd the same window and far classes, block class at most 0.5987, rounding part below 1e-6, exit 0.  Wall 3 min (float64)
and 8 min (--dd), peak RSS under 7 GB.

F3 scored 2026-12-25 01:26 (first_f64.json, first_dd.json): Z 0.724332, block 0.598720, |A| 3.119e6 on both
paths, rounding part 1.55e-10, both exit 0; wall 130 s and 324 s; max RSS 6.55 GB and 5.25 GB.  As forecast.  Y0 4.379e-15,
not section 9's 4.031e-15 (another start file).

F2 scored 2026-12-25 01:54 (block_3844.json, block_5734.json): 3844 rounding 7.80e-7, block 0.644886, 135 s,
max RSS 3.32 GB; 5734 rounding 1.16e-6, block 0.437732, 236 s, max RSS 4.56 GB, footprint 6.17 GB.  Rounding, classes and
time as forecast.

## Memory with the chunks cut as at n = 16465 (memfoot.py, memfull.py)
malloc's large cache keeps freed arrays dirty.  memfull_*.log (cache on): footprint 3.33 GB at 3844, 5.86 GB at 5734.
memfoot_nocache_*.log (MallocLargeCache=0): footprint 1.78 and 2.93 GB, peak 8.01 and 8.10 n^2 doubles above 0.83 and
0.80 GB, in DF's assembly; the solve 7.22, the residual 6.9.  window_1334.log (full Jw 130, Mw 1000): 1.41 GB max RSS.

## F4, written 2026-12-25 01:54: the full block, verify --dd --probe at (100,81,80), n = 16465
MallocLargeCache=0, 4 threads, nice 10.  Peak footprint 19 GB (8.1 x 2.17 GB + 0.8 GB), ask for 22 GB.  Wall 3 h
(2 to 5 h at a load of 35 to 40: the 5734 block took 430 s, times (16465/5734)^3 = 23.7, plus windows).
Result: block 0.3953, win_Y 0.7356, win_c 0.6237, farj 0.3867/0.2656, farm 0.4506/0.5430, Z 0.7356, rounding part below
1e-3, closes.

## F5, written 2026-12-25 02:17: the full block on t5's slot, verify --dd --probe=8 at (100,81,80), n = 16465
Centre centre48_full2.json: centre48_ns.json polished on the whole stored box (polish_all.py, 6 + 20 steps, block |F| 1.3e-35).
F4 had no line for Y0. With centre48_ns.json the small block (30,21,20) gives Y0 1.5e-15 against a largest usable Y0 of 1.2e-19
(y0_1334.log: |A| 1.19e14, Z2 1.41e17), so the radii polynomial would have failed. The polished centre gives 1.9e-23 there.

| quantity | forecast |
|---|---|
| leave | 0.3953 |
| block class | 0.395 |
| Z (win_Y, the largest) | 0.7356 |
| rounding part (bar 0.01) | 3e-6 to 1e-5 |
| Y0 | 1e-23 to 1e-21 |
| radius (rmin) | 1e-22 to 1e-20 |
| rmax | 1.5e-18 to 2e-18 |
| Delta | 1.496022781007737, radius below 1e-20 |
| wall | 3 h (2.5 to 5 h) |
| peak footprint | 18.5 GB (limit 22) |
| verdict | closes |

Rounding law: 1.078e-7, 7.80e-7, 1.163e-6 at n = 1334, 3844, 5734. From 5734 on: exponent 1 gives 3.3e-6, 1.87 (the first pair's) 8.4e-6.
Time law: 430 s at n = 5734 (MallocLargeCache=0, load 34 to 44) times (16465/5734)^3 = 10200 s.

## F6, the join, written 2026-12-25 02:32 UTC (t5: run only if r beats 1.8e-18 by a factor 2 or more)
Probe (ag_probe2.py, centre_36_big.json, 1 thread, 0.35-0.7 GB, 8-13 s a point): AG.e stays near 6e-28 for any dN, dL at 128 bits
(ag_probe2.log, ag_probe3.log); at 160 and 192 bits it is 1.7e-31 (ag_probe4.log). Outside defect 3.47e-20, of it |mu| > 121 3.3e-20
(ag_probe5.log). Centres apart (d_probe.py, rho 1/48): |Y| 7.1e-26, |omega| 3.2e-27.
Run: nk_point.py unchanged, its fields at 160 bits (nk_fixed.P), the same centre and cuts as run36c (Jc 130, Mc 121, dN 80, dL 130, M2 161).
Forecast: R 3.5e-20 to 5.5e-20, printed r = 2R/(1-Z) 2.0e-19 to 3.2e-19, Z 0.6519, C 1.2e13, CLOSES; 45 min, 7.5 GB, 4 threads.
Gate: r is 5.6 to 9 times under 1.8e-18. Join test d + r <= r_original (nk_second's radius in |Y| + |omega|, about rmax/4.1 =
3.6e-19 to 4.8e-19): margin 1.1 to 2.4. If it is under 1.2, a centre step with Mc 131 would cut R to about 2e-20.

## F6 scored and F7 (join, second try), 02:42 UTC

F6 was wrong on the limit, not yet on r: the radius of nk_second in |Y| + |omega| is rmax/11.07 (second_361_run.py's
original_norm on centre48_full2.json; a float64 evaluation of the same formula gives the same factor), not rmax/4.1.
The 4.4e-19 used here was an estimate. With rmax 1.778e-18 the limit on nk_point's r is 1.63e-19, and F6's r
(2.0e-19..3.2e-19) would not join. F6 was not run.

Probe (ag_probe6.log, 160 bits): AG.e 1.734e-31 at dN 80, 2.045e-37 at dN 120.  out = 3.472e-20 is nearly all
|mu| > 121.

F7: nk_point.py at 160 bits, centre step --Jc=130 --Mc=131 --dN=120 --dL=130 (20 min, 2 GB), then the closing with the
same cuts (50-70 min, at most 10 GB), then --mutate=shift.  Forecast: R 0.35e-20..1.6e-20, printed r 2e-20..9e-20,
margin 1.8..8 under 1.63e-19 (central 3).  If rmax is 1e-18 the limit is 9.2e-20.

## F5 scored and F8, written 2026-12-25 03:10
F5 run 1 (full_run1.log): block 0.395322 (forecast 0.395), rounding part 2.46e-6 (3e-6 to 1e-5), Z 0.6345 (0.7356, win_Y),
Y0 1.858e-23, |A| 7.53e13, peak 16.38 GB (18.5), 47 min (3 h).  The radii polynomial held in verdict() and the run then
crashed in verify's radius search, whose grid stops near 1e-16.
F8: the same run with A and Al read back from keep_full: the same classes, rmax 1.5e-18 to 2.5e-18, 20 to 35 min, 16.4 GB.

## F7 and F8 scored, and F9, written 2026-12-25 05:24 UTC
F7 (join_run.log, join_b_closing.log): centre step 174 s (20 min), closing 52 min and 8.34 GB (50-70 min, 10 GB), R 2.25e-21
(0.35e-20..1.6e-20), printed r 1.3e-20 (2e-20..9e-20), margin 26.3 (1.8..8).  Right verdict, both numbers better than the range.
F8 (full_run2.log): the same classes (right); rmax 3.98e-18 (1.5e-18..2.5e-18); 73 min (20..35); peak 15.35 GB (16.4).
The probe failed, which no forecast allowed for.
F9: the run of 05:11 (direct-sum probe, A read back): classes and Y0 as full_run2, probe worst 0.998, exit 0, ends
06:25..06:45, peak 15.4 GB.

## F9 scored, 06:20 UTC
full.log, full.json: the classes and Y0 of full_run2, probe worst 0.9979 (0.998), exit 0, ended 06:18:28 (06:25..06:45),
peak 15.34 GB (15.4).

## F10, rechecks on the final code (run_final.sh), written 06:22 UTC
25 min (20..40), under 6 GB.  The documented polish (26 steps from centre48_ns.json) ends at block |F| below 1e-30 and its
small block gives Y0 1.8e-23..2e-23 with probe passing; pbound and prow fail the probe there; the first solution on --dd
exits 0 with Z 0.724332; the float64 path is byte for byte the base commit's.

## F10 scored, 06:45 UTC
run_final.log: 20 min (25, 20..40).  Polish to block |F| 1.3e-32 (below 1e-30); small block Y0 1.8845e-23 (1.8e-23..2e-23),
probe 1.0000 passes; pbound 1.0101 and prow 4.93 fail it; first solution --dd exit 0, Z 0.724332; float64 path cmp 0.
All as forecast.
