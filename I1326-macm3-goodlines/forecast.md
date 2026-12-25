
## Part 2 forecast (2026-12-24 21:36 UTC, before any ray was computed)
Measure: m = min over x0 of (x0 - P1)/(x0 (1 - x0)), P1 = 0 for a ray that reaches the center; m <= 0 means a closed ray.
Horizon limit: m(1) = exp(pi kappa / omega) - 1, kappa = 1 - <c_x(theta,1)>, c_x(.,1) = (D-3)(a_h^2 - 1).
- First solution: m > 0 at every D. Near D = 3 the factor D - 3 drives kappa to 1, so it moves away from a closed ray.
- Second solution: m > 0 at every state from D 80 to 7.5. m falls as D falls, but its extrapolation stays above 0 at D = 3.
- Run time: under 2 min for a state with M <= 96, up to 20 min for M 320-512.
Verdict forecast: neither heads for a closed ray above D = 3.

Rerun of the 22 rows made before the chained reader, final code, 3 processes (written 2026-12-25 02:43 UTC):
every row equal to the committed one in kappa and drop to the 6 printed digits; 45 min wall.

Score of the part 2 forecast (written 2026-12-24 21:36 UTC):
- m > 0 at every state: right.
- First solution, "D - 3 drives kappa to 1": wrong. kappa is 0.721 at D 3.0088, since <a_h^2 - 1> grows like
  1/(D - 3). It does move away from a closed ray.
- Second solution, extrapolation above 0 at D = 3: right for the four forms that pass the test, wrong for 1/(D - 2).
- Run time: wrong. The large-M states took far longer than 20 min with one series per point.
- Verdict: held.
Score of the rerun forecast: all 22 rows equal in every column: right. Wall 10 min 27 s against 45 min: wrong.
