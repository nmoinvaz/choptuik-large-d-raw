# cont384j forecasts and scoring (written 2026-12-13 16:15 UTC, before the walk starts)

Setup: chain `run_walk384j.sh`, five points 3.0180, 3.0170, 3.0160, 3.0155, 3.0150, each started from the cubic through the four nearest converged M 384 states above it. Nothing else runs on dh610. Per call 2350 to 2420 s in junk A and B (alone, M 384, 10 threads).

Data behind the forecasts: the table's M 384 - M 320 changes at D 3.022, 3.024, 3.026, 3.028 are -2.73e-8, -1.38e-8, -7.26e-9, -3.97e-9 (halving per 0.002 in D, with the sign negative). Extended to lower D at the same doubling per 0.002 (a guess, not a fit; the resolution may fall off faster): 3.018 about -1.1e-7, 3.017 -1.6e-7, 3.016 -2.2e-7, 3.0155 -2.7e-7, 3.015 -3.2e-7. Junk A and B converged in 3 calls with max|dz| after the removal 0.088 at call 1.

Forecasts:
- Each point converges in 3 calls P 0.6, in 4 calls P 0.25, in 5 or 6 calls P 0.1, not within 6 calls P 0.05 (the odds worsen toward 3.015; the nullvec sigma_1 falls with D).
- Time per point 2.1 h (2.0 to 3.0): build with controls about 6 min, three calls of 2400 s, three residual evaluations of about 20 s.
- M 384 - M 320 at 3.018: -1.1e-7 (-3e-8 to -4e-7); at 3.015: -3e-7 (-8e-8 to -2e-6). Sign negative P 0.85. Every point within the bar of 1e-6 P 0.6; 3.018, 3.017 within it P 0.9.
- The walk reaches 3.0150 with all checks passed P 0.55; it ends at the first miss. If all pass, it ends about 03:00 UTC 14 Dec (02:00 to 06:00).
- The builds' own checks (B1 margin bar 4e-4, B2 kernel margin) pass at every point P 0.8; a controls' failure to fail P 0.02.

## Point 3.0180 scored (read 17:37 UTC 13 Dec; pilot 16:17:39 to 17:37:15, 4776 s)
Converged in 2 calls, |F| 8.53e-13 (just under the 1e-12 stop; A and B ended at 1e-16 after a third call), Delta 2.178377883600123, M 320 row 2.1783780060146865, M 384 - M 320 **-1.224e-07** (bar 1e-6): `walk_check.py` pass. Calls: |F| 1.076e-03 (start) -> 1.30e-07 -> 8.53e-13; max|dz| after the removal 0.0196 and 0.0019, lam 1 at both (the unremoved call 1 step was max|dz| 499.6); 2349 and 2352 s. The removed 8 directions: sigma 1.5e-11 to 1.7e-18 (call 1), 1.5e-11 to 6e-19 (call 2). Start: the build's B1 margin 5.7045e-04 and B2 kernel margin pass, both controls exit 1; start |F| 1.08e-03 (B's was 4.7e-03).
Forecast: 3 calls P 0.6 **missed** (2 calls; my distribution had no mass below 3); time 2.1 h (2.0 to 3.0) **missed** (1.34 h); M 384 - M 320 at 3.018 -1.1e-7 (-3e-8 to -4e-7) **hit** (-1.22e-7); sign negative **hit**; B1/B2 pass **hit**; controls fail **hit**.
sha256 of the converged npz: 19f590b658be31bc... Because the stop is |F| < 1e-12 and this call ended at 8.5e-13, its Delta is converged to the stop and not to 1e-16 as A and B's were; the difference to the bar is 4 orders of magnitude either way.
