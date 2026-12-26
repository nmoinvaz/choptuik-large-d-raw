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
