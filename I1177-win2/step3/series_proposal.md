# I1177-win2/step3: item 4, the 12 series rows at D 260 to 390 and the 4 held-bias rows, as proposed (nothing merged)

Run 2026-12-05 on win2: `hp/i1087/predict.py` of main a65a488c on the 22 ladder records of `I1098-mac-a/ladder_records` (D 250 to 20000), 40 planted seeds, targets as below
(`series12.log|csv|json`: the 12 series D; `series_C.log|csv|json`: those and D 400, 1414, 2828.4271247461903, 5656.854249492381). The two runs give the same value and E at every common D.

## The 12 series rows (kind series, err_kind series fits, from `data/delta_series.csv`)

The 12-target run: coverage check (T1 to T3 at least 90%) PASS at every target, control "tight" fires, control "shift" (D 300 moved by 10 E_t) fires, exit 0.

| D | series row | err | row − fit | E of the fit | F_t | central |
|---|---|---|---|---|---|---|
| 260 | 1.683391665620102220 | 9.40e-11 | +9.49e-12 | 7.02e-20 | 1.00 | 1/D/0/12 |
| 270 | 1.681942853903079471 | 1.03e-10 | +1.06e-11 | 2.51e-20 | 1.00 | 1/D/0/12 |
| 280 | 1.680596587705573301 | 1.13e-10 | +1.17e-11 | 7.95e-21 | 1.00 | 1/D/0/12 |
| 290 | 1.679342350217357691 | 1.24e-10 | +1.28e-11 | 1.88e-21 | 1.00 | 1/D/0/12 |
| 310 | 1.677074625481837269 | 1.46e-10 | +1.51e-11 | 3.95e-22 | 1.00 | 1/D/0/13 |
| 320 | 1.676046209655843080 | 1.58e-10 | +1.63e-11 | 3.50e-22 | 1.02 | 1/D/0/13 |
| 330 | 1.675079635773969918 | 1.69e-10 | +1.74e-11 | 2.18e-22 | 1.03 | 1/D/0/13 |
| 340 | 1.674169487832991719 | 1.82e-10 | +1.86e-11 | 1.07e-22 | 1.05 | 1/D/0/13 |
| 350 | 1.673310964395303116 | 1.94e-10 | +1.98e-11 | 3.66e-23 | 1.06 | 1/D/0/13 |
| 370 | 1.671732163115906221 | 2.19e-10 | +2.21e-11 | 1.35e-23 | 1.00 | 1/D/0/12 |
| 380 | 1.671004658041024327 | 2.32e-10 | +2.32e-11 | 1.58e-23 | 1.00 | 1/D/0/12 |
| 390 | 1.670314212250408652 | 2.45e-10 | +2.43e-11 | 1.32e-23 | 1.00 | 1/D/0/12 |

- E of the fit: 1.3×10⁻²³ (D 390) to 7.0×10⁻²⁰ (D 260); the series rows' err is 9.4×10⁻¹¹ to 2.45×10⁻¹⁰, 10⁹ to 10¹³ times larger.
- All 12 rows would move, by +9.5×10⁻¹² (D 260) to +2.4×10⁻¹¹ (D 390), 0.10 of their err at every D (series minus fit: one sign, smooth).
- F_t is 1.00 except D 320 to 350 (1.02 to 1.06). The central candidate is 1/D, level 0, K 12 (D 260 to 290, 370 to 390) or K 13 (D 310 to 350).
- The two series' data are disjoint: track C is fitted to the dd, qd and chain_fit rows to D 245.64; the ladder fit to the 22 full solves from D 250. D 300 and 360 are records of the fit (direct rows already).

What the replacement touches, beyond the rows: `delta_replaced.csv` would also hold the 12 series rows (its code is for chain_fit now); `jump.py series_delta(D)` reads the series row of the table at D (the guess of a new solve at D 260 to 390: dh170's D 330) and would find none; `plot_solver_limits.py` draws the series rows as one class; `err_classes.py` has a planted control row at D 300 of kind series; `data/delta_series.csv` itself stays (track C's estimate, README Δ(250) to Δ(400)).

## The 4 held-bias direct rows (kind direct, err_kind held bias, from I1088-dh610 and I1088-dh370)

None is among the fit's 22 records (the records are ladder_records at D 250 to 20000; D 2828 is a record, D 2828.427 is not). The fit's value and E at their D, and the row's distance from it:

| D | row err | row − fit | \|row − fit\| / err | fit E | coverage check at that D |
|---|---|---|---|---|---|
| 400 | 8.7×10⁻¹⁰ | +1.70×10⁻¹¹ | 0.02 | 9.08×10⁻²⁴ | PASS |
| 1414 | 5.3×10⁻¹⁰ | −3.00×10⁻¹⁰ | 0.57 | 8.04×10⁻²⁶ (F_t 1.53) | **FAIL** (T1 80%, T2 68%, T3 70%) |
| 2828.427 | 5.1×10⁻¹⁰ | −4.50×10⁻¹⁰ | 0.88 | 8.45×10⁻²⁶ (F_t 1.92) | PASS |
| 5656.854 | 5.1×10⁻¹⁰ | −5.38×10⁻¹⁰ | 1.06 | 6.85×10⁻²⁶ (F_t 2.07) | PASS |

Proposal (not a change): the fit's value is the better number at all four, by 14 decades at D 400 and 15 at D 5657. The rows' err is a first-order estimate of the held harmonics' bias; the
three that are far from D 400 sit 0.57, 0.88 and 1.06 of that err from the fit, so the estimates are of the right size and the last is 6% short. At D 1414 the fit's own coverage check fails: the
planted errors reach 1.2 to 1.5×10⁻²⁵ against an E of 8×10⁻²⁶, so E there is about two times small, which still leaves it 10¹⁵ below the row's err. These four rows cannot check the fit (their err is 10¹⁴ to 10¹⁶ times its E); they would be replaced, not tested.
The one reason to keep a row is that a full solve there would be an independent value; these four are first-order estimates, not solves of the ladder's kind (err_sum).
Not run: a full solve at one of the four to check the fit there (D 1414, where its coverage fails, would be the one).
