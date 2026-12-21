# Forecast, written before the run (t5, 2026-12-21)

| item | forecast | range | basis |
|---|---|---|---|
| plain and stored checks, max abs F | 1e-26 | 1e-28 to 1e-14 | the solve's record, 9.12e-27 |
| control | 1e-4 | 1e-5 to 1e-3 | W102's controls: 1.51e-4 (M' 256), 2.25e-5 (M' 320) |
| lambda(384) - lambda(320) | +7.5e-10 | 1e-11 to 3e-8 in size | lambda(320) - lambda(256) = +1.297e-7 times Delta's rate 0.0058 |
| rate |gamma(384) - gamma(320)| / |gamma(320) - gamma(256)| | 0.006 | 0.0005 to 0.2 | Delta's rate on this node set |
| iterations to tol 1e-15 | 4 | 3 to 6 | sigma within 3e-5 of lambda; W102 at M' 320 took 5 from 1.2e-3 away |
| wall time | 4.5 h | 3 to 7 h | W102 at M' 320 took 2.5 h on win2; the factor grows about as (384/320)^3 |
