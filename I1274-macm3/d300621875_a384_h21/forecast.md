# Forecast, written before the run (t5, 2026-12-22 20:00 UTC)

| item | forecast | range | basis |
|---|---|---|---|
| plain and stored checks, max abs F | 2e-27 | 1e-27 to 1e-14 | the state's own 1.56e-27; rii reads 1 to 14 times the walk's value |
| control | 1e-4 | 1e-5 to 1e-3 | W142: 5.7e-5 |
| gamma | 0.103409979725 | +- 1.07e-7 | `hp/gamma_cut_refit.py frontier`, main ac08fd75, before any reading at this D |
| gamma(M' 384) - gamma(M' 320) | -3e-10 | -3e-9 to -5e-11 | D 3.00771875: -5.4e-11, where M' 256 to 320 gave -1.4e-9; at D 3.00696875 the latter was -3.2e-9 |
| lambda | 9.6702466 | 9.6702365 to 9.6702566 | 1/gamma |
| iterations to tol 1e-15 | 4 | 3 to 6 | W142: 4 |
| wall time | 20 h | 16 to 26 h | W142's 41,219 s times (384/320)^3 |
| maximum resident set | 4.1 GB | 3 to 6 GB | W142: 2.8 GB footprint times (384/320)^2 |

The three grids at this D: M' 256 on dh170 (`I1274-dh170/d300621875_a256_h21`), 320 on dh370 (`I1274-dh370/d300621875_a320_h21`) and 384 here. None has a reading yet. The error bar of
gamma at D 3.00621875 is the change from 320 to 384 if |320 to 384| is below half of |256 to 320|; otherwise the change from 256 to 320, and the grid is not converging as at D 3.00771875.

## Scored (2026-12-23 19:52 UTC, from run.log)

| item | result | verdict |
|---|---|---|
| plain and stored checks, max abs F | 1.66e-27, 1.65e-27 | inside |
| control | 1.4e-5 | inside |
| gamma | 0.103409977916405 (-1.8e-9 from the forecast) | inside, 1.7% of the half range |
| gamma(M' 384) - gamma(M' 320) | -3.88e-10 | inside |
| lambda | 9.6702467223 | inside |
| iterations to tol 1e-15 | 4 | inside |
| wall time | 23.7 h (85,462 s) | inside |

|320 to 384| = 3.9e-10 is below half of |256 to 320| = 6.4e-9, so the error bar of gamma at D 3.00621875 is 3.9e-10. The Newton step before the eigenvalue raised max abs F from 1.65e-27 to 2.11e-27: the state was already at its floor.
