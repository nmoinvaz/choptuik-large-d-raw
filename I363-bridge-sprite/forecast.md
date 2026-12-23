# Forecast (written 2026-12-23 15:53 UTC, before the runs)

1. r1ramp 0.2 -> 0.21 on sector 12 and 0.22041 -> 0.21 on sector 13, 8 records per side: each ramp 3-8 min (sector 12 evaluation 5-10 s with --par2 off). Expect most to pass, some on sector 12 fail on a band or a step above 0.1 (Re x ~ 0.2 there; 7.13 says r1 is not free for Re x < 7). 70% all 16 pass.
2. Hermite/AAA with 4 records each side bridging 0.10 rad: the earlier two-point Hermite error on walked stretches is 1e-2 to 6e-2. Multi-point fits should do much better, but 1e-6 over 0.10 rad: 25% yes. Width at which 1e-6 holds: about 0.03 rad.
3. The gap is solved from both ends in steps of 0.01-0.03; 60% that the two sides join (junction F_+-3 under 1e-6) , winding of F_+-3/A over the closed circle 0 (forecast), 35% it is 1.

## Scoring (16:41 UTC)
1. Forecast 1 was wrong: r1ramp (as shipped) did not converge on sector 12 or 13 (25 min, no record; steps down to 8e-5 in r1 fail), not 3-8 min. Sector 12 cannot be moved off 0.2 at all at a useful step (Newton from a guess 3e-6 away in r1 crawls at weak-direction steps of 6e-5). Sector 13 side is ramped to 0.2 instead (my own ramp, tangent+Hermite guess in r1).

## 18:25 UTC: the first sector-13 ramps (no band check along the way) ended at r1 0.2 with the lower band not clear and no contour of the family giving the same root (the root moves by 3 to 7): they are not records of the family. Redone with a band check and a contour choice (root check) at every state (v2 files). Forecast: 1.5 h each, 3 in parallel (done about 20:00 UTC), 50% that one is blocked on the way (as sector 13 was at -1.1692, -1.2765, -1.3171).

## 19:03 UTC: 3 anchors ramped to 0.2 failed: 167 blocked at r1 0.2158, 155 at 0.2132 (no contour of the family with the same root and a clear band); sector 12 cannot be moved off 0.2 (Newton crawls at 6e-5 steps). Matched radius impossible. Replaced by one path with smooth r1 0.2 -> 0.22041 across the gap (every record is on it).
Real-edge test (hide the last w of one front, predict with both sides on that path): error at the new edge 6e-5 (w 0.005), 2e-4 (0.01), 2e-3 (0.02), 4e-3 (0.03): the planted stretches of sectors 11 and 13 (1e-6 at 0.10) do not carry over.
Forecast for the two-front walk (steps start at 0.004): 8 points per side, 6 min a point, 2 failed steps per side: both fronts within 0.02 by about 21:00 UTC; 50% that it stops earlier on an obstruction (no contour).

## Scoring at 20:50 UTC (all forecasts written before the runs)
1. Ramp of 8 records per side to 0.21, 3-8 min each: WRONG. r1ramp as shipped: no record in 25 min; sector 12 cannot leave 0.2; sector 13 ramps (my own, tangent+Hermite in r1) are blocked at r1 0.2163 (record 167), 0.2141 (155), 0.2129 (159): no contour of the family keeps the root with a clear band. No matched radius exists.
2. AAA/Hermite across 0.10 rad to 1e-6, 25% yes, width about 0.03: PARTLY. On planted stretches of sectors 11, 13: AAA g10 median 2e-6 at gap 0.10 (yes for half the stretches), Hermite h5 reaches 1e-6 at a gap of 0.035 (width 0.03: right). On the real edges it is 100 times worse (6e-5 at 0.005 into the gap).
3. Gap solved from both ends, 60% joined, winding 0: WRONG (not walked; no point accepted). The two-front walk (forecast 21:00, 50% earlier stop) stopped at the first step on both fronts: contour walls. Reading of the gap by interpolants: winding +1, not 0.
