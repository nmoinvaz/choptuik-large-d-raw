Forecast (t5, before the run): 5 multipliers outside, |R| 1.457e12 within 0.1 %, left side of the criterion 1.6e-3 to 2.5e-3 (float64 at K 400: 1.6e-3; K 256 costs about 15 %), so it closes. Monodromy radius about 1.3e-20. Time 1.5 to 3 h on 4 shared cores. If the left side is above 0.05 or the count is not 5, stop and find the cause.

## Second assembly (written 2026-12-25 21:08 UTC, before the run)

The steps of the first run with the profile and the budget of wip/i361-ball-close a9a93d9aa. The float64 row is 2.463e-3. The first run's balls
were 1.38 (a1), 1.20 (aD) and 1.17 (adat) times their float64 values, so I expect a1 1.70e-3, aD 1.5e-4, adat 1.3e-3, a_Omega below 1e-5 and
a left side of 3.1e-3 +- 0.3e-3 with five multipliers outside. A left side above 1e-2 means that something is wrong.
