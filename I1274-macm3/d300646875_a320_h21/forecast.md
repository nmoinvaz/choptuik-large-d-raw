# Forecast, written before the run (t5, 2026-12-22 08:30 UTC)

| item | forecast | range | basis |
|---|---|---|---|
| plain and stored checks, max abs F | 1.2e-27 | 1e-28 to 1e-14 | the walk's own 1.17e-27 |
| control | 1e-4 | 1e-5 to 1e-3 | W126: 2.25e-4, W124: 3.9e-5 |
| gamma | 0.104057467362 | +- 6.94e-8 | `hp/gamma_cut_refit.py frontier` at main-repository commit b09ee141, 08:14 UTC, half range over 24 fit choices |
| lambda | 9.6100744 | +- 6.4e-6 | 1/gamma; four extrapolations 9.61004 to 9.61007 |
| iterations to tol 1e-15 | 4 | 3 to 6 | W124: 4 |
| wall time | 11.5 h | 10 to 14 h | W124: 12.7 h with two Newton steps |
| maximum resident set | 3 GB | 2 to 5 GB | W124: 2.7 GB footprint |
