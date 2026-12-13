# Forecast, D 3.0120 M 320 (nh3120r), pilot.py 59e8fc156, the flags of nh3115f, tag nh3120f (written 2026-12-13 08:20 UTC, before the run; lane A after the D 3.01075 probe)

Order: t5 hc 08:16 UTC (#1153): the fourth seed for dh610's `--z4`, the stored state just above D 3.0115 on the walk. The walk's D values above 3.0115 are 3.0120, 3.0125, 3.0130 (no 3.01175), so it is D 3.0120: dh610's `nh3120r_D3.0120_M320.npz` (raw 38bcd1fc5, `I1153-dh610/nh/D3.0120/`, sha256 5c155cbefa788967ce3cf7597587a27021775b9881bea8a590066dd494c07633, converged on its own 1623-step plan at |F| 9.39e-29), re-solved on a fresh plan: `--replan --replan_all --tol_step 1e-32 --hmax 0.05 --it_max 8 --tol 1e-26 --floor_cut 10 --threads 10`, the code and flags of nh3115f. The start is when the probe ends (lane A has 10 threads; lane B's 8 are job 2 and job 6).

Plan-only run (`chk_nh3120r/chk.log`, 2 threads, `--it_max 0`): steps per segment [3, 4, 9, 17, 37, 91, 1623, 65, ...] -> [5, 9, 18, 37, 89, 305, 1851, 84, 76, 64, 59, 51, 76, 84, 98, 122, 168, 283, 280, 280] (2388 -> 4039); tilted segment 1623 -> 1851; state 0 |F| 2.73e-10, Delta 2.0955240729922209, margin 5.919e-04, min(c-x) -2.257e-03.

Basis: nh3115f (|F|0 2.24e-9: 8.75e-16 after call 1, 1.54e-27 after call 2, calls 1361 and 1312 s at 4158 steps, 2.71 GB) and nh31125f (|F|0 8.43e-7, calls 1488, 1359, 1623 s at 4619 steps, 2.75 GB). Call 1's c = |F|1/|F|0^2 was 174 for nh3115f and 9.7 for nh31125f. With |F|0 2.73e-10 and c in 10 to 250: |F|1 7e-19 to 2e-17, central c 100: 7.5e-18. Call 2 then ends at the floor (1e-27 to 1.5e-27 in the two earlier runs; dh610's own run on this state reached 9.4e-29).

| quantity | forecast | range |
|---|---|---|
| calls | 2, then reason tol | 2 to 3 |
| \|F\| after call 1 | 7.5e-18 | 7e-19 to 2e-17 |
| \|F\| after call 2 | 1e-27 | 1e-28 to 3e-27 (below tol 1e-26: p 0.9) |
| \|dDelta\| of call 1 | 1.1e-13 (4e-4 \|F\|0, the two earlier runs: +4.3e-4, -3.9e-4) | 1e-14 to 3e-13; the sign is not forecast (the earlier two differ) |
| dDelta of call 2 | 1e-27 in size | below 1e-20 |
| final Delta | 2.09552407299222 (start 2.0955240729922209) | within 3e-13 of the start |
| seconds per call | 1300 s | 1100 to 1700 |
| whole run | 2750 s | 2300 to 3800 |
| peak memory (max RSS) | 2.7 GB | 2.4 to 3.2 |
| converged (\|F\| below 1e-26, reason tol) | yes | p 0.9 |

## Scored (2026-12-13 09:11:31 UTC; `nh3120f/run.log`, `nh3120f_D3.0120_M320.json`)

Converged: reason tol, 2 Newton calls, |F| 2.73e-10 -> 1.81e-17 -> 1.05e-27, Delta 2.0955240729922208 -> 2.0955240729923270, 1851 tilted steps, margin 5.919e-04, min(c-x) -2.257e-03, end rel 2.55e-31. State sha256 96e7f7d3ab19025287cbb14b1bc7b198b371beec4b102e696ddb90c553c88fde.

| quantity | forecast | range | actual | score |
|---|---|---|---|---|
| calls | 2, then reason tol | 2 to 3 | 2, tol | hit |
| \|F\| after call 1 | 7.5e-18 | 7e-19 to 2e-17 | 1.81e-17 | hit, near the top (c = 243, the range's c was 10 to 250) |
| \|F\| after call 2 | 1e-27 | 1e-28 to 3e-27 | 1.05e-27 | hit |
| \|dDelta\| of call 1 | 1.1e-13 | 1e-14 to 3e-13 | +1.06e-13 | hit (sign positive; not forecast) |
| dDelta of call 2 | 1e-27 in size | below 1e-20 | +3.60e-21 | hit on the range; 3.6e6 above the point (the point assumed the floor; the step's |dz| was 8.97e-14) |
| final Delta | within 3e-13 of 2.0955240729922209 | | +1.06e-13 | hit |
| seconds per call | 1300 | 1100 to 1700 | 1343, 1268 | hit |
| whole run | 2750 | 2300 to 3800 | 2724 | hit |
| peak memory (max RSS) | 2.7 GB | 2.4 to 3.2 | 2.71 GB (`time -l`; 2580 MB in the json) | hit |
| converged | yes | p 0.9 | yes | hit |

No miss. Ran beside job 6 (8 threads) and, for 16 min, job 2's `rii.py`; the call times were within the forecast.
