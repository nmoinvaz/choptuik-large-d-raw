# Forecasts (written before the runs; scored after)

- estimate (J 68, M 29 big; block J 56, M 21; rho 0.05): about 6 GB, 10 to 15 min. Forecast: weighted return and
  leakage both near 1 (0.9 to 1.1), since J 56 M 15 gave 1.09 and J 40 M 21 gave 1.095. Runs inside the 8.5 GB cap.
- estimate (J 72, M 29 big; block J 64, M 25; rho 0.05): about 7.5 GB, 5 to 10 min. Forecast: weighted return and leakage
  0.97 to 1.03 (extrapolating 1.062/1.089 at J 56, M 15 and 1.152 to 1.030 from M 15 to 21 at J 56 is no clean
  extrapolation); if the peak memory is above 8.5 GB the cap stops the run.

## Scores
- estimate (68, 29; block 56, 21; rho 0.05): forecast 0.9 to 1.1, measured 1.0295 (inside). Run time about 1 min, not 10 to 15.
- estimate (72, 29; block 64, 25; rho 0.05): forecast 0.97 to 1.03, measured 0.862 (better than forecast, outside); peak
  memory was under the cap. Run time about 6 min.
