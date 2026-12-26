# Forecasts (#89 review of the D 175 and D 150 certificates)

## F1, written 2026-12-25 19:30 UTC: rerun of nk_point.py at D 175
Command: the one of I361-box4-win2/pt175.log (J 76, M 31, M2 141, d1 28, centre 130, 71), main's code at 46bf9feb4, one thread.
Time 1500 to 3000 s (win2 took 3952 s; D 300 took 1372 s on this Mac). Peak memory 3 to 5 GB.
Result: CLOSES, Z = 0.9476, next to the block 0.9076, |mu| > 141: 0.9476, Delta = 1.702296195606 +- 3.45e-13,
each column bound equal to the stored log at its printed four digits.

F1 scored 2026-12-25 20:03 UTC (pid 16722, started 19:39; the first start at 19:30 was stopped to add the recording wrapper):
time 1351 s (below the range), peak footprint 5.53 GB (above the range), result as forecast: CLOSES, every number after
the first line identical to win2's log, saved center byte identical (nkp/center_compare.log).

F2, written 2026-12-25 20:03 UTC: review_points_89.py check at D 175 (with the recorded columns) and then at D 150, one
process. Time 900 to 3600 s each. Peak memory at most 3 GB. Result: every check passes at both D; my |X F| at or below
8.80e-15 (D 175) and 1.72e-14 (D 150); the column (J+1, 1) within 0.025 below the printed 0.9076 and 0.9575.

## F3 (written 2026-12-25 20:22 UTC, run started 20:21)

F2's job, restarted with sharper tail bounds (96e3a88ef) and 120 powers per column; F2's two earlier starts failed in the
tail bound and are not scored as results. Forecast: D 175 takes 2000-5000 s, D 150 the same, peak under 4 GB, every
check passes.

## F3 score and F4 (written 2026-12-25 21:09 UTC)

F3: D 175 at 120 powers per column took about 140 s a column (12 columns by 2067 s), so about 6100 s in all, above the
range. Stopped and restarted with 70 powers (9caddb7dd), after a residual failure from a needless term of my rounding
bound (bf01d5489). F4 forecast: D 175 done in 2000-3000 s, D 150 in 2400-3600 s, every check passes.

## F4 score and F5 (written 2026-12-25 21:59 UTC)

F4: D 175 took 2956 s, inside the range, peak 2.5 GB; every check passed. F5, the mutations and estimates that follow
D 150 (run_mut_est.sh): drop_column fails in under 10 s; no_euZ2, no_Ae and shift fail at the residual outside the
block, 200-700 s each; each estimate D:J takes 200-600 s plus about 300 s per new D, 3000-4500 s in all. Controls:
the estimate at D 175 J 76 from the D 150 center comes within 0.01 of 0.885, and at D 150 J 84 from the D 175 center
within 0.01 of the D 150 check's own (85, 1).

## F5 mutations score (written 2026-12-25 23:05 UTC)

All four exit 1 as forecast: drop_column 0.4 s, no_euZ2 304 s and no_Ae 294 s (residual outside the block), shift 470 s
(|X F|, not the outside residual as forecast). Times inside the range.

## F5 estimates score (written 2026-12-26 00:08 UTC)

All seven values written, exit 0. from150 3099 s and from175 526 s, total 3625 s: inside 3000-4500 s. Peak 6.0 GB.
Controls: D 175 J 76 from the D 150 center 0.884718 against 0.885323, and D 150 J 84 from the D 175 center 0.926032
against 0.923831. Both inside 0.01.
