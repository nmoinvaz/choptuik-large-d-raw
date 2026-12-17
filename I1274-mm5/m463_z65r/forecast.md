# m463 forecast (written 2026-12-17 14:22 UTC, before the first evaluation; ranges, then scored)

Prior (m456 to m462): d6 of F(z66; D_j) at step 2^-20 reads 9.7e-4 (max norm, whole vector) and is white-like in n6.a, n6.c, n7.p (R21 0.64..1.0), with a
smooth profile over the entry index (7.5e-6 per entry at entries 0..19, 3.3e-9 at 180..199), five directions holding 90% of the d6 rows (nine for planted
independent noise), the amplitude growing 27x from j = -17 to +17. A rough part that is a function of D alone, times directions that vary smoothly with z,
would give a relative difference between z65r (3.1e-5 away in D, one walk step) and z66 of order 1e-4..1e-2. A rough part that is a function of (z, D)
through rounding or a branch would give about 1.4 (independent noise of equal size).

| quantity | forecast | P | scored |
|---|---|---|---|
| pipe: max-norm of F | 1.380e-28 within 2e-3 | 0.93 | |
| pmut: max-norm of F on W66r's plan | differs from 1.380e-28 by more than 2e-3; 1e-21 .. 1e-14 (median 1e-18) | 0.97 / 0.80 | |
| chk66 bit for bit m462's k0 | yes | 0.95 | |
| all 44 evaluations finite | yes | 0.88 | |
| 41 line evaluations share one plan hash, valley length 4237 | yes | 0.97 | |
| z66's d6 2-norms at j = 0 equal m462's results.json | yes | 0.98 | |
| primary reading at j = 0 | N(D) 0.40, between 0.35, z-dependent 0.25 | | |
| n6.a relative difference at j = 0 | median 0.05, 80% interval 1e-5 .. 1.4 | | |
| n7.m reads in the class of n6.a, n6.c, n7.p (same side of 1% and 50%) | yes | 0.65 | |
| control (z65r at j = +1 against z66 at j = 0) reads > 50% in all four blocks | yes | 0.95 | |
| supplementary: centres reading N(D), given the primary reads N(D) | at least 28 of 35 | 0.70 | |
| supplementary: control centres reading z-dependent in all four blocks | at least 28 of 34 | 0.80 | |
| 44 evaluations wall | 35 min (31..43, beside m455), user cpu 3,350 s (3,150..3,800), max RSS 0.56 GB (0.50..0.70) | 0.70 | |

After the first two evaluations (14:24 UTC): pipe 1.3800135e-28 (hit). The pmut row of the table is a miss and a flawed rule: its max-norm is the Delta entry and equals pipe's bit for bit; the vector differs in 1273 entries of the four blocks by at most 5.7e-29 (README, Deviation 1).

Score (15:00 UTC): see README, Results, Forecast score. Primary reading z-dependent (P 0.25); user cpu 3,045 s just below the interval; wall 32 min, RSS 0.557 GB in.
