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

## D 8000 misses its bar, the cause, and new predictions for D 20000 and 32000 (written 2026-12-22 19:28 UTC, both runs unfinished: no determinant in either log)

| D | reading at kfreeze 19 | minus the second column | bar | verdict |
|---|---|---|---|---|
| 4628 | 2.00065392228046650830409103293 | -1.44e-25 | 2e-25 | PASS |
| 8000 | 2.00037861485805431419505723785 | -2.86e-24 | 2e-24 | **FAIL** |
| 10000 | 2.00030296245270100073840759881 | -4.42e-24 | 5e-24 | PASS |

Cause (`kf19_cause.py`, run from the root of the main repository): the second column's centre, not the readings. It interpolates in 1/(D - 2) through D 3214's reading, whose weight is
-8.9 at D 4628, -139 at 8000 and -212 at 10000. An error e of D 3214's reading moves the centre by that weight times e. From D 8000's miss alone e = -2.07e-26, which gives -1.84e-25 at 4628
(seen -1.44e-25) and -4.38e-24 at 10000 (seen -4.42e-24). Against the first column (the 15 older readings, without D 3214) the three readings are at +5.7e-26, +2.5e-25 and +3.5e-25.
The bars were set without this propagation, which was a mistake of the forecast: a reading error of 1e-26 to 2e-26 at D 3214 is enough to break the bar at 8000. The verdict above stays.

This was found after the fact, so it is tested on the two runs left. The predictions use the 15 older readings and 4628, 8000 and 10000, not 3214. The error is 1e-26 per reading, independent, propagated.

| D | new prediction | 3 propagated errors | registered centre minus the new one |
|---|---|---|---|
| 20000 | 2.000151551867411687747913433875 | 7.1e-25 | +6.62e-24 |
| 32000 | 2.000094736489722421193113063984 | 1.1e-24 | +5.86e-24 |

The cause is confirmed if a reading is within 3 propagated errors of the new prediction. It is refuted if a reading is nearer the registered centre. If it is near neither, the readings at large D have an error
that is not known yet, and the table is not refreshed. The registered bars (3e-23 and 1e-22) are judged as well.

## D 32000's result (added 2026-12-23 04:15 UTC)

The reading is 2.00009473648972242119311234106 (`g19_D32000.jsonl`, end 04:09 UTC). Minus the new prediction: -7.2e-25, 0.7 of the 1.1e-24 above. Minus the registered centre: -6.58e-24, inside its bar of 1e-22.
D 20000 was -4.8e-25, 0.7 of its 7.1e-25. Both are within 3 propagated errors, so the cause is confirmed and the table is refreshed.
