### Step 4: cut 1 and cut 2 are not composed (decision, 2026-11-30)

multishoot's `jacobian_sub_tangents` is not built, and no running far point is rebuilt for cut 2. Cut 2 ships as an opt-in for qd Jacobians (n = 4) after multidouble 5.3.0, with the far-point table above as the guide.

Reason: at D 100000, 8 threads, win2, cut 1 with C columns in flight and cut 2 at n = 4 fit the commit limit only for C <= 6. That is the memory of running n = 4 on 6 threads with no cut 1, so the composition buys nothing.

Prediction, written 2026-11-30 15:42 UTC, before cut 1's C = 1 and C = 2 rows at ks 21000 finished. `peak = P0 - (8 - C) x c x ks + C x e x ks`, with P0 = 81.8 GB (win2's peak commit, build A), c = 6.05 GB per thread (58.7 KiB per order, step 3's qd rings fit: A has no rings, so its true per-thread cost is higher and the model leans high), e = 4.81 GB per thread (46.7 KiB per order, n = 4), ks 100600. Commit limit 108.0 GB, headroom at C = 8 and n = 1 is 26.2 GB.

| C | n = 1, GB | n = 4, GB |
|---|---|---|
| 8 (no cut 1) | 81.8 | 120.3 (over by 12.3) |
| 7 | 75.8 | 109.4 (over by 1.4) |
| 6 | 69.7 | 98.6 (9.4 left) |
| 5 | 63.7 | 87.7 |
| 4 | 57.6 | 76.9 |
| 2 | 45.5 | 55.1 |
| 1 | 39.5 | 44.3 |

The table counts the horizon columns only: it takes the light columns' peak to be lower, and it does not predict the time at C < 8, which cut 1 trades for memory (+9.5% at C = 1 on 2 threads, ks 21000, measured). `scripts/compose.py` prints it.
