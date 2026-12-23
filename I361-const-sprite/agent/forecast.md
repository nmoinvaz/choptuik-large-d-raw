# Forecast

- `route3_const_interval.py --scan 4.2 data/route3_const_interval.csv` (started 19:3x UTC, clock of `date -u`): about 15 min.
  Forecast: every row closes at K = 4.2 for r up to 1e-2 and at M=3's radius 1.56e-2; the bisection ends between 0.0206 and 0.0208
  (the first, unfixed run gave 0.02072 to 0.02077); smallest K rises from 4.049 (r = 0) to 4.16 (r = 1.56e-2).

## Score
- The scan took about 10 min of wall time by the `date -u` clock (19:2x to 19:35), under the 15 forecast.
- Rows: all close, as forecast. Bisection: 0.02074 closes, 0.02077 does not (16 pieces), inside the forecast 0.0206 to 0.0208.
- Smallest K: 4.0486 at r = 0 and 4.1618 at M = 3's radius, as forecast (4.049, 4.16).
