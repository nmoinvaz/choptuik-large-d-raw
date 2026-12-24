# Forecasts

## 1. centre (written 2026-12-24 12:03 UTC)

10 nodes on [0, 1/2000], block J=60 M=51, state 70 x 91, 176 bits, 3 threads.
Forecast: 15 min (6 to 30), converges at every node, peak memory under 4 GB.

Score 1: 10.6 min (12:03:41 to 12:14:24), converged at all 10 nodes, peak 1.6 GB. Inside the forecast.

2 (12:20 UTC): pilot, interval [0, 1/20000], block 60x51, 3 threads. Forecast: 8 min (4 to 20), peak under 8 GB, Z between 0.8 and 1.1.

Score 2: pilot [0, 1/20000] full block: 7.7 min, peak 6.7 GB, Z = 0.703 (below the forecast range), closes. Two earlier starts stopped early (Lemma 1 at rho-prime = 7/128 on the small pilot, then on the disc R = 4e-3 at level 61).

3 (12:40 UTC): interval 3 of 4, [3.75e-4, 5e-4], 3 threads. Forecast: 8 min (7 to 12), peak 7 GB, Z = 0.75 (0.65 to 0.9), closes (I give it 0.7; Y0 Z2 margin is the risk).

Score 3: 6.9 min, peak 7.2 GB, Z = 0.750; does NOT close (I had given closing 0.7): Y0 = 2.9e-11 against 1.3e-11 needed, from the e-interpolation error of the degree-9 centre.

4 (12:50 UTC): centre at degree 11 (12 nodes), 3 threads. Forecast: 13 min (11 to 18). Then interval 3 closes with Y0 about 1e-12 (0.8e-12 to 3e-12), Z unchanged 0.75.
   Scored (13:02 UTC): centre took 15.4 min (inside 11 to 18, over the 13), centre.log. Interval part below.
   Interval part (13:05 UTC): wrong. The t^0 defects are the same at degree 9 and 11, so the low error was not the e-interpolation. It is the cut of the stored fields at |mu| <= 91 (2p|cY| over |mu| > 91 at p = 61 is 1.4e-19, the dZ defect there). Run stopped by me, no verdict.

5 (13:05 UTC): centre with |mu| <= 111, 3 threads. Forecast: 19 min (16 to 25). Then interval 3 closes with Y0 below 3e-12, Z unchanged 0.75, peak under 8 GB.
   Score 5 (13:26 UTC): centre took 15.9 min (below the 16 to 25 range). Interval 3 closes, Y0 = 8.1e-13, Z = 0.750, peak 7.6 GB, 5.6 min. Inside.

6 (13:27 UTC): intervals 0 (with a 12-column probe), 1, 2, two processes of 3 threads after 13:30. Forecast: all close, Z 0.65 to 0.8, probe 0 columns above bound, all done by 13:55 (13:48 to 14:05).
   Score 6 (13:43 UTC): all four close and join, Z 0.71 to 0.75, probe 0 of 12 above bound. Done at 13:43, before the 13:48 to 14:05 range.

7 (13:44 UTC): controls e0centre, drope, ainv on interval 3 and probe_mutate=outside on interval 0. Forecast: all four exit nonzero, done by 14:05 (13:58 to 14:20).
   Score 7 (13:58 UTC): gap, e0centre, drope and ainv exit 1 as forecast. Wrong on the probe: --probe_mutate=outside exits 0, no column above bound at t + 2. Replaced by noinverse, which changes the program's hash.

8 (13:59 UTC): all records again on the final program, one at a time on 6 threads. Forecast: same verdicts, probe 0 above bound, noinverse fires, done by 14:45 (14:35 to 15:00).

Score 8 (14:24 UTC): verdicts as forecast (intervals and cover exit 0, gap exit 1, probe 0 above bound). Records stopped counting before the controls finished: the program then got a guard against python -O, so all is run again.

9 (14:24 UTC): all records on the final program after the old driver ends (about 14:36), 6 threads. Forecast: same numbers to the printed digits, every control exit 1, done by 15:12 (15:05 to 15:25).

Score 9 (15:26 UTC): same numbers to the printed digits, every control exit 1, done at 15:24. Inside the range (15:05 to 15:25), 12 minutes over the point.

10 (15:26 UTC): centre again on the final program, 3 threads as before. Forecast: exit 0, same sha256 0165032f, 15 to 19 min.

Score 10 (15:39 UTC): exit 0, same sha256, 13.1 min. Under the range.
