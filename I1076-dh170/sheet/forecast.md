# Forecasts (registered before each run; clock: date -u)

## Item 2 diagnostic (written 2026-12-22 23:5x UTC)
Run: `sheetcount.py diag`, rows wf 0.23154321 and 0.24404321, L root of A 3.7873456 followed both ways, step 0.008 halved to 2e-4, 2 processes.
- Time: 40 min wall (range 25 to 90). About 12 points per direction per row, ~90 s each.
- Result, one of: (a) fold, det J_3 goes through 0 or its smallest singular value falls by >100x at an end: 20%; (b) singular locus, max|Y| of the path grows >10x (or the solve hits the rhs bound) at an end with det J_3 regular: 30%; (c) neither, the root just has no value at an end (noise3 / non-convergence) with det J_3 and max|Y| regular within 10x of the start: 50%.
- Both rows end west and east between 0.03 and 0.06 from A0: 60%.

## Items 3-4 forecasts (written 2026-12-22 23:35 UTC, before the runs)
Selftest (written and run before this entry): planted cases pass, and each of nearest, nocontinuity, noaccept, sheetmix exits 1 (forecast 90%; it did).

**repeat (the six two-root points of A 3.7873456, both sheets, from each sheet's own gap point, walk step 0.0125):**
- time: 12 to 14 points of about 1 min, one process, 15 min (range 8 to 40).
- result: both roots at all six points within 1e-4 of the map (80%); one point fails because the walk loses the sheet or has no value (20%; most likely the R root at wf 0.21904321 where F_3 moves 0.03 per 0.0125, or L at 0.25654321).

**chain (known zero to the NW corner and along the box's north and west edges, step 0.05):**
- time: 30 to 35 points, 40 min on one process (range 25 to 120).
- result: the chain arrives at the NW corner on the R sheet (65%), on the L sheet (10%), loses the sheet or has no value somewhere on the way (25%).

**NW on the R sheet (null control):** 211 points in the old run; continuity bisection adds points. 2 processes: 2 to 3 h (range 1.5 to 6).
- result: resolved, winding 0, no zero: PASS (70%); unresolved because a corner has no anchor or a sheet break (20%); FIRES (nonzero) 2%; other 8%.

## Item 2 scored (00:25 UTC 23 Dec, run 23:23 to 00:25, 62 min against forecast 40, range 25 to 90: in range)
Both rows: the + end is "no value" (row 0.2315 at A 3.84560, 0.0583 from A0; row 0.2440 at 3.81860, 0.0313); the - side reaches amax 0.1 (A 3.6913) with no end. Forecast "both rows end between 0.03 and 0.06": MISSED for the - side (the L root runs on past 0.096). det J_3 never changes sign; smin/smax falls 0.23 to 0.004 (row 0.2315) and 0.33 to 0.02 (row 0.2440) toward the + end; max|Y| flat at 1.4 to 2.1. Fold 20 / singular 30 / neither 50: reading is a fold (J_3 nearly singular, integration regular), forecast low.

## repeat scored (00:49 UTC 23 Dec; run 00:27-00:46 plus 00:46-00:49 after two walk fixes, 25 min against 15, range 8-40: in range)
8 of 8 comparisons PASS (|diff| 4e-13 to 2.7e-12, where the forecast was 1e-4; both roots at all six points: forecast 80%, hit on the third run). Control --mutate=swap exit 1 (all 8 FAIL, 4e-2 to 6.6e-2). Two real bugs found first: walk did not solve the anchor at its start, and walk did not re-solve a point rejected earlier (R sheet wf 0.21904321).

## chain scored (01:50 UTC 23 Dec; 00:56-01:50 = 54 min against 40, range 25-120: in range)
Chain from the known zero (A 2.7264759, wf 1.015603095, F_3 stored at xi1 0.2 as seed; the first try, 0.05 in A away with the formula seed, had no value and was dropped) reaches the NW corner (3.6623456, 0.30654321) in 28 points and (3.7873456, 0.30654321) in 3 more, both single-root points (distance to map roots 7e-14 and 3e-14). At (3.7873456, 0.25654321) it lands on the R root (1.5e-13; L root 0.0657 away). Forecast R 65%, L 10%, lost 25%: R, hit. One path only, steps at most 0.05, one rejection at the last step.
NW run started 01:50 23 Dec, unit i1076nw

## NW on R, run 1 scored (03:44 UTC; 01:50-03:44 = 114 min against 2-3 h: in range)
winding -2.8e-16, leaf sum 0, 0 zeros, 40 leaves, 201 points, status UNRESOLVED: the acceptance rule (0.5 jump + 1e-3) rejected 2 points (A 3.7560956 wf 0.30654321, dist 0.0129 vs tol 0.0118; A 3.7639081 wf 0.26591821, dist 0.0016 vs 0.0012) that sit smoothly on the sheet (curvature of F_3 over the piece); 12 edges unresolved around them. Forecast PASS 70%, unresolved 20%: unresolved. The rule is replaced by min(0.03, 0.75 jump + 3e-3) (below the 0.034 gap of the two roots); run 2 re-solves those two points in boxNW2.

## NW on R, run 2 scored (03:53 UTC; 8 min, cached points reused)
Still unresolved, same winding and leaf sum. The point A 3.7560956 wf 0.30654321 was rejected again, by a different hint: a mean of neighbours in two dimensions (seed -0.4842, tolerance 0.0055 from spread), not a bisection midpoint. Its F_3 (0.0014886 - 0.4756384i) equals the corner pass's value to 1e-13 and the chain's at A 3.7623 is -0.4765: it is on the sheet. Rule changed again: a mean-seeded point is checked against TOL_MAX 0.03, below the 0.034 gap of the two roots. Run 3 in boxNW3 re-solves it.

## NW on R, run 3 scored (03:57 UTC; null control PASSES)
resolved, boundary winding -2.8e-16 (0), leaf sum 0, 0 zeros, 40 leaves, 213 points, 0 rejected, 158 s on cached points (run 1 6859 s + run 2 488 s + run 3 158 s). The old recount of NW (nearest-seed rule) had 40 leaves and 211 points, winding 0. Forecast PASS 70%: hit after two acceptance-rule corrections (listed above). 199 of the 213 points were accepted under the stricter rule of run 1, so the looser rule did not change their acceptance.

## SW and SE on R then L (written 04:00 UTC 23 Dec, before the run; unit i1076low, 2 procs, out boxS0)
R SW: corners all anchored, so the count runs. Time 3-8 h (range 2-12; the design: 600 to 1600 solves at 40-60 CPU s over 2 procs). Result: resolved with winding 0 and no zero 40%; resolved with a zero 10%; unresolved at an edge with "sheet break" or "no value" 50% (the south edge has no value near A 3.7248).
R SE: unresolved at a corner or edge (east edge has no value at wf 0.21904 and 0.23154): 90%.
L SW: unresolved (the west corner (3.6623, 0.2065) has no L-type value): 80%. L SE: unresolved 85%.
Total wall 6-16 h; the cap is 13:20 UTC, so L may not finish: the order R SW, R SE, L SW, L SE.

## Rule changes after t5's condition (04:03 UTC 23 Dec)
Unit i1076low was stopped after 2 points to change the code (cache kept). TOL_MAX 0.03 -> 0.02. A point that lands beyond its tolerance is now reached again by a walk (sheetcount.walk, steps halved until each lands within 0.01 of its prediction) from the nearest valued point within 0.1; if the walk fails it stays rejected. Accepted hints are logged (CACHE.acc: dist, tol, jump), and the box json records max_edge_step, max_hint_dist and the accepted points beyond the old limit 0.5 jump + 1e-3. New selftest `refine` (planted bump 0.03 in the L root), mutation `norefine` exits 1.
NW4: NW on R again from run 1's cache with the 2 rejected rows removed, under the final rules, to count the points accepted only by the new rule. Forecast: resolved, winding 0, 0 zeros (80%); 5 to 15 new points, 10 to 25 min on 2 procs. Then the SW/SE run follows in the same unit.

## NW4, R SW and R SE scored (05:42 UTC 23 Dec)
NW4: resolved, winding -2.8e-16, 0 zeros, 40 leaves, 213 points, 0 walks needed, 633 s: forecast hit (80%; 10 to 25 min). R SW: unresolved, 2400 s (forecast: unresolved at an edge 50%; time 3-8 h MISSED, the loop breaks early so the count stops at the root cell). R SE: unresolved, 2682 s (forecast 90%, hit; time missed likewise). Both break at the same two places: the corner (SW: A 3.7248 wf 0.20654, no value, "continuation lost S3's zero"; SE: A 3.9123 wf 0.23154, no value, integration bound 2.4e6) and a sheet break on the shared edge A 3.7873456 near wf 0.2398 (F_3 steps by 0.048 over 6e-6, the root gap). 
Stopped unit i1076low2 in L SW (cache kept) to use the 8 threads t5 allows: L SW and L SE as two units, procs 4 each, nice 10. Forecast: both unresolved (80%, 85%), 30-90 min each.

## L SW, L SE scored (06:10 UTC 23 Dec)
Both UNRESOLVED (forecast 80% and 85%, hit), 1502 s and 1112 s. L SW: no value at the corner A 3.7248 wf 0.20654 and a sheet break on A 3.7873456 at the top corner wf 0.25654 (step 0.0657: the L root and the R root there). L SE: no value at A 3.9123 wf 0.23154 and a rejected point at A 3.8498 wf 0.25654 (refinement walk did not reach it).
Reading of the R SW/SE break at A 3.7873456 wf 0.23987 (from the cache): below it the "R" pass holds the L root's values (-0.042-0.489i; the corner (3.7873, 0.20654) has one root, of L type, and anchors that pass), above it the R root (0.0003-0.5118i). So the R pass seeded from the south corner followed L. Whether the R root exists below wf 0.21904 is tested by a walk from the R root at (3.7873456, 0.21904321) down to wf 0.20654321 (unit i1076walkS, 2 procs, h 0.003125; forecast: 12 points, 10 to 25 min; the R root reaches 0.20654 with 40%, ends in between 60%).
NE on R next (unit i1076NE, 6 procs, nice 10): forecast resolved with winding 0 and no zero 55%, unresolved at the east edge 45%; 30 to 90 min.
NE on R: not run, its corner (3.9123456, 0.30654321) has no anchor (no root in the map's files); recorded as unresolved at the corner.

## Walk of the R root south on A 3.7873456, scored (06:14 UTC 23 Dec)
The walk from (3.7873456, 0.21904321) to 0.20654321 REACHED, 5 points, 3 min: F_3 at 0.20654321 is 0.022307 - 0.598465i, a second root there; the map's one root at that point (-0.01725 - 0.50118i) is the L root. Forecast "reaches 40%": hit. So the R pass of SW and SE was anchored on the L root at that corner (the map's one root), which is why it ran onto L and broke at wf 0.23987. Reruns with the R root as the anchor (--anchors_extra diagR/anchors_R.json), fresh cache boxS1: R SW and R SE, 4 procs each, nice 10 (units i1076RSW, i1076RSE). Forecast: R SW: south edge of the west half has no value at A 3.7248 (continuation lost its zero in the first run) so unresolved at that corner 55%, resolved 30% (winding 0 or one zero), other 15%; R SE: unresolved at the east corner A 3.9123 wf 0.23154 90%. 20-60 min.

## R SW and R SE with the R anchor, scored (06:36 UTC 23 Dec)
Both UNRESOLVED (R SW forecast 55% at the south corner, hit, 1133 s; R SE 90%, hit, 1256 s). The break at A 3.7873456 is gone. R SW: no value at (3.7248456, 0.20654321), "continuation lost S3's zero". R SE: the same kind of point at (3.8498456, 0.20654321), and the east corner (3.9123456, 0.23154321) beyond the integration bound.
Next: two walks along the south edge wf 0.20654321 on the R root, west from A0 and east from the west corner 3.6623456, h 0.0125, to see where the root ends (units i1076wwest, i1076weast, 3 procs each). Forecast: both stop short of A 3.7248 (the solve fails there): 65%; they overlap and meet 20%; other 15%. 10 to 25 min.

## South-edge walks scored (07:02 UTC 23 Dec)
The R root at wf 0.20654321 ends in both directions: west from A0 it is valued down to A 3.7394940 (F_3 -0.00768-0.51444i), east from A 3.6623456 up to A 3.7076581 (-0.01230-0.53613i); no valued point and no step above 1e-4 in A between 3.7077 and 3.7395 (gap 0.032), "continuation lost S3's zero" except one integration-bound failure. Forecast "both stop short of 3.7248": hit in kind (65%). R is real times a fixed direction (imag/real 3.8 to 4.2) along the edge and changes sign between A 3.73949 (40716+170628j) and 3.73969 (-42633-171k).
Next: jac_stats (det J_3, smin/smax) at the valued points nearest the gap on both sides (unit i1076jac, 8 procs, 12 points x about 2 CPU min): forecast det J_3 keeps its sign and smin/smax falls toward the gap on both sides (as in the L-root diagnostic) 65%; det changes sign 15%; flat 20%. 5 to 10 min.
