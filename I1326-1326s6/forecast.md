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

## Scores, 2026-12-25 20:59 UTC

- P1 (D 82, 32 points): Delta 1.5897371 against 1.5897 +- 1e-4, hit. Time about 17 min against 10, miss.
- P2 (D 74, 48 points): Delta 1.6359223235 against 1.6359223 +- 1e-6, hit. Time over 4 h of attempts against 40 min, a large miss;
  the solve that worked took 6890 s from a start extrapolated from the march states.
- Down walk: D 68 to 54 took 1900 to 2500 s a point against 35 min, hit. Delta within 2e-3 of the 48-point values, hit.

## Added 2026-12-25 20:59 UTC

- D 63 with the last node 0.8 added: Delta moves by less than 1e-7 from 1.7192818723319; 1 h at 1 thread.
- D 120 on 48 points: Delta within 5e-5 of the 32-point 1.4557179; 2 to 3 h at 2 threads.

Scores (01:45 UTC 26 Dec):
- D 63 node 0.8: not scored as forecast. The first step left Delta unchanged, then the solve could not form ds/dt (gain 2e33).
- D 120 on 48 points: Delta 1.4557170125, 8.9e-7 from the 32-point value, hit. Time about 3 h, at the top of the range.
- Grid rows below D 58: forecast "64 points soon". Not run. 48-point comparisons there differ by 1.2e-3 to 1.3e-3.

Scores at the end (03:27 UTC 26 Dec):
- The grid rows: forecast and errors assumed 32 points good to about their 48-point differences. Against the center series,
  D 40 is off by 6.0e-3 where the rows' own checks said 1.3e-3, and D 92 by 1.0e-5 where they said 8.9e-7. A miss.
- The batches with 11 free harmonics, the re-tie solves and the series checks ran without a written forecast.
