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
