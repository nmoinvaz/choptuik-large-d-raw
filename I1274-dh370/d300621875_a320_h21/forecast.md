# Forecast: gamma at D 3.00621875, M' 320 on #1302's stretched grid, 21-node state W150 (written 2026-12-22 14:25 UTC, before any check line)

The prediction of gamma is `hp/gamma_cut_refit.py frontier`'s, committed before this run (branch wip/g142-forecast ac1d7196), from rows with D >= 3.0076.

| quantity | forecast | range | basis |
|---|---|---|---|
| gamma | 0.103409979725 | +-1.07e-7, a spread over fit choices | the 24 fits |
| lam = 1/gamma | 9.6702466 | 9.6702365 to 9.6702566 | the same |
| `stored` check, max abs F | 3.7e-27 | 3e-27 to 5e-26 | the walk's record |
| `control` | 4e-5 | 1e-6 to 1e-2; must be above 1e-10 | W126 3.8e-5 |
| Newton, 1 step | 6,500 s | 5,500 to 9,500 | W126 5589 s on 10 threads |
| factor | 36,000 s | 30,000 to 48,000 | W126 29,920 s on 10 threads |
| iterations to tol 1e-15 | 4 | 3 to 6 | W126 4 |
| max abs M(lam)x / max abs x | 1e-22 | 1e-26 to 1e-15 | W126 7.6e-23 |
| whole run | 12 h | 10 to 16 h | |
| exit code | 0 | P 0.9 | |
