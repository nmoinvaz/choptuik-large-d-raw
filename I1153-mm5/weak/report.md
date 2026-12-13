# I1153-mm5/weak report: the weak directions of J at M 320 (written 2026-12-13 13:45 UTC)

Machine mm5, issue https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of 09:13 UTC (lane A). Raw tables:
`report_tables.md` (made by `report.py`); per-state logs and JSON beside this file; inputs, hashes and script versions in `README.md`.

## Answer

1. There are two families of weak directions, not one. Both sit in the centre f0 block.
   - Low-k family: right vector in k/M bands 0 to 0.8 (at least 0.9 of it), Delta share 2.6e-11. Its sigma **rises** with D,
     by 2.7 to 2.9% per 2.5e-4. It is among the six smallest only at D <= 3.012.
   - High-k doublet (two nearly equal sigma): right vector in k/M >= 0.9 (0.92 to 0.95 at D 3.0145 and 3.0200, where it is
     sigma_1 and sigma_2), Delta share at most 4.3e-15 at the converged states. Its sigma **falls** with D: by 4.0 to 4.2% per
     2.5e-4 from D 3.012 to 3.0200 (ratios 0.960, 0.958), by 5.7% from 3.0115 to 3.012, then by 3.6% and 1.4% toward D 3.0110.
2. The Newton step at the frontier is not carried by the weak six. At D 3.0109375 they hold 0.091 of |dz|^2 (|dz| 2.68), at
   D 3.01075 0.050 (|dz| 10.5). The stall is not the weak six.
3. The doublet depends on the plan; sigma_1 does not. On dh610's own state at D 3.0110 (nh3110r) my sigma_1 to sigma_4 agree
   with theirs to 4 digits. On the fresh-plan state of the same D the doublet is 7.0% higher.
4. Floors by extrapolation (fit spreads, not error bars, below).

## sigma_1 and sigma_2 against D (six converged states, M 320; the families mixed, by rank)

| D | state | sigma_1 | sigma_2 | sigma_1 ratio to next lower D, per 2.5e-4 | sigma_2 ratio |
|---|---|---|---|---|---|
| 3.0200 | nh_D3.0200 | 2.1340e-07 | 2.1354e-07 | 0.9578 | 0.9577 |
| 3.0145 | nh3145hr | 5.5068e-07 | 5.5303e-07 | 0.9607 | 0.9601 |
| 3.0120 | nh3120f | 8.2268e-07 | 8.3129e-07 | 1.0274 | 0.9434 |
| 3.0115 | nh3115f | 7.7934e-07 | 9.3410e-07 | 1.0285 | 0.9643 |
| 3.01125 | nh31125f | 7.5776e-07 | 9.6872e-07 | 1.0294 | 0.9856 |
| 3.0110 | nh3110f | 7.3614e-07 | 9.8289e-07 | | |

A sigma_1 ratio above 1 is the low-k family (it rises with D), below 1 the doublet. The ratio at 3.0145 and 3.0120 spans
the change of family. Frontier starts (not in the fits, \|F\| 1.9e-3 and 9.8e-3): sigma_1 7.306e-7 at D 3.0109375 and 7.128e-7 at D 3.01075;
the doublet there is 9.965e-7 and 1.062e-6, so it keeps rising as D falls.

## Where each family reaches a rounding floor (la.polyfit, degree 1)

Floors: planted sigma_1 (control) 1.62e-15, eps times max pivot 1.68e-14, 1e3 eps times max pivot 1.68e-11.

| family, set | model | D at planted floor | D at 1e3 eps max pivot |
|---|---|---|---|
| low-k sigma_1, 4 states D <= 3.012 | straight | 3.0025 | 3.0025 |
| low-k sigma_1, 4 states D <= 3.012 | log | 2.831 | 2.915 |
| high-k a, 6 states | straight | 3.0220 | 3.0220 |
| high-k a, 6 states | log | 3.129 | 3.075 |
| high-k a, D >= 3.012 (3) | straight / log | 3.0226 / 3.130 | 3.0226 / 3.076 |
| high-k a, D <= 3.012 (4) | straight / log | 3.0174 / 3.128 | 3.0174 / 3.075 |

Each ± below is a **spread over fit choices** (model, subset), not an error bar and not an enclosure.

- Low-k: reaches the floor at D 3.0025 (straight, 0.0025 above D 3) or 2.83 to 2.92 (log, below D 3). The scan has four
  states and covers D 3.011 to 3.012: the extrapolation is 0.008 to 0.18 beyond it.
- High-k: the straight fit is refuted by its own data. Fit over measured sigma a is 1.179 at D 3.0145 and 0.813 at D 3.0200.
  The log fit reproduces all six within 2% (0.983 to 1.018), so use it: sigma falls as exp(-171 (D - D_0)), floor at D 3.075 (1e3 eps max pivot) to 3.13 (planted).
- The plan shift (point 3 above) is 7% in sigma, about 4e-4 in D at that slope: small against the 0.05 spread of the log fits. The six
  states are on three kinds of plan (the walk's stored state at D 3.0200, dh610's own plan at 3.0145, fresh replans of mine at
  D <= 3.012), so the fit mixes plans.
- These are extrapolations of two fits. No state beyond D 3.0200 was scanned.

## Per state (sigma_1 to sigma_6, M 320; sigma_5 and sigma_6 are upper bounds from 6 iterations)

| state | D | \|F\| | sigma_1..6 |
|---|---|---|---|
| nh_D3.0200 | 3.02 | 5.6e-28 | 2.134e-07 2.135e-07 2.821e-07 2.864e-07 3.668e-07 4.041e-07 |
| nh3145hr | 3.0145 | 2.4e-29 | 5.507e-07 5.530e-07 7.606e-07 7.638e-07 9.235e-07 9.938e-07 |
| nh3120f | 3.012 | 1.0e-27 | 8.227e-07 8.313e-07 8.324e-07 1.080e-06 1.100e-06 1.277e-06 |
| nh3115f | 3.0115 | 1.5e-27 | 7.793e-07 9.341e-07 9.450e-07 1.140e-06 1.141e-06 1.394e-06 |
| nh31125f | 3.01125 | 5.6e-28 | 7.578e-07 9.687e-07 9.728e-07 1.189e-06 1.190e-06 1.484e-06 |
| nh3110f | 3.011 | 4.5e-28 | 7.361e-07 9.829e-07 9.847e-07 1.233e-06 1.274e-06 1.562e-06 |
| nh3109375fs (start) | 3.0109375 | 1.9e-03 | 7.306e-07 9.965e-07 9.983e-07 1.315e-06 1.324e-06 1.519e-06 |
| nh31075fs (start) | 3.01075 | 9.8e-03 | 7.128e-07 1.062e-06 1.074e-06 1.302e-06 1.320e-06 1.514e-06 |

Each vector's top block is centre f0 (share 1.00) at all eight states. Bands, left vectors, Delta shares and the step's share
per vector are in `report_tables.md`. Last-iteration change of sigma_1 to sigma_4 is below 0.5% at every state (sigma_5: above 1%
at nh3120f and nh3110f, sigma_6: above 1% at nh_D3.0200, nh3145hr and nh31125f), so those are upper bounds.

The two states higher up the walk are **nh3145hr** (D 3.0145) and **nh_D3.0200** (the walk's stored D 3.0200 state). In both,
sigma_1 and sigma_2 are the doublet (5.507 and 5.530e-7; 2.134 and 2.135e-7), their right vectors are in k/M >= 0.9 (0.92 at
3.0145, 0.95 at 3.0200), and the low-k family is above sigma_6. nh3145s was refused (a start state, \|F\| above 1e-6).

## Against dh610's vectors (their scans of 11 Dec, rev 50a92af3, raw I1153-dh610/nh/D3.010875/diag)

| D | i | mine | dh610 | mine / dh610 |
|---|---|---|---|---|
| 3.0110, their state nh3110r, my scan of it | 1 to 4 | 7.3613 9.1847 9.2017 12.070 | 7.3613 9.1846 9.2017 12.065 | 1.0000 1.0000 1.0000 1.0004 |
| 3.0110, my nh3110f | 1, 2, 3 | 7.3614 9.8289 9.8471 | 7.3613 9.1846 9.2017 | 1.0000 1.070 1.070 |
| 3.010875 (interpolated from my two starts) | 1, 2, 3 | 7.2465 10.1825 10.2366 | 7.2488 8.1988 8.2584 | 0.9997 1.242 1.240 |

- sigma_1 agrees at both D to 3 or 4 digits, and is the low-k vector in both.
- The doublet follows the plan: the same state gives the same sigma with my code (nh3110r), another plan gives 7.0% more
  (nh3110f's plan: 2013 tilted steps at D 3.0109375, nh3110r's: 1766). So the 24% at D 3.010875 is also a plan difference between their start state
  (1858 steps) and mine; I did not scan their state at that D, so it is not shown there.
- sigma_5 and sigma_6 on nh3110r are 1.8% and 0.6% above theirs: my 6-iteration upper bounds.
- `nh3120f_p`, the nh3120f state run again with the patched script, equals nh3120f in every sigma and step number (timings differ).

## Controls

| control | result | fires? |
|---|---|---|
| plant: J <- J (I - v0 v0^T) | sigma_1 1.62e-15, \|cos(x_1, v0)\| 1.000000000000, step share 1.000000: found | passes as intended |
| plant_left (`--mutate=plant_left`, the planted direction is on the left) | same sigma_1, step share 0.000000: NOT FOUND | fires |

## What this does not show

- Why the plan moves the doublet: not shown. Both are valid plans of the same equations.
- That the stall at the frontier is a curvature or linear-range effect: not tested. The weak six hold at most 9% of |dz|^2 there.
- Nothing about D < 3.0109375 or M > 320.

## Scripts

`i1153/nullvec.py`: `plant`, `nh3120f`, `nh3115f`, `nh31125f`, `nh3110f` at hp b9064340b (sha256 42537f0c...); `nh_D3.0200`,
`nh3145hr`, `nh3109375fs`, `nh31075fs`, `nh3110r`, `nh3120f_p` at b9064340b plus `nullvec_step_fields.diff` (sha256 4893b250...). The
diff is main's ba3942450 (t5 landed it); my runs stay on the stamped version. Forecasts, scored: `forecast_weak.md`, `forecast_frontier.md`.

## Forecast misses and a correction

- sigma_1 at D 3.0145 and 3.0200, sigma_2/sigma_3 band, the straight-fit floor: the forecast had one family (`forecast_weak.md`).
- The hc stamp "11:13" of my 11:10 message was 3 minutes early; the time is the clock's 11:10.
