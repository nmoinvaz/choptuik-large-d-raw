# Forecasts (written 2026-12-22, before the runs they name)

Scan (25 cells, 1024 and 384 bits): ~6 min. Forecast: K 40-56 fail the ho10 rule at every n_s (z > 3.5; the K 56 timing cell gave 19.5);
K 64-72 pass the held-out rules at n_s -18.2 and perhaps -16/-20; Delta_inf - ladder fails rule (d) at several cells (E = 1.9e-24 is tight);
Delta(3) over passing cells within 1.4 to 2.2. Probability that some cell passes every rule: 40%.

Plants (15 plant x K cells x 5 seeds at 1024 bits): ~8 min. Forecast: sqrt held at every K; exp063 and xlogx fail rule (a) or (e) at K <= 56.
Exponent profiles (12): ~5 min. Forecast: real data prefer beta near 0.6-0.7, not 0.5 (interval excluding 0.5 at J = 2); plants recover 0.5, 0.63.

## Second forecast (04:44 UTC, before the runs of the committed code)
Final pipeline (extended scan 40 cells, final fit, sensitivity, predictions): ~12 min; Delta(3) over good cells will span at least 0.1 (first scan: 2.06 to 2.24) and
exceed Delta at D 3.007 (2.014), i.e. unphysical overshoot beyond the data. Plants (rule e at 4.5): sqrt held 5/5 at every K, exp063 held only from K 56, xlogx from K 48.
Exponent: real J = 4 range D<3.031 best beta stays near 0.3-0.4 with interval touching the edge; narrower ranges prefer beta 0.5-0.7 with wide intervals.

## Third forecast (04:59 UTC): the consolidated runs
final (scan 40 cells, final, retro 4 x 16 cells): ~15 min. Retro: the selected cell's |z| < 3.5 for m = 10, 20; the miss grows roughly 2x per 4 steps of D;
|miss| below the spread over cells in most rows. Plants and exponent: ~10 min each, as before except the extended grid.

## Scores (written 05:06 UTC, after all the runs)
First forecast: the scan took 3 minutes, not 6. K 40-56 fail ho10 at every n_s: wrong, K 56 passes at n_s -8 and -10. K 64-72 pass at -18.2: right
(K 64 at z 3.02). Rule (d) fails at several cells: wrong, every cell that holds the rows is within 0.11 E of the ladder fit (the failing K 40-56 cells reach 1550 E). Delta(3) over passing cells 1.4 to
2.2: wrong, -44.1 to 2.32. Some cell passes every rule: right (16 of 40, forecast 40%).
Plants: sqrt held 5/5 at every K: right. exp063 and xlogx fail at K <= 56: wrong, both held at K 56 (xlogx at K 48 in 4 of 5 seeds).
Exponent: real data prefer 0.6-0.7: wrong, at the grid's edge (0.30, then 0.05 once extended). Plants recover 0.5 and 0.63: sqrt yes, 0.63 is 0.74-0.76.
Second forecast: Delta(3) spans at least 0.1 and exceeds the data: right and more. Plants (rule e at 4.5) sqrt 5/5 at every K: right; exp063 from K 56: right; xlogx from K 48: 4/5 at K 48.
Third forecast: retro |z| < 3.5: right (max 1.68); miss doubling: not checked; |miss| below the spread in most rows: right (per-row ratio at most 1.17).
