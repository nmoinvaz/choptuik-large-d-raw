# Cut 2 memory predictions, written 2026-11-30 15:00 UTC, before any qd row ran

Measured (macbook-air-m3, D 20000 S20, M 32, ks 21000, 4 threads, dd Jacobian, commit 14b67244):

| tangents | Jacobian peak MiB | Jacobian s |
|---|---|---|
| 1 | 1999.9 | 3650 |
| 2 | 2679.7 | 3682 |

Slope: 679.8 MiB per extra tangent = 8.29 KiB per order per thread (679.8 x 1024 / (4 x 21000)).
One extra dd tangent adds 2 doubles to each series scalar.

Predicted, not measured (dd n=4 and n=8 were dropped, t5):

| tangents | Jacobian peak MiB |
|---|---|
| 4 | 4039.3 |
| 8 | 6758.5 |

Predicted qd (4 parts), D 1291 S13 (M 32 as in S20), ks 2400, 4 threads: one extra tangent adds 4 doubles, twice dd's 2,
so 16.6 KiB per order per thread = 155.4 MiB per extra tangent. To check against the rows:

| tangents | Jacobian peak MiB over n = 1 |
|---|---|
| 2 | +155 |
| 4 | +466 |
| 8 | +1088 |
