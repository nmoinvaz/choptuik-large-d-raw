# Forecasts (times are wall clock on surface-laptop-4, one thread a process, below normal priority)

## Written 2026-12-25 19:30 UTC, before the first run

Counts (eigenvalues with Re >= -0.1 in the strip |Im| <= omega), from the task's guess 2k - 1 growing modes:

- solution 4: **9** (0, 1 and seven growing, 2 among them).
- solution 5: **11**.

My own odds: 9 for solution 4 at 70%; 11 for solution 5 at 65%, if it can be counted at all. A different count is as good a result.

Control, solution 3 at (J, M) = (60, 31), double-double, the stored center s3.json (sha aff82ac6):

- time 20-25 min, peak 1.6 GB (as on 2026-12-25);
- count 7, winding 7.0000; 0, 1, 2 within 1.2e-7 (the same block and code, so the same digits: 95%).

Scored 20:01 UTC: the control gave count 7, winding 7.0000, errors 1.16e-7, 3.79e-8, 5.76e-10 (as before); 1830 s with a probe beside it (forecast 20-25 min), peak 1.57 GB.

## Which block solution 4 needs, written 2026-12-25 20:03 UTC, before any block above J = 76

probe.py (the three exact modes alone, from the closed-form vectors), stored center s4.json, errors of 0, 1, 2:
(60, 31): 6.1 (not converged; the nearest eigenvalue of the full run 1.34), 0.34, 0.063; (60, 45): 0.88, 1.0, 0.19; (76, 31): 9.8e-4, 2.1e-4, 1.3e-5.
So the power J limits, not the harmonics: about 3.1 decades for 16 more powers. Third solution's (60, 31) probe: 1.2e-7, 3.8e-8, 5.8e-10, as its full run.

- (92, 39) holds 0, 1, 2 within 1e-6 (75%); (100, 39) within 1e-7 (75%). Harmonic floor at M = 39 below 1e-7 (70%).
- Memory with the dense LU at (100, 39), N = 4040: about 3.8 GB, the refinements and walk about 2.5 h. With the block LU (mode_hlu.py):
  the same memory, under 45 min (60%, not yet measured).
- Count of solution 4: 9 (70%).

Block-LU control, solution 3 (60, 31): the same count, winding and refined eigenvalues as the dense run to 1e-20; under 10 min.
Center from the ladder state of solution 3: converges below 1e-24 in at most 10 iterates (70%), 20 min.

## Solution 4 at (96, 31), stored center s4.json, block LU, written 2026-12-25 20:48 UTC, before the run

Arnoldi starts, then refinement and winding. Time 30-50 min beside the center run; peak 3.0 GB.
Count 9, winding 9.0000 (65%); 0, 1, 2 within 1e-6 (65%; if the stored center's residual 5.9e-12 limits, they miss).

Scored 21:18 UTC: the (96, 31) run with Arnoldi starts was stopped (142 starts, most of them artefacts of the float64 block): that way of
getting starts was wrong. The center from the ladder state of solution 4 converged (|F| 1.3e-21 after 12 iterates, forecast below 1e-24 in 10: wrong in both).
omega 4.838377137178398, the ladder's to all 16 digits.

## Solution 4 at (96, 31), center l4, written 2026-12-25 21:18 UTC, before the run

Walk first (about 450 points at 4 s, 30 min), then 0, 1, 2 and the old (60, 31) values as starts, Arnoldi only if the count is short (15-30 min).
Peak 3.7 GB. Count 9, winding 9.0000 (70%); 0, 1, 2 within 1e-6 (80%).

## Center of solution 5 from n5 (rho 1/70), written 2026-12-25 21:23 UTC, before the run

Converges below 1e-20 in 12-16 iterates, 35-55 min beside the (96, 31) run; peak under 2 GB (65%). omega 5.115715842550937 to 1e-12.

Scored 21:33 UTC: the center of 5 with the linearization on (90, 49) diverged (omega 5.079 at iterate 2): forecast wrong.

## Center of solution 5, linearization on (130, 31), written 2026-12-25 21:33 UTC, before the run

Converges to the ladder's omega 5.115715842550937 within 1e-9, largest |F| below 1e-18 in 20 iterates (50%); 3 min an iterate at most; peak 2 GB.

Scored 21:57 UTC: the (96, 31) walk stopped unsettled on the top side (near 0.513+i omega) after 35 min: an eigenvalue of the block sits on it.

## Solution 4 at (96, 31), with the top side placed, written 2026-12-25 21:58 UTC, before the run

45-55 min; count 9 exponents after the copies (55%); 0, 1, 2 within 1e-6 (80%).

## Center of solution 5 at tj 0.85, from the stalled tj 0.7 step, written 2026-12-25 22:20 UTC, before the run

Below 1e-18 in 12 iterates, 35 min (45%).

## Center of solution 5 by filling the harmonics above 31 (--keep=31), written 2026-12-25 22:37 UTC, before the run

|F| above 31 falls below 1e-13 in 8 iterates, 25 min (50%); the kept harmonics stay at or below 1e-10 (70%).

## Center of solution 5 from the M 81 state (--keep=81), written 2026-12-25 22:44 UTC, before the run

|F| at the kept harmonics below 1e-16 at iterate 0 (60%); above 81 below 1e-16 within 4 iterates; 15 min.

Scored 23:09 UTC: (96, 31) holds 0, 1, 2 within 1e-10 (forecast 1e-6: right, 80%). No count: the float64 determinant of blocks with J >= 76 is
rounding left of Re 1 (logs/noise_*.log), which no forecast of mine foresaw.
Center of 5 from the M 81 state: inside (90, 49) 8e-19, above harmonic 81 4.6e-17 after 4 iterates (forecast right); harmonics 51-81 stay at 2.5e-12.

## Solution 4, refinements without a walk at (96, 31), written 2026-12-25 23:15 UTC, before the run

9 starts of the upper half from (60, 31) and 0, 1, 2; 40 min; peak 3 GB. At least 9 distinct converged eigenvalues with Re >= -0.1 (60%), of which
some are not reproduced on a second block.

## Solution 4, walk alone along Re 1.2 at (96, 31), written 2026-12-25 23:16 UTC, before the run

The eigenvalues of the (60, 31) list right of 1.2 are 2 real and 6 pairs' members: count 12 to 14 counting both signs of Im (the modes 2 included).
35 min. Settles and passes the two-scaling check (60%).

Scored 00:02 UTC, walk along Re 1.2 at (96, 31): 7.0176 (count 7: 2 and three pairs; forecast 12 to 14 wrong, the other (60, 31) values
there are not in this block); the two scalings 0.19 apart (pass), the deviation from an integer above the code's 0.01 (fail).

## Solution 4 at (100, 35), list and shifts, written 2026-12-26 00:02 UTC, before the run

0, 1, 2 within 1e-9; the three pairs within 1e-6 of (96, 31) (85%); 0.499 + 1.608i is not an eigenvalue (60%); the three shifts at Re 0.55 reach nothing
right of the line but 0, 1 or the listed ones (65%). 45 min; peak 4.2 GB.

## Mutation controls of center_ladder.py on a reduced solution 3, written 2026-12-26 00:02 UTC, before the runs

Unmutated passes (largest |F| below 2e-8 within 4 iterates); sign, jac and omega fail.  20 min in all.

## Solution 5, lists and shifts at (116, 31) and (108, 35), written 2026-12-26 00:14 UTC, before the runs

Starting guesses carried over from solutions 3 and 4: 2.12+1.11i, 2.69+2.19i, 3.25+3.29i, 3.80+4.40i. 0, 1, 2 within 1e-6 at (116, 31) (75%), at
(108, 35) (60%); four pairs right of 1.2 (65%), the same to 1e-6 in both (70%); nothing else right of the line at the shifts (60%). Count 11 (65%).
30 min a block; peak 4 GB.
Before the start: the shifts at 0.55+2.6i and 0.55+4.3i were dropped, as their like at (100, 35) did not converge.

Scored 00:53 UTC, solution 5 at (116, 31): 0, 1, 2 and the guess near 2.12+1.11i did not converge (conditions 5e15 to 3e16): my 75% was
wrong.  The other three guessed pairs converge.

## Solution 5, walk alone along Re 1.5 at (116, 31), written 2026-12-26 00:53 UTC, before the run

Count 9 (2 and four pairs; 60%).  The two scalings within 0.5 at the worst points (65%).  50 min; peak 3.6 GB.

Scored 01:35 UTC: the walk of solution 5 along Re 1.5 did not settle near 2.585+i omega (forecast count 9: no result). The rounding at (116, 31)
is 0.35 to 0.57 already at Re 1.5 to 2 (logs/det_noise_s5_J116.log), which I measured only after starting the walk.

## Solution 4, walk alone along Re 1.2 at (100, 35), written 2026-12-26 01:35 UTC, before the run

7.0x, count 7; the two scalings within 0.5 (75%).  50 min; peak 3.7 GB.

Scored 01:59 UTC: walk of solution 4 along Re 1.2 at (100, 35): 6.9964, count 7, scalings 0.17 apart (right).  The dense rerun of solution 1
at (40, 21) matched the stored run exactly and its lost mutation exited 1.

## Solution 5, the three pairs at (108, 35), written 2026-12-26 01:59 UTC, before the run

0, 1, 2 do not converge (80%); the pairs converge (75%) and agree with (116, 31) to 1e-3 but not to 1e-6 (60%).  25 min; peak 4.3 GB.

## Solution 4 with the center cut at powers 115 and 100, written 2026-12-26 02:01 UTC, before the runs

Each cut center solves its own equations to 1e-20 with at most 3 steps (80%), omega moves by less than 1e-12.  On (96, 31) the three pairs move by less
than 1e-6 with the cut at 115 (85%) and at 100 (65%).  Centers 3 min each; each mode run 17 min.

Scored 02:11 UTC: solution 5 at (108, 35): 0, 1, 2 do not converge (right), the three pairs converge (right) and agree with (116, 31)
within 1e-10, not only 1e-3 (the "not to 1e-6" was wrong).  12 min, 4.41 GB.  The cut centers: J 115 reached 4.9e-21 (right), J 100 reached 1.6e-19 in
3 steps, above the 1e-20 (wrong); omega moved by less than 1e-17.

## Two controls on solution 3 with the final code, written 2026-12-26 02:27 UTC, before the runs

Walk right of Re 1.2 at (60, 31): 5 (mode 2 and two pairs).  Refine and walk: 7, winding 7.0000, errors 1.2e-7, 3.8e-8, 5.8e-10.  13 min, 1.6 GB each.

## Scores not written above

- center_ladder mutations: sign and omega failed as forecast; jac did not fire until the start's omega was offset (--off=1e-6).
- (96, 31) without a walk: at least 9 distinct converged eigenvalues (right).
- (100, 35): 0, 1, 2 within 1e-9 (right), the three pairs within 1e-6 of (96, 31) (right), the shifts reach nothing new (right; two of three did not
  converge). 25 min and 3.78 GB (forecast 45 min, 4.2 GB).

Scored 02:34 UTC: walk right of 1.2 on solution 3: 5.0000 (right).  Refine and walk: 7, winding 7.0000, the same errors (right).  7 min and
1.38 GB at most (forecast 13 min, 1.6 GB).

# Second task (double-double factorization), started 2026-12-26 02:43 UTC, cap 8 hours

Counts: solution 4, the rectangle -0.1 <= Re < 1.2 holds 2 (modes 0, 1): 90%.  Solution 5: 11 eigenvalues right of -0.1 (9 growing), if (116, 31) holds
0, 1, 2 to 1e-9 (50%; it may need more powers).  Kernel (C++, complex double-double): one factorization 3-6 s at (96, 31) and (116, 31) on one thread.

## Walk in double-double, control, written 2026-12-26 02:46 UTC, before the run

Solution 3 (60, 31), -0.1 <= Re < 1.2: winding 2.0000; scalings agree within 1e-6.  Under 5 min on 4 processes.

Scored 03:02 UTC: control walk 2.000000, scalings within 1.1e-10 (right); 856 s on 4 processes with 7 busy processes on the machine (forecast
under 5 min: wrong).

## Walks in double-double, written 2026-12-26 03:02 UTC, before any walk of solution 4 or 5

One factorization on a free thread (dd/bench_sizes.log): 7.6-8.3 s at (96, 31), 10.8-11.9 s at (116, 31).  Each point takes two.  With 4 threads, 8 s and
12 s a factorization:

| walk | points | walk time | build |
|---|---|---|---|
| solution 4 (96, 31), -0.1 <= Re <= 1.2 | 250 | 17 min | 5 min |
| solution 4 (96, 31), all right of -0.1 | 460 | 31 min | 5 min |
| solution 5 (116, 31), all right of -0.1 | 460 | 46 min | 8 min |

All below 6 h, so full walks are made.  Solution 4: the rectangle gives 2 (90%), the full walk 9 (90%).

Scored 03:09 UTC: the dd factorization gives the dense run's seven eigenvalues of solution 3 (60, 31) within 2e-19 (right).

## Solution 5 at (116, 31) with --factor=dd, written 2026-12-26 03:09 UTC, before the run

0, 1, 2 converge (90%) but their errors exceed 1e-9 (60%): (116, 31) is probably too small.  The pairs near 2.69+2.19i, 3.25+3.29i, 3.81+4.39i as before;
the one near 2.12+1.11i converges now (75%).  Build 8 min, then 1 min an eigenvalue; peak 4.5 GB.

Scored 03:25 UTC, solution 5 (116, 31) with --factor=dd: 0, 1, 2 converge (right) with errors 5.3e-9, 2.7e-9, 5.6e-10 (above 1e-9: right);
the pair near 2.12+1.11i converges (right).  11 eigenvalues right of -0.1.  963 s, 4.64 GB.

## Solution 5 at (120, 35), written 2026-12-26 03:25 UTC, before the run

0, 1, 2 within 1e-9 (85%); the four pairs within 1e-8 of (116, 31) (90%).  25 min; peak 5.5 GB.

Scored 03:35 UTC: the rectangle -0.1 <= Re <= 1.2 of solution 4 (96, 31) gives 2.000000, scalings within 2.3e-10 (right); 1976 s on 3
processes (forecast 22 min: 1.5x over).

## Solution 4 (96, 31), all right of -0.1, written 2026-12-26 03:35 UTC, before the run

winding 9.000000 (90%).  About 350 new points on 3 processes: 40 min.

Scored 03:54 UTC, solution 5 (120, 35): 0, 1, 2 within 6.3e-11 (right); see the log for the pairs, which agree with (116, 31) within 1e-8.

## Solution 5 at (124, 31), written 2026-12-26 03:54 UTC, before the run

0, 1, 2 within 1e-10 (80%).  20 min; peak 5 GB.

Scored 04:20 UTC: solution 4 (96, 31), all right of -0.1: 9.000000, scalings within 2.3e-10 (right); 2719 s on 3 processes (forecast 40 min:
45 min).  Solution 5 (124, 31): the errors of 0, 1, 2 are (116, 31)'s to every digit (forecast within 1e-10: wrong): J is converged there and M is the limit.

## Solution 5 (116, 31), all right of -0.1, written 2026-12-26 04:20 UTC, before the run

winding 11.000000 (90%); scalings within 0.01 (90%).  About 470 points on 3 to 4 processes: 70 min.

## Solution 5 at (116, 39), written 2026-12-26 04:21 UTC, before the run

0, 1, 2 within 2e-12 (70%), within 1e-9 (95%); the four pairs within 1e-8 of (120, 35) (90%).  35 min beside the walk; peak 6.5 GB.

Scored 04:44 UTC, solution 5 (116, 39): 0, 1, 2 within 7.6e-13 (within 2e-12: right); pairs: see the note's script.  1377 s; peak
6.70 GB (forecast 6.5: over).

## Controls of mode_walk_dd.py, solution 3 at (30, 15), -0.1 <= Re <= 1.2, written 2026-12-26 04:44 UTC, before the runs

Unmutated: a count (exit 0).  --mutate=scale: scalings differ by more than 0.01, exit 1 (95%).  --mutate=coarse with the unmutated count as --claim:
exit 1 (60%; the walk halves its steps, so only aliasing can fail it).  A claim one too high, from the files: exit 1.  Under 10 min on 1 process.

## Solution 4 (96, 31), all right of -0.1, --pieces=96, written 2026-12-26 04:50 UTC, before the run

9.000000 again (95%).  About 300 new points on 1 process beside the fifth's walk: 100 min.

Scored 05:58 UTC: solution 5 (116, 31), all right of -0.1: 11.000000, scalings within 3.0e-10 (right); 5823 s on 3 processes (forecast 70
min: 97 min).

## Solution 5 (116, 31), --pieces=96, written 2026-12-26 05:58 UTC, before the run

11.000000 again (95%).  About 650 new points on 3 processes: 80 min.

Scored 06:56 UTC: solution 4 with --pieces=96: 9.000000 (right); 7569 s on 1 process (forecast 100 min: 126 min).

Scored 07:30 UTC: solution 5 with --pieces=96: 11.000000 (right); 5546 s on 3 processes (forecast 80 min: 92 min).

## Solution 3 (60, 31), all right of -0.1, written 2026-12-26 07:47 UTC, before the run

The control of the walk's whole-line path against a known count: 7.000000 (95%).  25 min on 4 processes.

Scored 07:54 UTC: solution 3 (60, 31), all right of -0.1: 7.000000 (right); 374 s on 4 processes (forecast 25 min: over).
