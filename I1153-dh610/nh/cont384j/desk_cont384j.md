# cont384j forecasts and scoring (written 2026-12-13 16:30 UTC, before the walk starts)

Setup: chain `run_walk384j.sh`, five points 3.0180, 3.0170, 3.0160, 3.0155, 3.0150, each started from the cubic through the four nearest converged M 384 states above it. Nothing else runs on dh610. Per call 2350 to 2420 s in junk A and B (alone, M 384, 10 threads).

Data behind the forecasts: the table's M 384 - M 320 changes at D 3.022, 3.024, 3.026, 3.028 are -2.73e-8, -1.38e-8, -7.26e-9, -3.97e-9 (halving per 0.002 in D, with the sign negative). Extended to lower D at the same doubling per 0.002 (a guess, not a fit; the resolution may fall off faster): 3.018 about -1.1e-7, 3.017 -1.6e-7, 3.016 -2.2e-7, 3.0155 -2.7e-7, 3.015 -3.2e-7. Junk A and B converged in 3 calls with max|dz| after the removal 0.088 at call 1.

Forecasts:
- Each point converges in 3 calls P 0.6, in 4 calls P 0.25, in 5 or 6 calls P 0.1, not within 6 calls P 0.05 (the odds worsen toward 3.015; the nullvec sigma_1 falls with D).
- Time per point 2.1 h (2.0 to 3.0): build with controls about 6 min, three calls of 2400 s, three residual evaluations of about 20 s.
- M 384 - M 320 at 3.018: -1.1e-7 (-3e-8 to -4e-7); at 3.015: -3e-7 (-8e-8 to -2e-6). Sign negative P 0.85. Every point within the bar of 1e-6 P 0.6; 3.018, 3.017 within it P 0.9.
- The walk reaches 3.0150 with all checks passed P 0.55; it ends at the first miss. If all pass, it ends about 03:00 UTC 14 Dec (02:00 to 06:00).
- The builds' own checks (B1 margin bar 4e-4, B2 kernel margin) pass at every point P 0.8; a controls' failure to fail P 0.02.
