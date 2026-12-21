# Forecast, written before the run (t5, 2026-12-21)

| item | forecast | range | basis |
|---|---|---|---|
| plain and stored checks, max abs F | 3e-27 | 1e-28 to 1e-14 | the seed's own solve, 2.75e-27 (F763) |
| control | 1e-4 | 1e-5 to 1e-3 | macm3's M' 256 control at this point, 1.51e-4 |
| lambda | 9.3340 | 9.3320 to 9.3360 | the fits' spread, doubled (as macm3's forecast) |
| lambda(M' 320) - lambda(M' 256) | about 1e-7 relative | 1e-9 to 1e-6 | Delta's M' change here is 2.0e-9 relative (F765); gamma's at W56, uniform M 320 to 384, was 2.0e-5 relative |
| iterations to tol 1e-15 | 5 | 3 to 6 | macm3's forecast |
| wall time | 3 h | 2 to 5 h | W61 at M 320 on win2 took 4.9 h at 10 threads beside D 100000; 16 threads alone |
