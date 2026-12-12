# cont384 walk, taken over by the dh610 t2t session (forecasts before each launch, scored after)

## Step 4: D 3.0184 (cubic through nh 3.0193, 3.0202, 3.0211, 3.0220; unit i1153c4b, started 16:48:47 UTC by the earlier session)

Written at 17:05 UTC with call 1 running (started 16:49:13), so it is a forecast of calls 1 to 5 as seen from here. Start |F| is known: 4.68e-3
(t5's forecast: about 4e-3, so hit).

- Calls to tol 1e-12: 5 (P 0.5), 4 (P 0.35), 6 (P 0.1). The 3.0193 step needed 5: |F| 4.2e-3, 7.1e-6, 4.4e-6, 1.8e-7, 5.2e-10, 1.3e-14.
- Time per call 41 min (range 38..48; 3.0193 ran 2450 s per call at load 5 to 6, with the 10-thread job alone). Step 3.4 h (range 2.7..4.1),
  ending about 20:15 UTC (range 19:30..21:00). t5's forecast: 3 h with 4 calls of 44 min.
- Call 1 |F| after 1.1e-5 (range 1e-6..1e-4; 3.0193: 7.1e-6, 3.0202: 2.3e-6).
- p1 top band .95-1 at 3.0184: 1.46e-2 (range 1.36e-2..1.60e-2), from 1.23e-2 at 3.0193 and x1.187 per 0.0009. Stop line 0.05: P(above) < 0.001.
- Delta(3.0184) - Delta(3.0193): -1.124e-2 (range -1.117e-2..-1.131e-2; the last differences -1.0589e-2, -1.0800e-2, -1.1022e-2).

Scored (20:49 UTC; the step ended 20:47:46 UTC, rc 1, not converged):
- Start |F| 4.676e-3: hit (t5: about 4e-3; mine, known at writing, 4.68e-3).
- Calls to tol 1e-12: MISS. The six calls (it_max) ended at |F| 6.60e-6. I gave 5 (P 0.5), 4 (0.35), 6 (0.1) and nothing for a stall.
  |F| after each call: 4.60e-3, 3.45e-3, 1.56e-4, 4.13e-5, 1.21e-5, 6.60e-6. Call 1 took a damped step (lam 0.0156, max|dz| 8.3e2), call 2 lam 0.25;
  from call 4 lam 1 with max|dz| 2.7, 1.2, 0.99 (3.0193: 7.8e-1 at call 3, then 1.4e-1 and 2.2e-4).
- Call 1 |F| after: MISS, 4.60e-3 against 1.1e-5 (1e-6..1e-4).
- Time per call: hit, 2337..2456 s (39..41 min) against 41 (38..48). Step 14338 s = 3.98 h against 3.4 h (2.7..4.1): inside the range only because the call count
  was capped at 6.
- p1 top band .95-1: the start state reads 1.47e-2 (forecast 1.46e-2, 1.36e-2..1.60e-2): hit. The last iterate reads 1.58 (bands .8-.9, .9-.95: 9.98e-1, 1.48),
  so Newton put O(1) into k/M above 0.8 and the stop rule on the top band holds for the iterate, not for a converged state.
- Delta(3.0184) - Delta(3.0193), against the stored 3.0193 Delta 2.1947123741127874: start state -1.12538e-2, last iterate -1.12529e-2 (not converged; Delta
  moves by 2e-6 between calls). Forecast -1.124e-2 (-1.117e-2..-1.131e-2): inside.
Walk stopped here by rule (not converged, rc 1). No D 3.0175 build was made. Waiting for t5.
