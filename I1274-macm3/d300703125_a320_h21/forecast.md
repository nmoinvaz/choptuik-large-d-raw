# Forecast, written before the run (t5, 2026-12-21)

| item | forecast | range | basis |
|---|---|---|---|
| plain and stored checks, max abs F | 2e-27 | 1e-28 to 1e-14 | W106: the walk's 4.43e-27 read as 2.39e-26 on the stored plan; W124's walk value is 4.20e-28 |
| control | 2e-5 | 1e-6 to 1e-3 | W106 2.36e-5, W102 at M' 320 2.25e-5 |
| lambda | 9.4813 | 9.4805 to 9.4820 | the four fits of README, spread 2.7e-4, widened |
| iterations to tol 1e-15 | 5 | 3 to 6 | W106 took 5 from 4.2e-4 off |
| wall time | 11.7 h | 9 to 14 h | W106 took 42172 s on macm3 (factor 34786 s) |
| peak memory | 3.6 GB | 3.0 to 4.5 GB | W106's maximum resident set, 3.61 GB |
