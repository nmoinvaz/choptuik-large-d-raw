# Forecast (written 2026-12-23 before the pilot; scored below)

Basis: walk.jsonl points at arc step 0.0125 took 64-81 s on a Mac (M5); sprite records of sector 14 at 46-65 s; sector 12's old
records 54-240 s (failed steps 10 min). Step growth: error ~ dx^4, so goal 1e-7 from 4e-9 allows 2.2x, i.e. dx 0.03 (the cap).

Pilot (5 points each): sector 12 at 70-120 s a point; sector 13 at 50-120 s a point, no contour switch in 5 points (70%).
Sector 12, -1.5463 -> -1.178 (0.368 rad): 15-30 points, 2-4 h (condition 6e7 and rising may force smaller steps).
Sector 13, -pi/4 -> -1.178 (0.393 rad): 20-40 points, 1.5-4 h; Re x falls from 8.5 to 4.6 where r1 is not free (7.13), so a
  contour switch or a radius problem is likely (60%).
Junction 12|13 F_+-3 under 1e-6: 40% (if radii differ, the other-radius solve is needed). S_1 miss expected (unresolved there).
Winding of F_3/A, F_-3/A around the whole circle: 0 (70%, conditional on both sectors finishing and the junction holding).
Whole task within the 9 h cap: 55%.

## Scored after the pilot (08:00)
- Units: dx is an arc length in x (|x| = 12), not radians; 0.368 rad of sector 12 is 4.4 units, 0.393 rad of sector 13 is 4.7. My
  point counts above (15-40) were wrong by 5x: at dx 0.03 sector 12 needs about 145 points.
- Sector 12 pilot: 5 points at 64-162 s (mean about 100 s); dx grew 0.0125 -> 0.0295 under goal 1e-7. Forecast 70-120 s: held.
  Sector 12: 145 points x 100 s = 4 h (rising condition may cut the step).
- Sector 13 pilot with the defaults: points at 13-65 s (mean 45 s), no contour switch (held). But the step collapsed from 0.0125 to
  0.001: r1_of(x) is a step function of Re x (4-digit rounding, 9e-5 jumps at 0.9 r1), so the predictor error has a floor of 2e-4
  that no step size removes, above the goal 2e-5. Sector 14's walk had steps 0.015-0.064 at error 1e-4 to 8e-4, so it must have
  run with a goal near 1e-3. Sector 13 walk: --goal=1e-3 --dxmax=0.05. 4.7 units at about 0.03 = 160 points x 45 s = 2 h.

## Revised at 08:14 from the first 14 minutes of the walks
Sector 12: arg -1.5356 -> -1.5243 in 14 min at dx 0.024, 100 s a point; 4.15 units left, 170 points, 4.7 h (ends about 12:55).
Sector 13: arg -0.7913 -> -0.8062 at dx 0.011-0.017, 45 s a point; 4.46 units left, 370 points at dx 0.012, 4.6 h (about 12:50).
Both inside the cap (walk deadline 16:10). Junction 12|13 within bars: 40%.

## Revised at 09:00
- Sector 13 with r1_of(x) (a 4-digit staircase in Re x) could not go over dx 0.007-0.009: each r1 step moves F_-3 by about 4e-4 and the
  stored du/dx does not carry that, so the Hermite guess was off by 1e-3 and the guard (jump 3e-3) failed steps of 0.012. At 9 h of
  work, it would have taken 9 h. With one radius per sector (go --r1const=0.22041, sector 14's last radius, so the seed records are
  consistent) the guess error is 1e-7 at dx 0.05 and a point takes 30-45 s: 4.5 units in about 1 h. My earlier forecast of 2 h for
  sector 13 had the right size for the wrong reason. The 53 stair-radius points are kept apart in stair_attempt/.
- Sector 12 took 167 s per point with the overhead (100-144 s in the Newton steps), 6 points per 1000 s pass at dx 0.021, so 8 h at goal 1e-7. It is
  restarted with --goal=1e-6 --dxmax=0.05 --r1const=0.2 (the same radius as its records; without it r1_of rises from 0.2 above Re x = 4,
  from arg -1.231, and the staircase would stop the walk there). A forecast: 80-100 points of 150 s, 3.5-4.5 h, with a failed step 40%.

## 09:30 sector 12 forecast is wrong
Sector 12 forward: 190-490 s a point at dx 0.015-0.02 (Newton needs 8-10 iterations of 15 s each in the weak direction, condition 1e8;
a step of 0.03 fails). 0.0576 rad in 87 min = 0.04 rad/h; 0.31 rad left = 7.7 h, against 6.6 h to the walk deadline (16:10).
Forecast: sector 12 forward alone does not reach -1.178 (80%). Plan: when sector 13 ends (about 10:00), start sector 12 backwards from
sector 13's end (a third process) so that the two walks of sector 12 meet; the junction to read is then the meeting point,
with the radii 0.2 and 0.22041 differing there (solve it at the other's radius too).

## Scored at 15:35 (the end)
| Forecast | Result |
|---|---|
| Pilot, sector 12: 70-120 s a point (made 07:50) | held: 5 points in 601 s, 85-162 s, mean 117 s |
| Pilot, sector 13: 50-120 s a point, no contour switch in 5 points | held (13-65 s, none), but the step shrank 0.0125 to 0.001 (r1_of staircase) |
| Sector 12: 15-30 points, 2-4 h; corrected 08:14 to 170 points, 4.7 h; corrected 09:30: not reached (80%) | not reached: 115 new points in 7.6 h, 0.129 rad of 0.368; the remaining 0.239 rad is 4 h per 0.1 rad at the best late pace |
| Sector 13: 1.5-4 h; corrected 08:14 to 4.6 h; the r1const run to 1-2 h | not finished: 0.532 rad of 0.393 + the detour reached -1.317, about 0.14 rad past the junction; 3 obstructions (-1.1692, -1.2765, -1.3171) where no contour of the family qualifies |
| Junction 12|13 within bars 40% | not run (gap 0.0999 rad) |
| Winding 0 (70%, conditional on both sectors finishing) | not closed; with the gap bridged by the principal phase step (and Hermite interpolation of the stored du) both windings read +1, not 0 |
| Whole task inside the cap 55% | no |
