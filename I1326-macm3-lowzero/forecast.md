# Forecasts, #1326 task: the low-frequency zero at (7.012, 0.5025) (times UTC)

## F1, written 2026-12-24 14:07:01: M = 3 continuation to the new zero (radius 0.15)
- From the Surface count's tuned point (6.05, 0.5) in 10 steps of A, 2-4 min a point, 20-40 min in all.
- Result: every point converges; at (7.012253155, 0.502467316) |F3/F1| = 0.247 to 3 digits and |r1| under
  a hundredth of its value at (6.95, 0.5).

## F2, written 2026-12-24 14:07:01: known zero x2 at M = 5 (radius 0.15)
- Tune at x2's M = 3 place from F5 = F3^2/F1: converges, 1 to 3 min an evaluation, under 10 evaluations.
- Grid, winding count and locate: the zero at (3.447306, 0.230840) within 1e-6, |F5/F3| = 0.436, 1 to 2 h on 2 processes.

## F3 (written 2026-12-24 14:44 UTC): walks from x2 to the new zero's (A, w), M = 3 and M = 5 (bin/walk.py, rho 0.15)
Why: the direct M = 5 tune at the new zero has no value (the harmonic-3 block there has a singular value 2.3e-10);
follow the tuned state from a place where it is known.
Time: M = 3 about 15 min; M = 5 about 60 min.
Result: M = 3 arrives on the state of the M = 3 zero (C3 -0.0044, B3 1.7306). M = 5 stalls before A = 7, with
|F5/F3| above 0.4 where it stops.

## F4 (written 15:37 UTC): M = 5 tune at x1's M = 3 place (x1m5/t0), 600 s limit
Time: about 10 min. Result: converges with |F5/F3| near 0.4 (H step was 4.6e-3 after 6 of at most 14 evaluations).

## Scores (written 15:44 UTC)
F1 (M = 3 continuation): passed. All points converged, |F3/F1| = 0.2468, about 8 min (forecast 20-40).
F2 (x2 at M = 5): tune time and count failed. The first tune hit 14 evaluations; points took 70-450 s, not 1-3 min each.
  Grid about 70 min on 2 processes (forecast 1-2 h): passed. Zero position: see locate.
F3, M = 3 walk: passed (arrived 15:33 UTC on B3 1.730552, C3 -0.004372; about 50 min, forecast 15: time failed).
F4 (x1 tune): converged in 424 s (passed); |F5/F3| = 0.331, not near 0.4 (failed).

## F5 (written 15:56 UTC): x1 at M = 5 by locate from its M = 3 place
Time: 30-60 min. Result: no zero within a shift of 0.1; the walk of #1080 drifted to (3.24, 0.23) without converging,
so locate likely fails or lands far away.

## F6 (written 16:09 UTC): 25-point M = 5 grid around the new zero (A 6.862..7.162, w 0.452..0.552)
Seed: walk5b/s17 (|F5/F3| = 0.4004). Time: 30-45 min on 3 processes. Result: all points converge, |F5/F3| between 0.38
and 0.42; the count finds at most one zero cell; "none in this box" is as likely as one zero.

## Scores, second part (written 16:47 UTC)
F2, x2 zero position: passed. The count's winding cell holds it, and locate and both full Newton runs give
  (3.447305765, 0.230840436).
F3, M = 5 walk: failed. It did not stall; it reached A = 7.012 (|F5/F3| = 0.4004, "above 0.4" only just).
F5 (x1 by locate): failed. It converged on a zero at (3.533922, 0.271899), shift 0.116 from M = 3, after two runs
  (16:14 to 16:26 UTC for the second, inside the 30-60 min).
F6 grid: time passed (16:09 to 16:44 UTC, 35 min). All 25 points converged; |F5/F3| 0.374 to 0.425 (forecast 0.38 to
  0.42: failed at both ends by under 0.01). The count result follows.

F7 (written 19:00 UTC): the two extra crossings on the box edge (bin/cross.py) take 15 minutes; the box
winding comes out 0 or +-1 (the g signs at the two new crossings are unknown; -1.3e-22 to -6e-22 guesses give 0).

Score of F6's count and of F7 (written 19:12 UTC): F6's count failed: locate and full Newton found three zeros in or next
to the grid (6.793, 6.944, 7.092), not at most one. The cell tool could not count (REFINE cells along the line);
boxcount.py's boundary count of the wider box replaced it. F7: winding 0, passed; the two crossings took 6 minutes
against 15.
