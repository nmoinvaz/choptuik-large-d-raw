# Forecasts for the main run (written 08:05 UTC 12 Dec, before it starts)

Pilot read: t128 = 952 s (factor), lam 6.3317291479938918259, 3 steps.

| quantity | forecast | range |
|---|---|---|
| LU seconds | 14570 s (15.3 x 952) | 11000 - 22000 s |
| peak memory | 14.5 GB | 13 - 16.5 GB |
| steps | 4 | 3 - 6 |
| lam | 6.40 | 6.33 - 6.55 |
| gamma = 1/lam | 0.156 | 0.153 - 0.158 |

Basis: LU cost scales as M^3 at the same nodes; the matrix is 12.7 GB in double-double; lam from the trend of gamma
between D 3.5 (0.3224) and D 3.044375 (0.1579), which flattens, so lam rises slowly past 6.33.
Run: HP_DENSE_M_MAX=320, --max_it 16, sigma 6.45.

# Scored (14:25 UTC 12 Dec)

| quantity | forecast (range) | read | verdict |
|---|---|---|---|
| LU seconds (factor row, columns + LU) | 14570 (11000-22000) | 21676 | in range, 1.49 x forecast |
| peak memory | 14.5 GB (13-16.5) | 13.49 GB max RSS (`/usr/bin/time -v`, 12.9 GiB) | in range |
| steps | 4 (3-6) | 8 | missed high |
| lam | 6.40 (6.33-6.55) | 6.5129236738517284 | in range, 0.11 high |
| gamma | 0.156 (0.153-0.158) | 0.15354087504738133 | in range (low end) |

The pilot's 15.3 x t128 forecast assumed the cost scales as M^3. The factor took 22.8 x t128. RSS stayed at 1.5 GB for
6 h and passed 10 GB at 14:07 UTC (`phase.log`); the factor row came at 21702 s, 14:07 UTC. The two coincide within the
poll (15 s) and the start time (about a minute), so the column phase took essentially all of the 6 h and the dense LU
no more than a minute or two by this marker. The column phase is not an M^3 cost.
