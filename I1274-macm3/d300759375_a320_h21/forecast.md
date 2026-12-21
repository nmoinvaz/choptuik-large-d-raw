# Forecast, written before the run (t5, 2026-12-21)

| item | forecast | range | basis |
|---|---|---|---|
| plain and stored checks, max abs F | 4e-27 | 1e-28 to 1e-14 | the walk's solve, 4.43e-27 |
| control | 1e-4 | 1e-5 to 1e-3 | W102's controls: 1.51e-4 (M' 256, macm3), 2.25e-5 (M' 320, win2) |
| lambda | 9.3605 | 9.3590 to 9.3615 | the quadratic and the straight line of README, widened |
| iterations to tol 1e-15 | 5 | 3 to 6 | W102 at M' 256 took 5 |
| wall time | 8.5 h | 6 to 12 h | W102 at M' 256 took 4.4 h on macm3; the factor grows about as (320/256)^3 |
| peak memory | 3.4 GB | 2.5 to 5 GB | W102 at M' 256 peaked at 2.2 GB; storage grows as (320/256)^2 |
