# Forecast (written 2026-12-22 23:33 UTC, before the cell finder was tested on a map and before any moved-contour sector run)

Basis: 7.9 to 7.11 and the 22-term forecast (`data/complex_amp_forecast.csv`), the ray at arg -pi/4 reaching |S1| = 7.17e5 at |x| = 12.
Sector 8 (arg pi to -2.749, plain contour) finished in 886 s on one process, ray and 32 arc points, while three other jobs ran.

| item | forecast | probability / range |
|---|---|---|
| max \|S1\| on the circle, M = 3 | 7.3e5 at arg x = -0.78 (the arc between the ray at -pi/4 and the one at -0.59) | range 6.5e5 to 9.0e5; at arg -0.78 +- 0.06: 70 % |
| fit spread of S1 at that maximum | under 10 % of \|S1\| | 75 % |
| lower-half sectors that need a moved contour | 4 of 8 (sectors 9, 10, 11 and one of 12, 13) | 3 to 6; 25 % that the unmapped arcs -1.67 to -0.79 need none |
| upper half by symmetry | the equations give it: tuned point at conj(x) from (conj F-3, conj F3) is a root to 1e-9 | 80 %; S1(conj x) = conj S-1(x) to 1e-2: 65 % |
| the finder finds both poles (arg -2.184, the near-axis one at -2.47 to -2.42) | yes, positions within 1e-3 r1 of 7.11's | 85 % |
| the finder's mutations fail (tol, nowind, sparse) | each exit 1 | 80 % that all three do |
| lower half run (8 sectors, 4 processes, nothing but sectors) | 1.8 h wall; 15 to 35 min a sector (35 to 50 min with a moved contour) | 3 h cap: 55 % that all 8 lower sectors close |
| the whole circle at the cap | not done (upper half by symmetry only, S1 on it not computed) | 85 % |
| winding of the tuned family closes (F at arg pi and -pi) | closes | 90 % |
| neighbouring sectors agree to 1e-6 (F+-3) | all junctions made | 85 % of those made |
| S1 resolved to 10 % | 55 % of the points reached; lacking at arg -2.9 to -2.1 and -0.4 to 0 | the rest needs the late orders at higher precision |
| Cauchy bound on the coefficients | from sup |G| of the lower half only: not a bound on the circle | no number for the circle: 90 % |

# Scored (2026-12-23 01:45 UTC)

| item | forecast | result |
|---|---|---|
| max \|S1\| on the circle | 7.3e5 at arg -0.78 | not reached; 4.8e5 at -0.538 is the largest read to 10 % (sector 14 stopped there) |
| fit spread at the maximum under 10 % | 75 % | 2.9 % at -0.538 (yes) |
| lower-half sectors needing a moved contour | 4 of 8 | 1 switch made (sector 10); 12 to 13 not reached; sector 10 needed its detour after -2.0043 |
| upper half by symmetry | 80 % yes; S1 to 1e-2: 65 % | yes at 3 points: mirror a root to 2e-16, S1 to 6e-13 |
| both poles found | 85 % | yes (positions 2.3e-3 and 5.2e-3 r1 from 7.11's, which were scan values; confirmed by Newton and exponents) |
| mutations fail | 80 % that all three do | tol, noswap, swap, shift, band all fail; `nowind` and `sparse` were dropped as not controls |
| lower half in 1.8 h | 55 % that all 8 close | 5 of 8 touched, 3 whole, in 2.5 h: no |
| the circle at the cap | not done (85 %) | not done |
| winding closes | 90 % | the ends do (x = -12: 2.5e-14; 15\|0: 5e-10); the middle was not run |
| neighbouring sectors agree to 1e-6 | 85 % | 8\|9 6.5e-12, 15\|0 5.3e-10; 9\|10, 14\|15 by construction |
| S1 resolved to 10 % | 55 % of the points reached | 34 % (48 of 143), none on 8, 9, 10 |
| Cauchy bound | none for the circle (90 %) | none |
Missed in the forecast: a pole at the matching point stops the rays; the family's grid stopped sector 10 (7.11's contour was not on it); each failing Newton step costs 6 to 9 minutes at |S1| > 3e4.
