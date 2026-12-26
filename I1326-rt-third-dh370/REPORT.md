
## Where the 1e-6 at D 10 comes from (2026-12-26 05:20 UTC, dh370, 1 thread, load ~24)
| conversion of D 10 series state | map matching | harmonics kept | |F| at M 96 (kc 400, ks 1100) |
|---|---|---|---|
| series_to_grid --M=96 | 2.0e-08 | 13 | 9.9e-7 (M 48: 9.5e-7) |
| series_to_grid --M=128 | 2.2e-10 | 16 | 4.4e-8 (M 48: 3.9e-8) |
Cause: the M 96 grid truncates real harmonics. Orders kc/ks, --kt and --plan_tol change |F| by nothing (9.45e-7 at M 48 in all five tries), so the rest is in the state. Worst entries at M 128: blocks 2-4, columns 4-5 (4e-8).
D 12.5263 at M 32: f64 Jacobian 569 s, Newton refused at |F| 4.2e-7 (constraint 5e-10); the M 48 state has |F| 2.7e-9.

## |F| by block after the M 128 conversion (M 96 maps, kc 400, ks 1100)
| D | max\|F\| | worst entries |
|---|---|---|
| 12.5263 | 2.5e-9 | block 6, columns 4-5 (2.5e-9); blocks 3-5 about 1.1e-9 to 1.7e-9 |
| 10 | 4.4e-8 | blocks 2-4, columns 4-5 |
| 9.4 | 8.5e-7 | block 6, columns 4-5 (8.5e-7); blocks 1-5 3e-7 to 4.5e-7 |
Same columns at every D, growing as D falls: x17.6 from 12.5263 to 10 (2.5 units of D), x19 from 10 to 9.4 (0.6 units), so the drop is steeper below D 10. series_to_grid's lapse() solves E by Chebyshev collocation in v up to top 0.97; the nodes' p, m values still come from power series in v (`at()`), so the cone effect t5 names can enter there at D 9.4. Not tested.

## rt_walk_compare.py (commit 02d93315a)
| command | exit | decisive line |
|---|---|---|
| lowB/walk.csv (solution 2) --solution=2 | 0 | worst polynomial difference 3.50e-04 (at the M 64 to 96 change); 0 entries above their bar |
| same, --mutate=shift | 1 | 2 entries above their bar, worst 5.39e-03 |
| walk_series_test.csv (series rows of solution 3 plus 1.5e-8), --order=3 | 0 | a: five points within 1.5e-08 of the series; 0 above |
| same, --mutate=shift | 1 | a D 10.7: +3.70e-03 ABOVE 1e-06; 4 entries above |
Test (a) used a synthetic walk made from the series rows, since solution 2 has no series rows in points_series_low.csv. A real solution 3 walk is untested.
