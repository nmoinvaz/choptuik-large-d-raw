# Forecasts, #1326 third solution below D 14

## F1, written 2026-12-25 16:55 UTC (after a 3-step Newton test at D 14.2 and the start of the D 16.5 harmonic pilot)

Delta: polynomials in 1/(D-2) through dh610's form-S M 48 rows (forecast.py -> forecast_delta.out; spread over fit
choices, no bound): D 12: 3.396 (3.393-3.398), D 10: 3.91 (3.895-3.921), D 8: 4.81 (4.74-4.87), D 7: 5.5 (5.4-5.7).

Points in tau: c0's harmonic ratio in the stored M 48 states is e^{-r} per harmonic with r = 0.37 (D 19.6), 0.33
(16.5), 0.28 (14.2), about 0.85/Delta. Forecast r = 0.24 (D 12), 0.20 (D 10), 0.15 (D 8). For a top harmonic of 1e-7:
M 64 to D 12, M 80-96 at D 10, M 112-128 at D 8.

Time per dd Jacobian, 2 threads, machine loaded: M 48 29 s (measured), M 64 70 s, M 96 4 min, M 128 9 min (as M^3).
A point of the walk (two Jacobians to four, warm start): M 64 5 min, M 96 15 min, M 128 35 min.

Harmonics of p1: dh610 held those above 13 at zero below D 19.6. Forecast: Delta moves by 1e-6 or less from kf 13 to
kf 25 at D 16.5 (his error there is 3e-7), and more at lower D.

Pilot: D 16.5 and D 14.2 at M 48/64 with kf raised until two more move Delta by < 1e-7; then walk.

## Score of F1's harmonics line, 2026-12-25 18:56 UTC
D 16.5157: kf 13 to 15 moved Delta by 1.04e-6 and 15 to 25 by -2.1e-7; forecast "1e-6 or less" holds only just.
D 14.2032, M 48: kf 13 -> 25 moves Delta by +1.3e-6 (last node 0.7) with 704 horizon terms not enough from kf 23 up.
M 64 at D 16.5157 did not solve (Newton diverges from the regridded M 48 state), so the point counts are not scored.
The last node, not forecast, moves Delta at D 14.2032 by +2.9e-8 (0.7 -> 0.8, kf 25).

## F2, the walk's next step
D 14.2032 kf 27 at node 0.8 will differ from kf 25 (3.032570845699) by < 1e-8. A D 16.5157 solve at node 0.8 will give
2.773104343 (+- 2e-8). Then D 14.0157 and 13.8282 from the polynomial: Delta 3.0581 and 3.0845, about 10 min each at M 48.

## F3, written 2026-12-25 19:30 UTC: the walk on 48 points, D 14, 13, 12, 11, 10 (kf 21, 23, node 0.8)
Score of F2: kf 27 - kf 25 at D 14.2032 was 8.3e-8 (forecast < 1e-8: failed). D 16.5157 at node 0.8 gave 2.773104323 at
kf 23 (forecast 2.773104343 +- 2e-8: 2e-8 low, at the edge).
Time: 3 threads beside the M 64 solve, 6-7 min per stage, 12-15 min per D, done by about 20:45.
Result: Delta 3.0581 (14.0157 is skipped), D 14 3.06, D 13 3.22 (+- 0.02), D 12 3.396, D 10 3.91. kf 23 - kf 21 grows to
above 1e-5 by D 11, and Newton stops converging at D 11 or 10.

## F4, written 2026-12-25 23:25 UTC: the walk with tied tails (M 32, kf 13, tail 11), D 14.0157 to 5
Score of F3: the plain 48-point walk failed at its first point (predicted start outside Newton's basin): failed.
Time: 6-10 min per point beside the kf 15 checks; D 10 by 00:30, D 8 by 01:15.
Result: kf 15 - kf 13 stays below 2e-5 down to D 12 and grows to 1e-3 near D 9; the walk stops between D 10 and D 7,
where 31 harmonics no longer resolve the fields (ratio e^-0.85/Delta).

## F5, written 2026-12-26 00:26 UTC: D 14.2032, M 64, kf 23, first node 0.07 (third_s3 from the regridded state), 3 threads
Time: 60-90 min on the loaded machine. Result: converges; Delta within 1e-8 of the node-0.1 value 3.03257073619; center rows move under 1e-24.

Score F5 (00:31 UTC): converged, Delta 3.0325707360919, 9.7e-11 from the node-0.1 value: hit. Time 4 min of solve, not 60-90: missed (the start was far closer than assumed).

Score F4 (02:22 UTC): kf 15 - kf 13 was -5.1e-7 at D 14, -4.5e-6 at D 12 (under 2e-5 as forecast). D 10 by 00:30: missed by
hours (the machine at full load, and two restarts: nodes 0.7 and 0.8 mixed; first node 0.1 past the center series' radius at D 11).

## F6, written 02:22 UTC: walk at first node 0.07, D 11.5 to 8 (M 32, kf 13)
Time: 25 min a point; D 10 by 03:40, D 8 by 05:20.
Result: D 11.5 re-solved agrees with the first-node-0.1 value to 1e-10; the center check needs a first node of 0.05 by D 8 or 9;
Delta(11) = 3.62335, Delta(10) near 3.92.

Score F6 (02:40 UTC): the re-solve at D 11.5 moved Delta by 1.6e-5, not 1e-10: failed. The cause was not the node: the tie is
built from the start state's c11/c9.

## F7, written 02:43 UTC: --tail=5 (ties from c5/c3) at D 11.5 from two starts, and D 14
Time: 30 min. Result: the two D 11.5 values agree to 1e-7; D 14 is within 2e-6 of 3.060306.

Score F7 (02:56 UTC): D 11.5 from two starts 3.503508035671 and 3.503508036672 (1.0e-9): hit. D 14 3.0603057329: hit.

## Final scores, 04:10 UTC
F2 (D11.5 to 12.5 and the grid below D 14): the walk on 32 points reaches D 10.5; grids of 64 and 96 were not needed there.
F3 (kf23 - kf21 over 1e-5 by D 11, plain Newton failing at D 11 and 10): the failure of plain Newton was real; the growth
of the truncation was the tie's doing, and with ties on c5/c3 kf 15 - kf 13 is 1.5e-6 at D 12: missed.
F6: D 11 3.623409 (forecast 3.62335): within 6e-5. D 10 was ended unfinished on t5's order; the series has 3.911370.
