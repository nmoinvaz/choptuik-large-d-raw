# Rereads at kfreeze 19 (#1323), forecast written 2026-12-22 08:26 UTC, before any of these runs

R1 of forecast_3214.md is confirmed: at D 3214 kfreeze 19 in place of 23 moves lam by +1.00e-24 (forecast about +1.0e-24), zero_off falls from 6.4e-17 to
1.2e-24, and the reading is 2.3e-26 from the prediction. At D 250 kfreeze 19 and 23 differ by 2.6e-28.

Predictions: the polynomial (limit 2 imposed) through the 15 older readings; the second column adds D 3214 at kfreeze 19.

| D | lam, 15 readings | lam, with D 3214 | reading at kfreeze 23 minus the first |
|---|---|---|---|
| 4000 (control) | 2.000756349502954666030515946726 | 2.000756349502954666030515776304 | -3.8e-27 |
| 4628 | 2.000653922280466508304090976363 | 2.000653922280466508304091176893 | +5.6e-24 |
| 10000 | 2.000302962452701000738407248412 | 2.000302962452701000738412017820 | -1.6e-22 |
| 32000 | 2.000094736489722421193111983210 | 2.000094736489722421193118925407 | |

- 4628: moves by about -5.6e-24, zero_off falls by 1000 or more, and |reading - second column| is at most 2e-25.
- 10000: moves by about +1.6e-22, zero_off falls by 1000 or more, and |reading - second column| is at most 5e-24.
- 4000: must not move by more than 5e-26. If it does, kfreeze 19 is not harmless and none of these rereads is taken.
- 32000: the run at kfreeze 23 (started 07:25) is stopped after an hour, with no determinant finished, and started again at kfreeze 19. The registered bar on lam
  stays 1e-15; |reading - second column| at most 1e-22.

## R2's result, and D 20000 and 8000 (added 08:30 UTC, before either ran)

R2 (--dkt=8) at D 3214: zero_off stays at 6.3e-17 and lam misses the prediction by -1.2e-24, so truncation is not the cause. kfreeze 19 is.

| D | lam, 15 readings | lam, with D 3214 | bar on the reading minus the second column |
|---|---|---|---|
| 8000 | 2.000378614858054314195056983625 | 2.000378614858054314195060102456 | 2e-24 |
| 20000 | 2.000151551867411687747912546841 | 2.000151551867411687747920058482 | 3e-23 |

D 20000 has no reading at kfreeze 23. Its registered large-D forecast bar is the same 1e-15 as at D 10000 and 32000; the bar above is on the noise. Time: about 6 h.
