# Forecast, written 2026-12-22 15:40 UTC, before any M = 3 run (M = 1 `check` has run: u* = 0.0081, f_sup 16.19, f_true 11.88, ln n_close 17.2)

f = sum_mu x_Phi(flow, sampled-sup forcing and the leading data) / sum_mu actual |Z1_Phi|/u* at the end point, as n0_held f1 (without its certification slack 2.514).
ln n_close = ln(4 eta theta) of the Newton-Kantorovich step, max over the end points asked for.

| u* (Z = u*/cos 0.3) | f forecast (range) | ln n_close forecast (range) | why |
|---|---|---|---|
| 0.0027 | 8 (3 to 30) | 20 (17 to 26) | M = 1's 16 at a fifth of the Stokes distance; M = 3 has 4 harmonics and twice the coupling |
| 0.0081 | 35 (8 to 200) | 23 (18 to 30) | M = 1's 16.2 times a factor 2 for |Phi| over a rotating 4-mode flow |
| 0.0125 | 60 (10 to 400) | 25 (19 to 34) | the actual x_Phi is flat (477) so f grows only through |Phi| and the forcing's sup at the larger Z |
| 0.0276 | 150 (15 to 5000) | 30 (22 to 45) | the growing mu = -3 mode: the actual is 4.8e3 and |Phi| tracks it, but sup forcing is amplified by it |
| 0.030 | 200 (15 to 1e4) | 32 (22 to 50) | the same, 2.6e4 actual |

Closes (finite f and ln n_close below B8's 65): all five rows, forecast probability 0.85 for u* up to 0.0125, 0.6 at 0.0276 and 0.030.
Time: one M = 3 row about 7 min (forward 90 s, 10 sweeps of 25 s), five rows in 4 processes about 15 min.
M = 1 f (flow, sup) stays within 2x of 16 at u* = 0.02 and 0.04.

## Scored 2026-12-22 16:30 UTC (all five M = 3 rows and the M = 5 rows run)

| u* | f forecast -> measured (sampled forcing) | ln n_close forecast -> measured | |
|---|---|---|---|
| 0.0027 | 8 (3 to 30) -> 22.2 | 20 (17 to 26) -> 20.7 | in range, f 2.8x above the central value |
| 0.0081 | 35 (8 to 200) -> 31.0 | 23 (18 to 30) -> 21.5 | in range |
| 0.0125 | 60 (10 to 400) -> 51.4 | 25 (19 to 34) -> 22.4 | in range |
| 0.0275 | 150 (15 to 5000) -> 50.8 | 30 (22 to 45) -> 26.6 | in range, f a third of the central value |
| 0.030 | 200 (15 to 1e4) -> 20.7 | 32 (22 to 50) -> 27.9 | in range, near the low end |

Closes at every row: yes (forecast probability 0.85 up to 0.0125 and 0.6 at 0.0275 and 0.030: hit).
M = 1 f at u* = 0.02 and 0.04 within 2x of 16: yes (15.1 and 27.2).
Time: a row took 600 to 700 s in four processes (forecast 7 min a row, 15 min for five rows): about 1.5x over.
Missed: the shape in u*. I expected f to rise with u* to the Stokes limit; it is flat from 0.0125 to 0.0275 (51) and falls to 20.7 at 0.030, where the actual x_Phi jumps 5.4x and the bound only 2.2x.
