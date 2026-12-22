# Forecast, written before the run (t5, 2026-12-22 03:08 UTC)

| item | forecast | range | basis |
|---|---|---|---|
| plain and stored checks, max abs F | 1e-27 | 1e-28 to 1e-14 | W102 at M' 256: 4.04e-28 on both |
| control | 1e-4 | 1e-5 to 1e-3 | W102 at M' 256: 1.51e-4 |
| lambda | 9.49523 | 9.4945 to 9.4960 | README's four extrapolations, spread 2.8e-5, and W124's 7e-5 miss, widened |
| iterations to tol 1e-15 | 5 | 3 to 6 | W102 at M' 256 took 5 |
| wall time | 4.1 h | 3.5 to 6 h | W102 at M' 256: 15978 s with two Newton steps, here one |
| maximum resident set | 2.2 GB | 1.5 to 4 GB | W102 at M' 256: 2.19 GB |
