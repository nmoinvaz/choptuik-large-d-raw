# Forecasts for the D 3.035 run (M 320), written before it started

Written 2026-12-12 07:59 UTC, after the pilot (lam 6.3317291479938918259, LU t128 = 830.8 s on 8 threads, peak RSS 2.43 GB,
n 11264) and the chart check (|F| 3.832e-16; control `--mutate=chart` 6.815e-09). The main state has n = 28160 (M 320, K 21).

| quantity | forecast | range | basis |
|---|---|---|---|
| LU seconds (`factor` row `sec`) | 13,000 s (3.6 h) | 11,000 to 18,000 s | t128 x (28160 / 11264)^3 = 15.6 x 830.8 s; the task's 15.3 x t128 gives 12,700 s. A dense LU of a 12.7 GB matrix is more bandwidth-bound than the 2 GB one, so the upper end is wider. |
| peak memory (`/usr/bin/time -l` maximum resident set size) | 14.5 GB | 13.2 to 15.5 GB | dense dd matrix 28160^2 x 16 B = 12.69 GB; the pilot's peak was 1.20 x its matrix (2.43 / 2.03 GB), which would give 15.2 GB if it all scales |
| steps to |dlam| <= 1e-13 |lam| and correction <= 1e-13 | 5 | 4 to 8 (default max_it 8) | the pilot took 3 with |sigma - lam| 7e-5 and a per-step factor near 1e-6, so about |sigma - lam| / 70; here |sigma - lam| is about 0.2, a factor near 3e-3 per step |
| lam at D 3.035 | 6.88 | 6.75 to 7.05 | stored gamma: 0.15793474 at D 3.044375, 0.32239 at 3.5, 0.33684 at 3.6 (hp/data/gamma_all.csv); the local exponent d ln gamma / d ln(D - 3) is 0.241 at D 3.55, 0.295 at D 3.27 and rises toward D 3, about 0.35 at D 3.04, so gamma = 0.1454 and lam = 6.88; exponents 0.30 and 0.40 give 6.80 and 6.96 |
| total wall time | 3.9 h | 3.4 to 5.2 h | load and plan about 1 min, LU, then about 2 min per step (the pilot's steps took 15 to 23 s at n 11264, 6x more at n 28160) |
| result's max abs M(lam) x / max abs x | below 1e-15 | 1e-20 to 1e-16 | the pilot's was 1.7e-20 |

The run uses `--max_it 16` in place of the default 8: the factors are not stored, so a run that stops at 8 steps unconverged
would cost another LU. The stopping rule is unchanged, so a run that converges within 8 steps stops at the same step.

# Revised forecast for the block-storage run (written 2026-12-12 09:12 UTC, in the command that starts the run)

The dense forecast above is void: `mode_lu` refuses the dense path at M 320 (HP_DENSE_M_MAX 128), and the coordinator moved the
run to `--storage block` (commit 65bdff00). The block pilot (M' 128, `pilot/rii_m128_block`) gave lam 6.3317291479938918259,
the dense pilot's digits, in the same 3 steps; factor 825.2 s against the dense 830.8 s; peak RSS 0.485 GB against 2.43 GB.
The block factor time equals the dense one, so the cost sits in forming the columns, not in the LU.

| quantity | forecast | range | basis |
|---|---|---|---|
| factor seconds (`factor` row `sec`) | 6,200 s (1.7 h) | 5,000 to 9,000 s | 825 s x 7.5 (n columns grow 2.5x, each column's cost 1.2 x (320/128) times the plan steps, the coordinator's count) |
| peak memory (`/usr/bin/time -l`) | 2.0 GB | 1.2 to 3.0 GB | the pilot's 0.485 GB is about 0.2 GB of interpreter plus 0.3 GB of blocks; blocks grow as M^2 (6.25x) |
| steps | 5 | 4 to 8 | unchanged from above |
| lam | 6.88 | 6.75 to 7.05 | unchanged from above |
| total wall time | 2.0 h | 1.6 to 2.8 h | factor, then about 2 to 3 min per step (the pilot's steps took 15 to 22 s at n 11264) |
| max abs M(lam) x / max abs x | below 1e-15 | 1e-20 to 1e-16 | the pilot's was 1.7e-20 |

# Scoring of the D 3.035 block run (scored 2026-12-12 15:47 UTC, from `main/rii_m320_block` and its `.log`)

| quantity | forecast (range) | measured | verdict |
|---|---|---|---|
| factor seconds | 6,200 s (5,000 to 9,000) | 21,620 s | missed high, 3.5x over the central value |
| peak memory | 2.0 GB (1.2 to 3.0) | 2.59 GB max resident set, 2.54 GB peak footprint | in range |
| steps | 5 (4 to 8) | 9 | missed high (default max_it 8 would have stopped at step 8, dlam -1.2e-12 above the bar 6.7e-13) |
| lam | 6.88 (6.75 to 7.05) | 6.7475864333724909 | missed low by 0.0024 |
| total wall | 2.0 h (1.6 to 2.8) | 23,422 s = 6.51 h | missed high |
| max abs M(lam) x / max abs x | below 1e-15 (1e-20 to 1e-16) | 4.435e-15 | missed high, and above the run's bar 1e-15 |

What the misses were:
- The factor took 26.2 x the M' 128 block pilot's 825 s (user CPU 26.3 x, 7.2 cores busy in both), not 7.5 x. Counting n
  columns (2.5 x) times a per-column cost that grows as M^2 (6.25 x) gives 15.6 x, and the rest would be the plan's step count
  (a ratio of 1.7); the plan's step counts were not read.
- The steps: |sigma - lam| was 0.048, and the late steps shrink the correction only 34 x each (dlam ratios -0.029 to -0.030),
  where the pilot's shrank 1e6 x. The "about |sigma - lam| / 70" per-step factor in the forecast was fitted to the pilot's
  7e-5 and does not hold at 0.048.
- lam: the local exponent d ln gamma / d ln(D - 3) between D 3.044375 and 3.035 is 0.268, not the 0.35 assumed.
