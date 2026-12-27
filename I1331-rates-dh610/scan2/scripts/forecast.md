# Forecast for #1331 (a), written 10:37 UTC 2026-12-26 before any run of this task

From the table of rates (lambda) at D 8, 12 and 50: slowest 1.2132, 1.3643, 1.9411; middle 1.9200, 2.0489 and fastest 2.8835,
2.8109 at D 8 and 12; at D 50 the pair 2.2411 +- 0.7250i.
- Gap of the upper two squared: 0.93 at D 8, 0.58 at D 12; a straight line in D reaches 0 near D 19.
- Meeting D: 19 (between 16 and 24).
- At D 20.043653: slowest 1.68 (1.60 to 1.75; linear in 1/(D-2) between D 12 and 50 gives 1.69, the curve is concave);
  the upper two either a pair or two real rates less than 0.3 apart, centre 2.40 (2.30 to 2.50).
- Control at D 12, M 32: the three rates equal rt_modes.csv's to 1e-9 (the same equations, the first state, may differ in the last
  digits of the state; expected to hold).
- Time: build 15 to 30 min (profile quick, -j 4); each D at M 32 one ellipse per mode 1 to 2 min, a box several min.
Score: filled in after the runs.

## Score (written 18:03 UTC)
- Meeting D 19 (16 to 24): not found. The upper two real rates followed the forecast to D 16.2684 (g 0.232, 0.145, 0.059, nearly linear, zero near
  D 19), but at D 20.043653 no zero near 2.40 was found, and a different set appeared (a real 2.568, pairs 2.068 +- 0.715i and 1.554 +- 0.323i).
- Slowest at D 20.043653 (1.68): wrong in kind. The lowest zero is a pair 1.554 +- 0.323i, and there are five counted zeros, not three.
- Upper two a pair or two reals less than 0.3 apart, centre 2.40: not seen. Reals 2.1592 and 2.6435 at D 16.2684 (gap 0.48, centre 2.401).
- Control: held, bit-identical (all three D 12 rates).
- Time: build 12.5 min (below the forecast 15 to 30); a D at M 32 cost one ellipse 9 to 11 min (forecast 1 to 2), a zero-finder start 6 to 9 min,
  an M 64 refinement 20 min, a box more than 49 min and not closed (forecast several min). The series solve at D 20.043653 took 5.5 min
  after a walk; the RT solve of solution 2 above D 12 stalled, which the forecast did not foresee.

## Follow-up (D 50 search), forecast written 18:33 UTC
- Walk D 35.4278 to 42 to 50 at M 25 J 160 with an IL=12 build: 2 solves, 6-10 min each. Delta at D 50 within 1e-8 of 1.8246985510.
- One zero at D 50 at M 32 from the series state: 5-9 min (as at D 20).
- Outcome: only hp's three at D 50 (60%), an extra pair there (40%).

## Second follow-up, forecast written 20:40 UTC
- D 35.4278 does not map (series_to_rt FAIL, matching 6e2), so D 28.5071 is the node used.
- Beyn ellipse about rate 0.26+0.06i, half-axes 0.07, 24 points, 4 columns at M 32: 20-25 min.
- Expect pair c inside (70%), rate real part below 0.2861 (it moves left with D? unknown).

## Third follow-up (follow b and c down in D), written 20:55 UTC before any such run
- Known at M 32 only: D 16.2684 has reals 2.159180, 2.643498 and one pair 1.179740 +- 0.518872i (zero-finder, not a count).
- Expectation: pair b splits. Its Im falls 0.715 (D 20.04) to 0.519 (D 16.27) and Im^2 would reach 0 near D 12.4, as D 12 has no pair. Pair c stays complex.
- Against it: the Re of the D 16.27 pair, 1.18, is below c's 1.554 and b's 2.07 and below the split point Re (between 1.364 and 2.049 at D 12), so which pair that is, is open. 45% b splits and c stays, 25% the other way, 30% neither or both decided by a lost zero.
- Run: --rates=re:im from D 20.04 values at D 18.058 and D 16.2684, M 32 states (M 48 not available in the time), 2 threads each, timeout 20 min each.
- 21:14 result so far (M 32 zero-finder, starts at the previous D's rate): the starts at D 18.058 from b (2.07+0.715i) and c (1.554+0.323i) both landed on lambda 1.6667+0.3402i. A start 1.88+0.60i landed on 1.6617+0.6790i. From c' at D 16.2684 the zero-finder landed on 1.6588+0.6553i, not on the pair 1.1797+0.5189i found earlier there. Following by the zero-finder jumps between zeros, so the tracks are not decided yet.

## Real-axis scan, forecast written 21:28 UTC
- One determinant (two plans) at D 12, M 32, 3 threads: 23.6 s. At 1 thread I expect 60 s.
- D 12 scan, lambda 1.0 to 3.6 (the control's rate 0.7965 is lambda 3.45), 53 rates, 2 threads: about 35 min (done 22:03).
- D 13.9241 and 16.2684, lambda 1.0 to 3.2, 45 rates, 1 thread each: about 45-60 min. All nine D would take 2.5 h, so the five of t5's list: 12, 13.9241, 16.2684, 18.058, 20.043653.
- Control: sign changes at lambda 1.3643, 2.0489, 2.8109 and about 3.45, 3.57 (rates 0.7965, 0.8112): expected 85%.

## Beyn at D 13.9241 and 16.2684, forecast written 23:10 UTC
- 32 points, 6 columns, 2 threads each, M 32: contour 20-25 min, then zeros and refine (done by 23:40).
- D 12 so far: the M 32 zero at 0.2468 (constraint 0.82) is gone at M 48; M 48 has real 0.1838 and 0.1810+-0.1024i, both constraint 1.2 (violates). Forecast then: every sign change at D 13.9241 and 16.2684 off the three physical ones violates. 70%.
- The scans show five sign changes at each D; I expect three of them physical at each D, near the lambda of the D 12 modes moved by the neighbouring nodes (D 12: 1.3643, 2.0489, 2.8109): 45%.

## Following the three D 12 modes up in D at M 64, forecast written 01:25 UTC
- Steps: D 12.6413, 13.1786, 13.9241, 14.9287, 16.2684, 18.058 (stored series nodes: 12.5, 13, 15 and 18 have no state, so the nearest are used).
- Cost: a M 64 refine of one vector took 19 min on 2 threads; three modes and six D is about 11 h of thread time, 2.9 h on 4 threads, so the cap (04:00) is tight: D 13.9241 by 02:50, D 16.2684 by about 04:00.
- Result: the lowest two modes keep overlap above 0.9 and constraint below 1e-3 up to D 14.9287 (60%). The top mode (2.8109) shows the pair collision above D 16 and loses its overlap there (50%).

## Polished states, forecast written 01:59 UTC
- Polishing D 13.1786 and 13.9241 at M 32 takes about 10 min each on 2 threads (D 12.6413 took 7 min on 4); M 48 about 2.5 times that.
- At D 12 on the polished M 32 state the 0.2468 zero, 0.125 and 0.077 are gone (80%); the other two known modes stay (95%).

## Score of the polished-state forecast (03:50 UTC)
- "At D 12 on the polished M 32 state 0.2468, 0.125 and 0.077 are gone (80%)": 0.2468 gone, yes. The scan 0.03-0.27 shows a sign change pair in 0.12-0.14: the gauge zero at mu and a zero at rate 0.133851 that the polished M 32 and M 48 states both hold (constraint 1.0e-2). So 0.125 and 0.077 are not simply gone: the first is that zero's neighbour on the unpolished state. Not scored as right.
- Polish times: M 32 7-9 min on 2 threads (forecast 10), M 48 35 min on 2 threads (forecast 25), M 64 at D 12 about 50 min on 2 threads. Slower than forecast.
- Rate of following: forecast "D 16.2684 by about 04:00" was far off; each M 32 ellipse takes 12 min on one thread, so the follow reached D 13.1786 (M 32) and D 12.6413 (M 48) by 03:48.

## Forecast of the three growing modes at M 32 on polished states, written 04:10 UTC 27 Dec
A straight line in 1/(D-2) through D 12, 12.6413 and 13.1786 (la.polyfit, degree 1). At 04:01 the values at D 13.9241 of the lower and
middle mode (1.4313 and 2.0981) were already in; the line misses them by +0.004 and +0.003.

| D | lambda_1 | lambda_2 | lambda_3 | lambda_3 - lambda_2 |
|---|---|---|---|---|
| 13.9241 | 1.4274 | 2.0948 | 2.7525 | 0.6578 |
| 14.9287 | 1.4530 | 2.1134 | 2.7288 | 0.6154 |
| 16.2684 | 1.4815 | 2.1341 | 2.7023 | 0.5682 |
| 18.058 | 1.5121 | 2.1564 | 2.6738 | 0.5174 |

Forecast: no stop by the 0.05 gap rule through D 18.058 (80%); every point has overlap above 0.99 and constraint below 1e-8 at M 32
(70%); the gap at D 18.058 is 0.5 +- 0.1 (the line is a guess; the three points curve, so the true gap falls faster).
