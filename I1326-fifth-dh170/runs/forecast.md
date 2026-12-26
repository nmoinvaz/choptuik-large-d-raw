# Forecasts, I1326-fifth-dh170 (times UTC)

## F1 2026-12-25 16:09 stage 0, hp build (LTO off, 16 codegen units, 3 jobs, nice 15, beside t5cutall3)
Forecast: 20 to 45 min (the fourth's Mac build took 37 min), cargo target under 2.5 GB, peak memory under 9 GB.
The stored state of D 46 on 48 points (grid_5/D46.npz) gives its stored Delta 1.902511965877 to 1e-9.

## F2 2026-12-25 16:11 the fifth's curve, harmonics and time (before any solve of mine)
Inputs: hp/data/solutions_all_D.csv rows 45 to 54 (9 rows, mostly 32 points, error 3e-6; rms misfit of the fit 9e-7 at
degree 3, 8.6e-7 at degree 4); scripts/forecast_s5.py. Degree 5 follows the noise and is not used.
| D | Delta of the fifth, degree 3 to 4 | the fourth (48 points) | fifth minus fourth |
|---|---|---|---|
| 40 | 2.008 +- 0.003 | 1.96786 | +0.040 |
| 35 | 2.127 +- 0.005 | 2.06710 | +0.060 |
| 30 | 2.295 +- 0.015 | 2.20196 | +0.093 |
| 25 | 2.56 +- 0.05 | | |
The +- are my guesses of the error of the extrapolation, not bounds. The fifth's slope in 1/(D - 2) is 29.4 at D 45 and
33.8 at D 30 (degree 4); the fourth's is about 25 at D 45.
Harmonics of p1 at D 46 (grid_5/D46.npz.jsonl), h(k+2)/h(k): 0.215 (3/1), 0.315, 0.357, 0.378, 0.391, 0.399, 0.405
(15/13). The fourth's at D 40 is 0.38 and at D 30 0.43 (its F2). The fifth's is higher from the start, so I expect
0.45 at D 40 and 0.5 at D 30, and 48 points at D 40 and 64 points near D 30. 32 to 48 points moves Delta by 3e-8 to
1e-6 at D 46 to 40 (the fourth: 3e-8 at 46, 1.3e-8 at 40).
Time: the fourth took 300 to 850 s per 32-point step (Mac M3, 4 threads, ks 500, kc 330), 664 to 830 s for 48 points
at D 30 with 4 threads. On dh170 at 4 threads beside t5's run: 5 to 15 min per 32-point step, 15 to 45 min at 48.
Walk from D 49 to 43 (7 points, 5 of them seeds again): 1 to 2 h. Walk from 43 to 30 with steps of 1 to 0.5: 25 to 30
points, 4 to 8 h, if no wall.

## F1 scored 2026-12-25 17:16
Build 66 min 51 s (forecast 20 to 45: missed; beside t5's run and nice 15). Peak resident 11.27 GB (forecast under 9: missed;
the limit is 12). Exit 0, hpkernel isa avx2. scripts/stage0_check.py: stored D 46 state on 48 points gives Delta
1.902511965877 against the stored 1.902511965877, diff 0, max|F| 7.9e-28, exit 0; control (stored value +1e-8) exit 1.
Cargo target deleted.

## F3 2026-12-25 17:18 stage 1: D 49 to 45 again, then the walk to D 43 (scripts/stage1.sh)
D 49 to 46 run at once, one thread each, then D 45 at 4 threads, then the walk (4 threads, degree 4, M 32).
The stored D 46 row is on 48 points (1.9025119659), and the stored 32-point states give 1.90251522 (own_5, kf 13, ks 400).
So 32 to 48 points moves Delta by about -3.3e-6 here, 100 times the fourth's 3e-8: the walk finds the way on 32 points, and
the table's values need 48 points from the start.
Forecast: each again-solve converges in 2 to 4 Newton steps, 20 to 50 min at one thread, 5 to 15 min at four; Delta of the
again-solves within 2e-7 of the stored 32-point states of the same ks (own_5: D 46 1.90251522); the walk's misses at D 44
and 43 under 3e-9 (no stop). Walk 2 points x 10 to 30 min. Whole stage: 1.5 to 2.5 h. Memory under 1.5 GB per process.
Delta(43) on 32 points: 1.9025152 + ... about 1.9605 +- 0.001 (degree 3 to 4 fit, 32-point offset +3.3e-6).

## F3 scored 2026-12-25 18:05
Stage 1 took 44 min (forecast 1.5 to 2.5 h: missed, faster). The five again-solves converged (32 points, kf 13, kc 330,
ks 500); Delta: D 49 1.8599051942, 48 1.8734859252, 47 1.8876751546, 46 1.9025152462, 45 1.9180523311 (D 46 is 2e-8 from
own_5's 1.90251522: forecast within 2e-7, met). The walk stopped at D 44: Delta 1.9343369388, miss +2.76e-7 against the
floor 3e-9 (forecast under 3e-9: missed). Cause: the five seeds scatter. The cubic through them leaves residuals of
-3.3e-9, +1.4e-8, -2.3e-8, +1.6e-8, -4.4e-9 (scripts/smooth.py): alternating, 1e-8 in size, against the walk's 3e-11 scatter
guess; the extrapolation's weights sum to 39.5, which makes 2.8e-7 of it.

## F4 2026-12-25 18:08 stage 1b: second pass of the again-solves, each on its own first-pass quotients (scripts/stage1b.sh)
D 49 and 48 started from kf 7 states (fifth_n), so their held quotients (9 to 13) were not the solution's own; D 47 to 45
started from own_5 (kf 13, ks 400). If that is the cause, the second pass moves D 49 and 48 by 1e-8 to 1e-7 and the others
by under 5e-9, and the cubic's residuals fall under 5e-9; the walk then goes to D 43 with misses under 3e-9. If the residuals
stay at 1e-8, the scatter comes from the held approach itself (weak-direction slides), and the next change is its --near/--dt.
Time 25 to 35 min for the pass, 20 to 40 for the walk.

## F4 scored 2026-12-25 18:45
Stage 1b took 42 min (forecast 25 to 35 for the pass and 20 to 40 for the walk: the walk's 2 points took 18 min, met).
Second pass: Delta moved at D 49 to 45 by 1e-10 to 1e-9 only (not the 1e-8 to 1e-7 I forecast for D 49 and 48: missed),
so the quotients were not the cause. The cubic's residuals fell from 2.3e-8 to 1.2e-8 at most (-1.8e-9, +7.8e-9, -1.2e-8,
+8.9e-9, -2.4e-9; not under 5e-9: missed). Walk: D 44 passes, Delta 1.9343369389, miss +2.4e-9 (forecast under 3e-9: met);
D 43.5 Delta 1.9427766355, miss -9.45e-9, over the floor 3e-9: STOP (forecast no stop: missed).
Reading: the 32-point Deltas scatter by about 1e-8 about any smooth curve (measured, not the walk's guess 3e-11), and the
miss follows from it: 1e-8 times the weights' sum of sizes, 10.5 here, gives 1e-7 at most. The 32-point rows are starts;
the table's values come from 48 points, whose error is 3e-6 here. So the walk's scatter is set to the measured 1e-8 and the
floor to 1e-7 (10 times the miss the scatter explains, 30 times below the grid offset; a fold or a branch change moves a
solve by far more); up and down to 1e-8 and 1e-7 so that the step is not cut for noise.

## F5 2026-12-25 18:50 stage 2a: walk on 32 points to D 40 (floor 1e-7, scatter 1e-8, up 1e-8, down 1e-7)
States: again2 D 45 to 49 and walk5b D 44, 43.5. Forecast: all steps pass, steps of 1 (misses 1e-8 to 5e-8), 8 to 10
points, 400 to 700 s each at 4 threads: 1.2 to 2 h. Delta(40) on 32 points 2.0084 +- 0.002 (the fit's degree 3 and 4 give
2.00819 and 2.00836, plus the 32-point offset of +3e-6).

## F5 scored 2026-12-25 19:15
Walk with floor 1e-7: D 42.5, 41.5, 40.5 pass with misses +4.5e-8, -2.0e-8, +1.4e-7 (forecast 1e-8 to 5e-8: the last missed);
STOP at D 40.5 (miss over the floor 1e-7). Time 460 to 680 s per point (forecast 400 to 700: met), 3 points in 29 min.
Delta (32 points): D 42.5 1.9602878251, D 41.5 1.9786949274, D 40.5 1.9980677999. Forecast Delta(40) 2.0084: from the
fit, 40.5 gives 1.998 with 0.5 to go, consistent. The scatter the walk predicts for this miss is 7.3e-7 (1e-8 times the
weights' sum of sizes, 72), so the miss of 1.4e-7 is inside what the seeds' scatter explains. Not a jump: the misses
alternate in sign (+4.5e-8, -2.0e-8, +1.4e-7) and the one-degree-less misses are all about -1.3e-7 to -2.2e-7.
Change: floor 5e-7 (below the 3e-6 grid offset and the jumps a branch change makes).

## F6 2026-12-25 19:20 stage 2b: the walk on (to D 35, 2 threads, floor 5e-7) beside 48-point lifts (2 threads)
Lifts (M 48, kf 13, tail 5, kc 330, ks 500, own quotients, from the 32-point state): D 46 first, then D 40 when the walk
has it. D 46: Delta within 3e-7 of the stored 48-point 1.9025119659 (so the 32 to 48 shift is -3.3e-6), 20 to 40 min at 2
threads, |F| under 1e-25 or the weak-direction floor. Walk: 8 points of 15 to 30 min (2 threads): 2 to 3 h.

t5's note (sixth_grid.py, 48 points from one Jacobian): not used, the walk has not lost its way (floor raised, no jump).
Time per point reported to t5: 460 to 700 s on 32 points at 2 to 4 threads.

## F7 2026-12-25 22:20 stage 2c: 48-point chain down from the stored D 46 state with sixth_grid.py (one Jacobian per D)
sixth_grid.py test on the stored D 46 state (M 48, kf 5): Delta equals the stored value (change 3.8e-33, |F| 3e-47, 347 s at
2 threads, exit 0); --mutate=ties exits 1 (the iteration fails). Passes. Lifts by ladder_reduce.py from the 32-point states
took 5900+ s at 2 threads and were stopped (the lift at D 46 had Delta 1.9025152463 on its first outer step, the 32-point value:
the held directions stay at the start's until t is iterated).
Plan: grid 43, 41, 40, 39, 38, 37, 36, 35 (D 45, 44, 42, 47 belong to t4b; a failed step is halved in 1/(D-2), which may
land on another D). Forecast: step 46 to 43 from one state (deg 0) fails or passes with miss 1e-4 or more; the rest pass with
about 6 min each at 2 threads (8 solves + halvings: 1 to 2 h); Delta(40) on 48 points 2.00805 +- 0.002 (the 32-point
1.9980678 at 40.5, 2.0184836 at 39.5: 40 is 2.00827 on 32 points, less the offset 3.5e-6).

## F8 2026-12-25 23:55 stage 3: the 32-point walk from D 35 to D 30 (t5: stop at D 30 or the cap, floor under 1e-5, center check passes)
Series check at 21 states D 35 to 49: all pass (horizon move at most 8e-42, center move 0.0 at kc 330 to 420, first node 0.15).
Forecast: steps 0.5 to 1 (misses 1e-8 to 2e-7), 8 to 10 points at 1000 to 1600 s on 2 threads (3 to 4 h); Delta(30) on 32 points
2.2938 +- 0.007 (the fit's degree 3 and 4 at D 30: 2.295 +- 0.015, tightened by the D 35 value 2.12583 on the curve; fit Delta(35)
was 2.127 +- 0.005 and the walk gave 2.1258: below the fit by 1.4e-3, so the curve at D 30 is expected 2.29 +- 0.01). The center
series radius at D 30 (the fourth's falls from 0.157 at D 22 against 0.15): the fifth's radius at D 35 is above 0.15 (center
rows move 0.0 at x = 0.15); if the check moves above 1e-24 below D 33, the first node goes to 0.1 (fourth_low_node.py).

## F8 scored 2026-12-26 00:30
Walk stopped at D 34.5 (Delta 2.1396255627, miss -5.6e-7 over the floor 5e-7; 1665 s, forecast 1000 to 1600). Cause in numbers: the
five nearest states were D 35, 35.0625, 35.625, 36, 36.75; the first two are 0.0625 apart and the weights became
[33.2, -36.6, 7.3, -3.2, 0.25] (sum of sizes 80.6), so the seeds' 1e-8 scatter gives 8.1e-7. Not a jump (the one-degree-less miss
is -3.2e-7). Change: only states 0.5 or more apart in the guess (D 35.0625 and 35.625 left out), floor 2e-6.
48-point check, try 1 (D 46 from the 32-point state resampled to 48, sixth_grid.py kf 5, 4 threads, Jacobian 260 s): Delta went
1.9025152465 to 1.9025124400 in 19 steps and then stood still for 66 more at |F| 8.0e-7 (stored 48-point 1.9025119659, 4.7e-7 away): not
converged. Stopped at 85 steps (1 h). Try 2: D 38 the same way.
