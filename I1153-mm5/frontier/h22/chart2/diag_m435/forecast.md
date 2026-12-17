# Forecast, written before the runs (2026-12-17 05:06 UTC), t5's m435 diagnosis of the design's state 0 |F|

Basis: the three earlier designs (W13/W16/W19 `*_newchart`: |F| 3.417e-4, 3.954e-4, 5.183e-4; end rel 2.49e-5, 2.88e-5, 3.76e-5; margin 5.93e-4) and W58's design
(2.063e-3, 1.44e-4, 5.953e-4). |F| / end rel is 13.7, 13.7, 13.8, 14.3.
A difference between the inputs, found in the scripts before any run: the earlier designs were builds of a PREDICTED state (build_start.sh: cubic through Z1..Z4, `--delta0 quad
--hold_k 0 --z4`), the renewal's design is `--at_z1` (Z1 itself at its own D, no prediction). D1 as ordered (renew.sh's command at W19) is therefore not the input of
W19_newchart. I add D1b: the old recipe at W19 (states of W17, W16, W15, W14, build_start.sh's flags) with today's march_rn.py, to separate "code moved" from "mode differs".
Everything is built with march_rn.py of choptuik-1153r (b9e24d62, renew.sh's), venv-1274, 4 threads, nice 10, no controls (the gate-only numbers are wanted).

## Batch 1: D1, D1b, D3 (run together, 4 threads each)

| quantity | forecast | range |
|---|---|---|
| D1 (at_z1, W19) rc | 0 | |
| D1 state 0 \|F\| | 4e-4 | 1.5e-4 to 1.5e-3 |
| D1 end rel | 3e-5 | 1e-5 to 1e-4 |
| D1 \|F\| / end rel | 14 | 12 to 16 |
| D1 reproduces 5.183e-4 (within 1%) | P 0.15 | I expect a different value, since the input differs |
| D1 margin | 5.94e-4 | 5.5e-4 to 6.3e-4 |
| D1 plan steps in x -> in xi | 2431 -> 2068 (W19_newchart's) | x: 2380 to 2500; xi: 2000 to 2150 |
| D1b rc, and \|F\| 5.183e-4, end rel 3.76e-5 | P 0.85 that both print the same digits | |
| D1b npz cmp-equal to W19_newchart/build's | P 0.7 | code or an input file may have moved |
| D1 and D1b wall | 100 s each | 80 to 160 s |
| D3 (fblocks on the W58 design): block holding the largest \|F\| | a block of the tilted valley segment (its end or its matching to the next node), with the full 2.06e-3: P 0.6 | |
| D3: every other block's largest \|F\| | at most 1e-5: P 0.6 | a second block within 10x of the max: P 0.3 |
| D3: the max is at a node's own block, not the valley segment | P 0.25 | |
| D3: the max sits in the horizon block | P 0.15 | |
| D3 fblocks on W58's converged kept-chart state (control) | max 1e-27 to 1e-26 | |

Whole batch ends by 05:13 UTC (about 5 min).

## Batch 2: D2 (only after t5's word, since t5 orders a stop if D1 does not reproduce)

At_z1 designs at W30, W40, W50 (renew.sh's command, W58's design is the fifth point):

| point | state 0 \|F\| | range | end rel | steps in x -> xi |
|---|---|---|---|---|
| W19 (D1) | 4e-4 | 1.5e-4 to 1.5e-3 | 3e-5 | 2431 -> 2068 |
| W30 | 7e-4 | 3e-4 to 1.5e-3 | 5e-5 | 2600 -> 2050 |
| W40 | 1.1e-3 | 5e-4 to 2.5e-3 | 8e-5 | 2700 -> 2000 |
| W50 | 1.6e-3 | 7e-4 to 3.5e-3 | 1.1e-4 | 2800 -> 1930 |
| W58 | 2.063e-3 (done) | | 1.44e-4 (done) | 2839 -> 1895 (done) |

\|F\| / end rel stays 14 +- 1 (12 to 16) at every point: P 0.8. Smooth growth along the walk (no jump between neighbours of more than 2x): P 0.75.
Margin 5.9e-4 to 6.0e-4 at every point: P 0.9.
The reason I give for growth, from the logs and not tested: the old chart's x-plan grows with D while the new chart's xi-plan shrinks (x -> xi ratio 0.85 at W19, 0.67 at W58), so
the new chart's plan has fewer steps against the same march and the end mismatch rises. A test would be a build with the plan's step count fixed; none is ordered.

## Addendum, 05:06 UTC (after batch 1 started, before any of its results and before batch 2)

I read the walk's records after writing the tables above. The kept chart's stored plan has 2431 valley steps in x from W13 to W50 (records `steps_tilted`, `plan_steps_before`) and 2839
at W58 (after R4's replan); my batch 2 table's x steps for W30, W40 and W50 (2600, 2700, 2800) were wrong, and stay in the table as the forecast that was made.
Revised: x steps 2431 at W30, W40 and W50 (P 0.9); the xi step counts 1950 to 2150 at each (a guess; the x -> xi ratio at W58, 0.667, comes with a new R4 plan).
The old chart's own-plan steps, from the records (`own_plan_steps`, the plan the old chart needs for the converged state):
| folder | D | old chart margin_min | own plan steps | stored x plan |
|---|---|---|---|---|
| W13 | 3.0105 | 4.714e-4 | 1831 | 2431 |
| W16 | 3.01040625 | 4.494e-4 | 1913 | 2431 |
| W19 | 3.0103125 | 4.273e-4 | 1926 | 2431 |
| W30 | 3.00996875 | 3.452e-4 | 2116 | 2431 |
| W40 | 3.00965625 | 2.693e-4 | 2382 | 2431 |
| W50 | 3.00934375 | 1.921e-4 | 2725 | 2431 |
| W58 | 3.00909375 | 1.294e-4 | 3176 | 2839 |
The own plan overtakes the stored x plan between W40 and W50 (2382 against 2431, then 2725). A hypothesis I will check against D2: the design's end rel starts to rise when the
stored plan is shorter than the state's own plan on the old chart, since the new chart's plan is the stored one carried over (x -> xi). Not tested yet.

## Batch 1 scoring (05:08 UTC)

| item | forecast | observed | |
|---|---|---|---|
| D1 rc | 0 | 0 | hit |
| D1 state 0 \|F\| | 4e-4 (1.5e-4 to 1.5e-3) | 5.162e-4 | in range |
| D1 end rel | 3e-5 (1e-5 to 1e-4) | 3.75e-5 | in range |
| D1 \|F\|/end rel | 14 (12 to 16) | 13.8 | hit |
| D1 reproduces 5.183e-4 within 1% | P 0.15 | 5.162e-4, 0.4% below; end rel 3.75e-5 against 3.76e-5; but not equal, and the xi plan differs | I gave it 0.15 and it came inside 1%: a miss |
| D1 margin | 5.94e-4 | 5.9400e-4 | hit |
| D1 plan steps | 2431 -> 2068 (xi 2000 to 2150) | 2431 -> 1695 | miss: I took the earlier designs' count |
| D1 wall | 100 s (80 to 160) | 77 s | miss, low |
| D1b prints 5.183e-4 and 3.76e-5 | P 0.85 | both, and 2068 steps, B2 5.66e-10 | hit |
| D1b npz cmp-equal | P 0.7 | not byte-equal: zh, zl bit-equal, meta differs | miss as stated (cmp reads the meta), arrays hit |
| D1b wall | 100 s (80 to 160) | 88 s | hit |
| D3 largest block | the tilted valley segment: P 0.6 | block 7, the tilted segment's matching to node 7, the whole 2.063e-3 | hit |
| D3 every other block at most 1e-5 | P 0.6 | at most 4.7e-30 (Delta row 1.4e-28) | hit |
| D3 control max | 1e-27 to 1e-26 | 1.359e-28 (the Delta row; block 7 4.2e-30) | miss, low |
My addendum's hypothesis (end rel rises when the stored plan is shorter than the own plan) is not supported by D1 and D1b: the same chart and the same x plan with 1695 and 2068 xi steps give end rel 3.75e-5 and 3.76e-5.

## Batch 2 and D4 (t5's m436), written 05:10 UTC before either starts

Order: D2 (at_z1 builds at W30, W40, W50, 4 threads each in parallel, then fblocks.py on each; I also read fblocks on D1's npz at W19, which is no new build), then D4 right after D2's short report.
D2 table forecast: the one at the top of this file and its addendum (x steps 2431, xi steps 1950 to 2150: now a guess made after D1's 1695, so I widen it to 1600 to 2200).

| D2 quantity | forecast | range |
|---|---|---|
| builds rc 0 at W30, W40, W50 | P 0.95 | |
| state 0 \|F\| W30 / W40 / W50 | 7e-4 / 1.1e-3 / 1.6e-3 | as in the table above (W30 3e-4 to 1.5e-3, W40 5e-4 to 2.5e-3, W50 7e-4 to 3.5e-3) |
| \|F\| / end rel | 14 at each | 12 to 16, P 0.8 |
| fblocks block 7 max = the whole state 0 \|F\| at each | P 0.95 | every other block at most 1e-27 |
| f1 top-band share of block 7 | 1.000 at each | at least 0.9 at each: P 0.6 |
| W19 (D1's npz) block 7 and f1 share | block 7 = 5.162e-4, f1 share at least 0.9: P 0.7 | |
| batch wall | 100 s per build (80 to 160), fblocks 20 s | batch ends by 05:15 |

D4 (solve of the W58 design npz, renewal's flags: tol 1e-26, min_cut 0, gate 3 calls / 1e-3, it_max 8, chord_from 1e-5, chord_max 30, 10 threads, nice 10, tag diagD4):
the trials W13/W16/W19 _newchart (starts at 3.4e-4 to 5.2e-4) took 1 Newton call and 8 chord steps and ended at 1e-27 (W19: 1.14e-27, 2263 s at load 20 to 30).

| D4 quantity | forecast | range |
|---|---|---|
| converged, reason tol or floor, max\|F\| at most 1e-26 | P 0.8 | the other 0.2: gate or it_max |
| Newton calls | 1 | 1 to 2 (P 0.85 for 1 or 2) |
| \|F\| after call 1 | 1e-6 | 1e-9 to 1e-4 |
| chord steps | 8 | 4 to 14 |
| final max\|F\| | 5e-27 | 1e-28 to 2e-26 |
| wall (idle machine, load about 5) | 1700 s | 1100 to 2800 s; the plan has 1895 steps against 2839 on the old chart |
| Delta on the new chart minus Delta_old(W58) = 2.0499356811051292138 | +5.5e-9 | 3e-9 to 1.2e-8; P 0.7 inside 2.2e-9 to 9.2e-9 |
| fblocks on the converged state: block 7 max | at most 1e-27 | |
| same on the old-chart W58: block 7 4.2e-30 (batch 1) | | |
Ends about 05:50 UTC if started at 05:20.

## Batch 2 scoring (05:13 UTC)

| item | forecast | observed | |
|---|---|---|---|
| builds rc 0 | P 0.95 | rc 0 at W30, W40, W50 | hit |
| state 0 \|F\| W30 / W40 / W50 | 7e-4 / 1.1e-3 / 1.6e-3 | 8.550e-4 / 1.142e-03 / 1.645e-03 | all in range; W40 and W50 within 4%, W30 22% high |
| \|F\|/end rel | 14 (12 to 16) | 13.9, 14.1, 14.2 | hit |
| xi steps | 1600 to 2200 | 1742, 1683, 1818 | hit |
| x steps | 2431 (P 0.9) | 2431 at all three | hit |
| margin | 5.9e-4 to 6.0e-4 (P 0.9) | 6.054e-4 (W30), 5.964e-4, 5.954e-4 | W30 above the range |
| block 7 max = the whole state 0 \|F\| at each | P 0.95 | yes at W19, W30, W40, W50 | hit |
| every other block at most 1e-27 | | at most 2.5e-27 (W50 block 6, the converged state's own residual) | slight miss |
| f1 top-band share at least 0.9 at each | P 0.6 | 0.987 (W19), 0.914, 1.000, 0.973 | hit |
| W19 block 7 5.162e-4, f1 share at least 0.9 | P 0.7 | 5.162e-4, 0.987 | hit |
| growth smooth, no jump above 2x between neighbours | P 0.75 | 1.66x, 1.34x, 1.44x, 1.25x over 11, 10, 10, 8 points | hit |
| batch wall | 100 s per build (80 to 160), ends by 05:15 | 80 to 84 s, ended 05:12:22 | hit (builds near the low end) |

## D4 scoring (05:42 UTC)

| item | forecast | observed | |
|---|---|---|---|
| converged | P 0.8 | yes, reason tol | hit |
| Newton calls | 1 (1 to 2) | 1 | hit |
| \|F\| after call 1 | 1e-6 (1e-9 to 1e-4) | 1.93e-06 | hit |
| chord steps | 8 (4 to 14) | 9 | hit |
| final \|F\| | 5e-27 (1e-28 to 2e-26) | 5.18e-27 | hit |
| wall | 1700 s (1100 to 2800) | 1718 s | hit |
| Delta_new - Delta_old(W58) | +5.5e-9 (3e-9 to 1.2e-8; P 0.7 inside 2.2e-9 to 9.2e-9) | +3.446e-8 | MISS: 6.3x my value, 2.9x above my range's top, 3.7x above O2's top |
| block 7 at most 1e-27 on the converged state | | 6.58e-28 | hit |
| end time | about 05:50 | 05:41:26 | hit (started 05:12:48, 8 min before my guess) |

The delta miss: I took the W13 and W19 offsets (+4.4e-9, +4.5e-9) as the scale and expected slow growth. The offset at W58 is 7.7x W19's. Those two come from different builds (predicted-state designs solved at W13/W19, and at_z1 design solved at W58), so the growth rate along the walk is not established by two points.
