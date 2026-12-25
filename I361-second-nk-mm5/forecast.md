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
