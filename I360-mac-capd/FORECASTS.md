# Forecasts, each written before its run (UTC)

## V1, 2026-12-22 03:05: M = 5, the first ray leg (|u| 405 -> 378.36), capd_flow c0 at #189's settings
128 bits, order 32, tol 1e-26, from I38-macm3's start set. Bar: `flow_io.py b1` PASS (39 of 39 overlap). Forecast: 10 to 11
steps, about 100 CPU s, radius 2.60e-18 as capd_m5's, 39 of 39 inside. Control: `--mutate=sign` must miss.
Scored: PASS, 39 of 39 overlap and inside; 12 steps (MISS, 10 to 11), 178 CPU s (MISS, 100), radius 2.604e-18 as capd_m5's.
A free-list allocator then cut the CPU time by 32% (79.2 to 53.7 s on 5 steps) with the same output bits.

## P1, 2026-12-22 03:13: M = 7, row 21's arc in double precision (order 20, tol 1e-17), from the arb ray's stored set 21
Bar: `flow_io.py b1` PASS (every component overlaps at all 14 stops). Forecast: about 150 steps, 2 to 4 CPU s each; radii within
a factor 3 of the stored ones, since the set (3.5e-9 at the start) is 1e6 times double's rounding; it may fail at the last
stops, where the stored box is 0.38 wide. Mutation: --mutate=sign must miss.

## V2, 2026-12-22 03:18: the box method end to end at M = 3, where the zero is certified (I1155-dh370/final/A_M2_box_M3_1e-8.json)
X' = 1e-16 (outer), 1e-6 of it (inner), 128 bits, order 40, tol 1e-28, start data from fixed_point_M_b.py. Bars: (a) `box_test.py at`
at |xi| = 0.076: all components overlap; (b) `end`: state and derivative columns overlap the stored centre set at xi_1 = 0.3;
(c) `zero`: the Krawczyk test passes. Forecast: a and b pass; c passes with centre and slope terms under 0.1; about 60 steps,
10 CPU s each. Controls: --mutate=sign must miss at (a) or (b) and fail (c).
Scored P1 (2026-12-22 03:24): the bar PASSES (see m7/row21_double.json), the radius forecast is a MISS: double's radii are up to 2e6
times the stored ones, so the comparison is weak at the last stops.

## P2, 2026-12-22 03:24: the same arc at 128 bits, order 30, tol 1e-24
Bar: `flow_io.py b1` PASS. Forecast: radii within a factor 3 of the stored ones at every stop, 55 to 65 steps, 20 CPU s each.

## P3, 2026-12-22 03:32: M = 7, the first leg of the box path (|xi| 0.0545 -> 0.056 at 5 pi/16), X' of h = 1e-20
c1 at 128 bits, order 32, tol 1e-28; then the centre alone, c0 at 160 bits, order 39, tol 1e-34. Bar: `box_test.py at` PASS against
the lateral solution's enclosures at |xi| = 0.056 (fixed_point_M_b.py, a contraction of its own there): state and all 8 columns.
Forecast: 8 to 14 steps, 25 CPU s each (c1) and 35 (c0); radii of the derivative columns below 1e-14.
Controls: --mutate=sign and --mutate=eps:2.000000001 on the same leg must miss.

## P4, 2026-12-22 03:32: the whole box path in double precision (c1, order 20, tol 1e-17)
Forecast: the run fails or ends with derivative radii above 1, so no Krawczyk test: double's rounding (1e-16) grows by about 1e12
on the arc |u| = 44.4, and the derivatives' excess is that error times a second derivative of up to 1e7.

2026-12-22 03:40: V2 and P2 were stopped before any comparison (stopped/) and are started again, for speed only: each stop
restarted CAPD's step control and cost about 5 short steps, so capd_flow now keeps one solver per leg. The orders move to about
log(1/tol)/2, where N^2 / tol^(1/N) is least. V2 now runs at order 30 (tol 1e-28, as before). P2 runs at order 24 and tol
1e-20, the settings proposed for the full covering. P2's bar is unchanged; its forecast is now 110 to 130 steps, 13 CPU s each, and radii
up to 20 times the stored ones in the worst component and within a factor 3 in the largest.

2026-12-22 03:47: P2 stopped again after its first stop (stopped/2): its radius there was 1.6e-8 against 6.9e-9 stored, with CAPD's
own remainder at 7e-20, so the excess was not rounding. CAPD folds the parameter part C r0 into a box when r > 20 r0, and r0 (2e-14) is
far below |C r0| (3.5e-9). The start set now carries |C| of order 1. Bar and forecast of P2 unchanged.

## P5, 2026-12-22 03:50: the ray's first leg (|u| 528 -> 501.36) and row 0's first 4 stops, from the stored start set 0, P2's settings
Bar: `flow_io.py b1` PASS on both. Forecast: radii within 1% of the stored ones; steps of 1.5 to 3 in |u|, 13 CPU s each. The step sizes
give the full set's time.

Scored P2, 2026-12-22 04:29 (m7/row21_mp.json): PASS, 714 of 714 overlap at 14 stops; every midpoint within 3.6e-15 of the summed radii.
115 steps (hit), 15.0 CPU s each (13 forecast, miss), largest radius up to 4.2 times the stored one (3 forecast, miss at the last six stops) and worst
component 139 times (20 forecast, miss). Controls, in double to the first disc: sign misses 50 of 51, eps:2.000001 misses 43 of 51.

Scored P3, first part, 2026-12-22 05:10 (m7_box/leg1_c1.log, box_test.py at): PASS, state 51 of 51 and derivatives 408 of 408; 10 steps (hit),
95 CPU s each (25 forecast, miss), derivative radii 4.4e-18 (hit). Scored P5: PASS; ray leg 51 of 51, row 0's head 204 of 204; steps of
2.05 and 2.29 in |u| (hit), 15 CPU s each (13 forecast), worst radius ratio 1.02 and 1.32 (1.01 forecast, miss).

## Scales, 2026-12-22 05:10
The M = 3 point run's radius grows by 2e15 over the path in double. It is wrapping, not dynamics: scaling V by 1/8 and c by 128 inside
the integrator cuts the end radius from 0.45 to 3.8e-4 and the steps from 217 to 181 (m3_box/scales/). Row 21 at M = 7 is tried next, in
double; forecast: at least 10 times narrower at the last disc than without scales (1282).

## V3, 2026-12-22 05:11: the scales at M = 3 against the stored enclosures (t5's rule: 30 minutes, else the pilots' settings stay)
Scales --kv=0.125 --kc=128. (a) The centre alone at 128 bits, order 30, tol 1e-28, against the stored centre state at xi_1 = 0.3; (b) the
C^1 run in double, against the stored derivative columns there. Bar: `box_test.py end` PASS. Forecast: both pass; the end radius of (a) 4e-16.

Scored V3 (a), 2026-12-22 05:34 (m3_box/point_k.log): PASS, 27 of 27 overlap, all inside; end radius 5.1e-17 (4e-16 forecast), 211 steps, 756 CPU s.
With the C^1 run without scales (c1.log): the 108 derivatives overlap, and the Krawczyk test passes at arc8 and at xi_1 = 0.3
(slopes at most 0.021 and 0.069). The scales are kept: --kv=0.125 --kc=128 in run_full.py.
Row 21 at M = 7 in double with them: 714 of 714 overlap, largest radius 1.01 (1282 without; forecast at most 128, hit), 109 steps (166 without).

M = 7 box path, centre alone, in double with the scales (m7_box/point_double_k.log): 229 steps, radius 0.54 at the end, 51 of 51
overlap the stored centre state at xi_1 = 0.15. Error growth from the start: about 5e15 times the unit roundoff.

Scored V3 (b), 2026-12-22 05:40 (m3_box/c1_k_double.log): PASS, 108 of 108 derivatives overlap at xi_1 = 0.3; with the centre in 128 bits the Krawczyk
test passes at arc8 (slopes at most 0.015) and at 0.3 (0.27), although this C^1 run is in double (168 CPU s).

## P2b, 2026-12-22 05:40: row 21 at M = 7 in 128 bits with the scales (order 24, tol 1e-20)
First to arc21_1, the stop the Linux machine repeats (kit/pilot_mac.log), then to the end. Bar: 714 of 714 overlap.
Forecast: 75 to 95 steps, 15 CPU s each, largest radius within a factor 1.5 of the stored one at every stop.

## S1, 2026-12-22 05:40: the C^1 box path at M = 7 in double, with the scales and X' of h = 1e-14 (w/h = 1e-6, 1e-7, 1e-8)
A scout, not a certificate: the derivative columns' radii are then mostly h times the second derivatives (440 h at |xi| = 0.056), so the
Krawczyk slopes at the end scale with h and give the h of the run on dh370. No bar. Forecast: slopes at the end between 1e2 and 1e10.

## Width rule, 2026-12-22 06:10, set after 10 stops of P2b (commit b0d88cfc)
A stop agrees when every component overlaps and no radius is above twice the stored one; else it reads "overlap only". The pilots and both
mutations, replayed, are in width_rule/.

## P5b, 2026-12-22 06:10: row 0's first 4 stops with the scales, the covering's settings
Bar: 204 of 204 overlap. Forecast: all 4 stops agree by the width rule, largest ratio of radii below 1.05 (1.32 without the scales), 26 to 34 steps.

## V1b, 2026-12-22 06:11: M = 5's row 17 in 128 bits with the scales, from the stored set at |u| = 23.46 (order 28, tol 1e-24)
The driver's test on M = 5 (ray, rows 16 and 17) was in double: 40 of 40 stops overlap, and none agrees by the width rule, since the M = 5 sets
are 2e4 times narrower than M = 7's and double's rounding fills them. Bar: 10 of 10 stops agree. Forecast: they do, largest ratio below 1.2; 55 to 70 steps.

Scored P2b, 2026-12-22 06:17 (m7/row21_mp_k.json): PASS, 714 of 714 overlap and 14 of 14 stops agree; largest ratio of radii 1.757 (at arc21_11; 1.012 up to arc21_10); 100 steps (75 to 95 forecast,
miss), 14.4 CPU s each (hit), 1443 CPU s; largest radius 0.393 against 0.382 stored. Peak memory in m7/row21_mp_k.err.

## Box settings, model, 2026-12-22 06:21
The centre run in double at M = 7 ends with radii that Y maps to 1.2e5 (A) and 6e-2 to 4e-4 (outer) at an effective error of 7.5e-16 (the M = 3
runs give that level: 3.76e-4 in double against 5.09e-17 at tol 1e-28). At M = 3 the C^1 slopes for X' of 1e-16 (0.069) and for double's rounding
(0.27) are alike, so X' acts like an error of its own size. S1's radii at the end, scaled by h, then give the slopes at M = 7.
Proposal, to be checked against S1: h = 1e-28 with w/h = 1e-6, 1e-7, 1e-8; C^1 at 128 bits, order 35, tol 1e-30; centre at 208 bits, order 60, tol 1e-52.

Scored P5b, 2026-12-22 06:27 (width_rule/row00_scales.txt): 204 of 204 overlap, 4 of 4 stops agree, ratio as printed there; 27 steps (hit), 13.6 CPU s each.

## P6, 2026-12-22 06:37: the box path's first leg with the settings proposed for the full run (box2/)
X' of h = 1e-26 (w/h = 1e-6, 1e-7, 1e-8). The scout's slopes at arc4 and arc5 (24 and 150 for X' of 1e-14, growing 6 times per arc stop) give
about 1e5 at xi_1, so 1e-7 at 1e-26 if they scale with X', and at most 0.02 if they came from double's rounding alone.
Centre: 192 bits, order 58, tol 1e-50. C^1: 128 bits, order 35, tol 1e-30. Bar: box_test.py at PASS. Forecast: 8 to 10 steps each, 90 CPU s
per step for the centre and 115 for the C^1 run.

Scored S1, 2026-12-22 06:40 (m7_scout/, slopes.py): the slopes at xi_1 are 2e9 to 6e9 (forecast 1e2 to 1e10, hit) for X' of 1e-14, and the state's radius is 0.70 there.
At worst all of it is double's rounding (7.5e-16), so an X' of h gives slopes below 6e9 h / 7.5e-16: 8e-2 at 1e-26 and 8e-4 at 1e-28.
P6 changed before it started: h = 1e-28 and, for the centre, order 60, tol 1e-52. Forecast for the end of the full run: slopes below 1e-3 to 1e-2 and
|Y J(0)| below 1e-2 of the widths, so the Krawczyk test passes.

Scored V1b, 2026-12-22 06:42 (width_rule/m5_row17.txt): bar MISSED. 390 of 390 overlap, but 1 of 10 stops agrees; ratios to 92 from the first stop on, with
CAPD's own remainder at 4e-22. Cause: start6b1 handed CAPD the box of the stored set's Q q. At M = 5, |u| = 23.46, Q q is 8e-13 long and 1e-22
thin, so its box is a far larger set. (At M = 7, |u| = 45.54, the box is 4e-15 against 3.5e-9 of parameter spread, and row 21 is not affected.)

## V1c, 2026-12-22 06:42: V1b from the stored set in its own frame (start6b1 --frame: B = Q, r = q)
Bar: 10 of 10 stops agree. Forecast: they do, largest ratio below 1.5.
V1c's rule, written at 2026-12-22 06:47 before any stop was read: the covering's own rule, at each of the 10 stops all 39 components overlap and no radius is
more than 2 times the stored one. The cause given above for V1b's miss is a hypothesis until V1c ends; a miss here disproves it.

## H1, 2026-12-22 06:48: the covering's own handoff at M = 7, on the row where the error part is widest (row 21)
From the stored set 20 in its frame: the ray's leg to |u| = 45.54 with the covering's settings, saved; the saved set loaded and saved again (the two files
must be equal); then row 21 to its first disc from the saved set. Rule: the covering's (overlap, ratio at most 2) at ray21, arc21_0 and arc21_1.
Forecast: all three agree, ratio below 1.1.

Scored V1c, 2026-12-22 07:00 (width_rule/m5_row17_frame.txt): PASS, 10 of 10 stops agree, 390 of 390 overlap, largest ratio 1.195 (forecast below 1.5, hit).
So V1b's miss came from the box start6b1 put around the stored set. That conversion is kept as --mutate=box (width_rule/m5_row17_box.txt, exit 5).
Scored P6's centre leg (box2/leg1_point.log): 6 steps (8 to 10 forecast, miss), 100 CPU s each (90 forecast), radius 9.1e-52 at |xi| = 0.056.

Scored H1, 2026-12-22 07:06 (width_rule/h1_*.txt, handoff.txt): the saved set, loaded and saved again, is identical; ray21, arc21_0 and arc21_1 agree, largest ratio 1.005
(forecast below 1.1, hit). CAPD's own error part at |u| = 45.54 is 3.9e-16 long, and its box is at most 5.7e-5 of the parameter part.

Scored P6, 2026-12-22 07:12 (box2/leg1_at.txt): PASS, state 51 of 51, derivatives 408 of 408. C^1 leg: 6 steps, 117 CPU s each (115 forecast, hit), peak memory in box2/leg1_c1.err.

## B1, 2026-12-22 07:12: the box path in full, for dh370 (run_full.py at b0d88cfc, --parts=controls,box)
Rule: box_test.py's Krawczyk test at arc8 (xi_1 = 0.15) passes: K inside X' in all 8 coordinates; no stop misses. Forecast: PASS, |Y J(0)| below 1e-2 of each
width, slopes below 1e-2 (from the scout, scaled; not a bound). Steps: 200 +- 30 for each run (the scout's 229 in double, times 6/7 as on the first leg).
CPU at the Mac's speed: controls 0.4 h, centre 5.6 h, C^1 run 6.5 h.
