# Forecasts, #1326 high-D walk (mm5)

## Step 1 (written 2026-12-24 02:34 UTC, before the run)

- Run: ladder_reduce.py walk from third D 100, 120, 140 (kf 13, ks 300) to D 170, 200, 250, --kf=5,7,11, ks 504, deg 2.
- Time: 35-70 min for the three D (about 4 min a stage at 4 threads on a loaded machine).
- Result: |Delta - held row| <= 5e-9 at all three D (bar 1e-7). The mutated run stops with a nonzero exit.
- D 300 (kf 11,13): freeing harmonic 13 moves Delta by about 6e-10 (the neighbors' size), not 3.1e-9.

## Limits at D = infinity (written 2026-12-24 02:42 UTC, before step 2)

Basis: solution 3's full limit sits 1.26e-3 in Delta below its M = 7 zero and 0.14% above it in A. The known limits'
Delta steps are 1.643894, 1.496023, 1.385299 (differences 0.1479, 0.1107), and A runs 2.72, 3.67, 4.365.

| solution | Delta | range | A | range |
|---|---|---|---|---|
| 4 | 1.2962 | 1.2950 to 1.2975 | 4.942 | 4.935 to 4.950 |
| 5 | 1.223 | 1.210 to 1.235 | 5.45 | 5.38 to 5.52 |

- Solution 4: inside the verdict's window of Z2 (5e-3 in Delta, 1% in A), left-out test passes.
- Time: step 2 about 2 h (about 6 to 15 min a D), step 3 about 2.5 h.

## D 300 with harmonics to 11 then 13 free (written 03:09 UTC)
Time 5-20 min if it converges. kf 11 may crawl as at D 250; then it is stopped and reported.
Forecast: Delta moves by 3e-10 to 1e-9 when harmonic 13 is freed (the neighbors' 6e-10, not the table's 3.1e-9).

## Solution 4 without the tail, kf 5,7,9 (written 03:09 UTC)
Time 1.5-3.5 h for the eleven D. kf 7 - kf 5 and kf 9 - kf 7 below 1e-5 at every D and not growing with D.
