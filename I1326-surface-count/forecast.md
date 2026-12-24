# Forecasts, I1326-surface-count (times UTC)

Times below are wall clock on surface-laptop-4 (i7-1185G7, 4 cores, 8 threads), 6 processes at below-normal priority.

## Known box (written 2026-12-24 03:02:56)
- Time: 10 to 20 min (20 base points at about 65 s each on 6 processes, then midpoints and one locate).
- Result: known passes (exit 0); noplant, nozero and place each exit 1.
Scored: result hit (exit 0; the three mutations exit 1). Time miss: 28 min (03:03 to 03:31 UTC), 94 points, because
the box asked for 74 midpoints.

## Pilot, scored 2026-12-24 03:47:17
8 points from starts 0.2 to 0.85 away: 120 to 250 s each with 6 running, about 35 to 45 s per evaluation. None usable
(harmonics moved 9e-3 or more, bar 1e-3), so points now march from valued neighbours and halve a failed step.

## Areas 5 and 6 (written 2026-12-24 03:47:17)
- Zeros expected: none, in either area.
- Area 5: 187 base points, few midpoints: 1 to 2 h. No point without a value.
- Area 6: 136 base points. The stored count's r1 turns 35 to 80 deg per 0.05 in w at w 0.95 to 1.0, so many midpoints
  and short steps: 2 to 6 h. Some cells near w = 0.3 may stay unresolved or without a value (under 20% of the area).

Area 5 scored 2026-12-24 05:19:55: hit. 03:47 to 05:19 UTC (1 h 32 min), 259 points, all valued, 160 leaves all CLEAR,
no zero, largest sheet residual 7.57e-05 (count/gap5, logs/gap5_cells.log).

## Area 5's planted zero, scored 2026-12-24 06:03:51
third_zero.py cells at (4.73, 1.93): counted twice (2 ZERO cells, FAIL); noplant FAIL. Cause: its corners-only rule next
to a finer neighbor. gap_count.py plant, same points: PASS; noplant and corners FAIL (logs/plant5.log, plant5_first.log).

## Area 10, radius test (written 2026-12-24 06:03:51)
Rows w = 1.0 and 1.1 (34 base points) at radius 0.12, then the 22 above A 6 at 0.15 and 0.10: 25 to 45 min.
Expected: the three radii give the same tuned B3, C3 to 1e-6 and sheet residuals under 5e-3.

## Area 10 radius test, scored (07:00 UTC)
- Forecast: 25-45 min, same B3, C3 to 1e-6, residual < 5e-3 at every radius. Miss on all but the bar.
- 0.12 and 0.15 pass the bar. B3, C3 differ by up to 6.8e-05 (not 1e-6). Above A = 6, |r1| is 1e-25 to 1e-23 at 0.12
  and 1e-18 to 1e-15 at 0.15; median sheet residual 7.6e-05 against 8.9e-07. At 0.10 the points hit the 6-minute limit.
- Choice: area 10 at radius 0.15 everywhere (one radius on each contour).

## Area 10 count (written 07:00 UTC, before the run)
- 153 base points, 24 taken from the radius test. 50 to 100 min on 6 processes.
- Zeros: none expected. r1 changes sign along rows w = 1.0 and 1.1 (between A 6.45-6.55 and 6.75-6.85), so the cells
  there will ask for midpoints.
- Every point valued, sheet residual below 5e-3.

## Noise check at 192 bits (written 16:51 UTC, before the run)
- About 11 points on 6 processes, 4 min a point at 192 bits (the zero took 3.7 min): 8 to 15 min.
- Every |dr1|/|r1| under gap_count.py's NOISE bar; --mutate=noise exits 1.

## Edge bisection of the winding leaves (written 17:01 UTC, before the run)
- 15 leaves wind, one of them at the zero. 2 to 4 rounds of about 15 to 30 midpoints: 10 to 30 min.
- The pairs cancel or move: no leaf but the zero's keeps a winding. Stop at 17:25.
- Scored: missed. 27 min, 8 leaves keep a winding, one of them a second zero (A 6.275-6.3, w 0.45-0.475).
