# forecast.md, #1326 slope run (written 2026-12-22 21:35 UTC, before any second-zero evaluation)

Known-zero checks are done at M = 3 (omega_1 -23.708935, matches the stored value to 5e-9; one run, 49 s).

## Runs of the second zero (one evaluation of K and J_n each; Newton on the zero is already converged in raw I1272-mac-mp)

| run | forecast time | forecast Delta_1 | basis |
|---|---|---|---|
| M = 3, rho 0.12 | about 1 min | 17.99 +- 0.05 | the double-precision value of the task (17.99 at xi1 0.2 and 0.175) |
| M = 5, rho 0.12 | 3-6 min | 17 +- 1.5 | the four double-precision values (14.4-17.6) scatter; their mean is 16.2 |
| M = 5, rho 0.2 and prec 384 | 5-10 min each | same as rho 0.12 to 6 digits | the jump vanishes at every radius at the zero (one ODE, unique solution), so dx cannot depend on rho |

Radius and precision independence is a prediction, not a check I can excuse: if it fails the integrator, not the physics,
is wrong.

The task's forecast: Delta(1291) = 1.509092157645 against Delta* = 1.49603 +- 0.00014 asks for Delta_1 = 16.8 +- 0.2 if only the 1/n term counts.
I do not predict that the M = 5 value lands inside 16.6-17.0; I predict only that it is between 15.5 and 18.5.

## Forecast of Delta(D) for the second solution (written 2026-12-22 21:57 UTC, before any walk result; I have not opened `I1326-win2/walk_second`)

What Delta(1291) = 1.509092157645 and Delta* = 1.49603 +- 0.00014 ask of the 1/n^2 term (n = D - 2 = 1289):

- (Delta(1291) - Delta*) n = 16.837. This equals Delta_1 + Delta_2/n. The +-0.18 is the +-0.00014 on Delta* times n, a quoted error bar of the selection-rule fit, not a spread of mine.
- The known solution has Delta_2/Delta_1 = -49.1685/10.37528 = -4.739 (SECOND_ORDER.md, fit values). Taking the same ratio gives Delta_2/n = -0.062, so Delta_1 = 16.90 and Delta_2 = -80.1. The 1/n^2 term at D 1291 is -4.8e-5, a third of the Delta* error bar: Delta(1291) cannot separate Delta_1 from Delta* at the level of the 1/n^2 term.
- So Delta_1 = 16.84 + 0.06 (1/n^2 shift, guide) +- 0.18 (Delta* bar), and a Delta_1 outside 16.7-17.1 from the inner solve would say Delta* or the 1/n series is off, not the 1/n^2 term. No higher terms (Delta_3) enter this estimate; for the known solution they are untested here.

Forecast Delta(D) = Delta* + Delta_1/n + Delta_2/n^2 with Delta* 1.49603, Delta_1 16.899, Delta_2 -80.09 (the numbers above; Delta_1 is fixed by Delta(1291), so a shift of Delta* moves Delta_1 by n0 times it):

| D | n | Delta forecast | Delta_1/n | Delta_2/n^2 | bar from Delta* (fixed Delta(1291)) | bar from Delta_2 (+-100%) |
|---|---|---|---|---|---|---|
| 896 | 894 | 1.51483 | 0.01890 | -0.00010 | 0.00006 | 0.00010 |
| 747 | 745 | 1.51857 | 0.02268 | -0.00014 | 0.00010 | 0.00014 |
| 519 | 517 | 1.52842 | 0.03269 | -0.00030 | 0.00021 | 0.00030 |
| 360 | 358 | 1.54261 | 0.04720 | -0.00062 | 0.00036 | 0.00062 |
| 300 | 298 | 1.55184 | 0.05671 | -0.00090 | 0.00047 | 0.00090 |
| 250 | 248 | 1.56287 | 0.06814 | -0.00130 | 0.00059 | 0.00130 |

The two bars are separate and add in the worst case; I put no Delta_3 in them. The 1/n^2 term is -0.6% of the 1/n term at D 250, so a miss of this forecast beyond the bars at D 360-250 would mean a Delta_3 or Delta_2 larger than the known solution's ratio, not an error in the inner solve.

For the inner solve: M = 5 overshoots the known Delta_1 by +0.26% (10.4023 vs 10.37528), so a second-zero M = 5 value above 16.9 by a few tenths of a percent to a percent is the expected truncation, not a failure.

## Score (written after the runs; the forecasts above were not changed)

| forecast | result | verdict |
|---|---|---|
| M = 3 second zero, Delta_1 17.99 +- 0.05, about 1 min | 17.99068 at 137 s, but only with the multiprecision-refined zero; the double-precision zero (p off by about 3e-8) gave 18.269 | value hit; the first run missed because the start was not converged, which I had not forecast |
| M = 5 second zero, 17 +- 1.5 | 16.2714 | inside the range, 0.73 (4%) below the centre; outside the 16.6-17.0 band that Delta(1291) asks for, which I had said I would not predict |
| M = 5 time 3-6 min | 488 s (8.1 min) at 256 bits on a load of 24 and nice 19; 922 s at 384 bits; the known-zero check took 24 min | missed by +35%, and by a factor 4-8 while the machine was busier |
| radius and precision independence | rho 0.12 and 0.2, 256 and 384 bits: omega_1 identical to 28 digits | hit |
| Delta_1 from the Delta(1291) argument, 16.90 +- 0.18 | M = 3 17.99 above it, M = 5 16.27 below it | not a hit and not a miss: the truncated values straddle it, as the known solution's do (9.886, 10.402 around 10.375) |

The Delta(D) forecast stands as written. It was written before any walk result, and I have not opened the walk's directory.
