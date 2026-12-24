# forecast.md (360cut)

## 2026-12-24 19:27 UTC, before the first run of nk_cut_second.py
- M = 3, 5, 7, 9 (block powers <= 46, rho 5/128, kappa 4/16): each closes with Z between 0.05 and 0.9,
  Delta radius at most 1e-12; each M under 2 min (center + verify), M = 25 under 10 min, peak memory under 8 GB.
- M = 9 controls (wshift, ainv, drop, early, late): all exit 1; wshift, drop, early, late by Y0; ainv by Z >= 1.

## 2026-12-24 19:28 UTC, before the table run M = 1 to 25 (block powers 60, probe 2, empty center directory)
- Scoring of the first forecast: M = 1 to 9 closed, Z 0.46 to 0.67 (inside), radius at most 4.8e-18 in Delta (inside), each
  under 10 s; all five controls exit 1 for the predicted reasons. The block powers went from 46 to 60 to shrink the radius.
- Forecast: M = 11 to 25 close with Z 0.65 to 0.8; whole run under 10 min, peak memory under 8 GB.
- 2026-12-24 19:30 UTC: table run stopped at M = 17 and restarted: the CSV printed midpoints whose rounding its radius did not cover.

- 2026-12-24 19:38 UTC: scoring of the second forecast: M = 11 to 25 closed, Z at most 0.6685 (inside 0.65 to 0.8), 167 s and 4.0 GB peak (inside).
