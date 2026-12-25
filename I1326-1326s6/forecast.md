# Forecasts (times UTC, date -u)

## 2026-12-25 16:37 before the first run: solution 6 over D
Delta from a polynomial fit in 1/(D-2) (fc.py: grid D 46 to 74 and the series rows above 74). The +- is the spread of
degrees 5 to 7 and the series' own 1e-3, a guess and no bound.

| D | 45 | 47 | 54 | 58 | 63 | 68 | 74 | 82 | 92 | 105 | 120 | 140 | 170 | 200 |
|---|----|----|----|----|----|----|----|----|----|-----|-----|-----|-----|-----|
| Delta | 1.9488 | 1.9141 | 1.8139 | 1.7680 | 1.7193 | 1.6779 | 1.6360 | 1.590 | 1.544 | 1.497 | 1.456 | 1.415 | 1.372 | 1.341 |

| D | 250 | 300 | 360 | 519 | 747 | 1000 | 1291 | 2000 | 8000 | 100000 |
|---|-----|-----|-----|-----|-----|------|------|------|------|--------|
| Delta | 1.307 | 1.284 | 1.265 | 1.236 | 1.216 | 1.204 | 1.196 | 1.187 | 1.174 | 1.170 |

Time (guess): an M 32 point from a good predictor 10 min on 1 thread, a 48-point check 30 min on 2 threads.
Points needed: M 48 (or 64) below D 100, M 32 above with a 48-point check. 

Pilot (two points): P1 = D 82 on M 32 from D 63, 68, 74. P2 = D 74 on M 48 from the M 32 state; its value is known to
7e-8 from the march (1.6359223). Forecast P1: 1.5897 +- 1e-4, 10 min. P2: 1.6359223 +- 1e-6, 40 min.

## Added 2026-12-25 18:33 UTC

- walk down at 32 points, D 68 63 58 54 50 47 45 40 35, 1 thread: about 35 min a point, so D 45 by 23:30. Delta at 32 points within
  2e-3 of the 48-point values (1.6779, 1.7193 at D 68, 63; about 1.869 at D 50; 1.933 at D 46).
- 48 points at D 74 from the 32-point state: Delta 1.6359223 +- 1e-6 (the march's extrapolation).
