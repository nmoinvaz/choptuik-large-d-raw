# Forecast of the refit (#1206r), written before any fit on the new rows

Written 2026-12-22 20:43 UTC by `date -u`. Machine mac.lan (macbook-air-m3 for t5), one process, nice 19.

Step 1 is done: the stored 65-term fit (n_s -14, K 64) is rebuilt from the old rows (tables 972dbf4b, walk to W126) with
`formula_cut_lowD` at 1024 bits: 65 of 65 coefficient strings equal, Delta_inf 1.643893745125357513722869 (repro.log, exit 0).

## Rules fixed now

The rules are in the docstring of `hp/formula_cut_i1206r.py` (committed before the scan runs). In short: 1620 rows (the 1596 plus W127 to
W150, W150 as its M' 384 row); K 56, 64, 72, 80, 88; n_s -8, -10, -12, -14, -16, -18.2, -20, -24. Held out in separate fits: new12 =
the 12 lowest D (W139 to W150); ho3 = every third of the other rows below D 3.0095; hod = P's nine direct rows (reported only). A cell
passes when the fit of every row holds every row within 3 sigma, and ho3 and new12 have max |z| <= 3.5. Selected: smallest K, then
smallest W.

## Forecast

| quantity | forecast |
|---|---|
| smallest K that passes | 72 (at the cut ends -8 to -16); 80 at -18.2 to -24; no cell at K 56 |
| passing cells | 10 to 20 of 40 |
| Delta(3) over passing cells | 1.5 to 2.4, selected cell 2.1 to 2.3 (not determined: spread over cells above 0.2) |
| max residual of the selected cell | 1.4 to 1.7 sigma |
| z of new12 in the selected cell | below 2 |
| scan time | 25 to 45 minutes |

Predicted Delta of the refit (the old selected fit minus its miss extrapolated; the miss of the old fit against the walk, 12 points of
`formula_cut_lowD_score.csv`, follows 6.9e-9 at D 3.00625 with a power law in the distance below W126's D, exponent 2.03, residuals under 1% on
the last eight points). Spread: the old 16 cells' spread at the same distance below their lowest fitted row (a spread over fit choices, not a bound):

| D | old selected fit (K 64, n_s -14) | extrapolated miss | forecast Delta | forecast spread over passing cells |
|---|---|---|---|---|
| 3.00615625 | 1.99931848526 | 8.8e-9 | 1.999318476 | 1.6e-10 |
| 3.00609375 | 1.99819046810 | 1.02e-8 | 1.998190458 | 2.6e-10 |
| 3.00603125 | 1.99706044518 | 1.18e-8 | 1.997060433 | 3.9e-10 |
| 3.0059375 | 1.99536169560 | 1.43e-8 | 1.995361681 | 6.8e-10 |
| 3.00471875 | 1.97292184365 | 7.0e-8 | 1.972921774 | 9.6e-8 |

Numbers from `forecast_old.json` and `forecast_vals.json` (the old 16 cells refitted on the old rows and evaluated at the double of each D).
The old cells themselves spread by 5.8e-9, 7.2e-9, 8.9e-9, 1.2e-8 and 1.1e-6 at these D, because the old fit did not see the new rows.
