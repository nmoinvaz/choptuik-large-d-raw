# Forecast: D 3.125, M 384 -> 512, tag lift1231t, written 2026-12-11 19:46 UTC (before the run)
Order: t5, 2026-12-11. Start inputs/lift1231_D3.1250_M384.npz (raw I1231-dh170c/d3.125/states, table err 1.6e-16; 18 nodes from 0.000625). Recipe of r4A with 19 nodes as in D 3.1 M 512: [0.000313, 0.000625, 0.00125, 0.0025, 0.005, 0.01, 0.02, 0.05, 0.1, 0.16, 0.23, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95], ks 600, two passes. Cap 8 h (run_point limit 28800 s).
Probe of the resampled start (desk/block_content_D3.125_M512_start_kc{100,200}.txt): |F| 2.74e-10, largest block 4, block 0 4.4e-11; tail_c 4.6e-41 at kc 100, 4.1e-79 at kc 200. Rule tail_c <= 1e-30: kc 100.
Precedent D 3.1 M 512 (out/lift_D3.1_M512*_points.jsonl): pass 1 alone 3515 s, peak RSS 3.78 GB; start-plan row 4911 s, 5.67 GB; two-pass (tag q): 20803 s, peak 8.19 GB, call 2 of pass 2 12917 s on a dd4 Jacobian retry. Free memory before launch: 25.8 GB total, about 87% free, 26 GB disk free.
Forecasts:
- Pilot (call 1: lam >= 1/2, |F| down 100x): pass 80%. |F| after call 1: 1e-19 (1e-23..1e-13).
- Call 1 time 3000 s (2200..4500). Pass 1 two calls (3: 20%).
- Pass 2: one call 45%, two calls 40%, a dd4 retry costs a second Jacobian: 25%.
- Row |F| 1e-27 (1e-29..1e-25); at most 1e-25: 80%.
- Total wall 4.5 h (3..8 h); inside the 8 h cap: 80%. Peak RSS 6 GB (4..9).
- Pivot min 5e-5 (1e-5..5e-4) as D 3.1 M 512 (6.8e-5, 4.7e-5).
- Delta(512) - Delta(384) size 3e-19 (1e-21..1e-16); D 3.1 gave -3.8e-18, D 3.06875 -1.7e-15.
## Status 21:17 UTC (launched 19:46): call 1 running 91 min, forecast 50 (37..75). Lift alive at 540% cpu, RSS 3.3 GB (D 3.1 M 512 pass 1 peak 3.78 GB). Pilot undecided.
## Pilot result (call 1 done 21:26 UTC, 5941 s; checkpoint read 21:29 UTC with block_content, 2 threads)
Call 1: lam 1, |dz| 7.35e-07, dDelta +7.59e-17, piv 7.2e-05..10. |F| 2.74e-10 -> 1.79e-15 (1.5e5 x): PASS. All blocks <= 2.6e-20 (block 0 7.1e-21); the 1.8e-15 is the last element (the Delta row). tail_c 7.0e-43, tail_h 3.9e-108. Forecasts: |F| after call 1 1e-19 (1e-23..1e-13): inside, but the Delta row is a high outlier; call 1 time 3000 s (2200..4500): missed, 5941 s (D 3.1 had 3468 s). Peak RSS so far 3.5 GB.
