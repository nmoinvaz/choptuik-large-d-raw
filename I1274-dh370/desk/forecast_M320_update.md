# Update to forecast.md, written 2026-12-13 08:13 UTC after job 1 (M 384) and before job 2 (M 320) started

Job 1 read: Newton 7386 s (forecast 12000), factor 40599 s (45000), whole run 51386 s (62000), RII steps 9 (4) at 217-384 s (200), lam 7.41443 (7.51).
The M 384 factor came in 10% under; the Newton step 40% under. M 320 forecasts scaled by that ratio (M^2.6 for the factor):

| quantity | M 320 |
|---|---|
| chart check |F| | read 7.3e-27 (forecast 1e-13, missed low: the stored state is solved on this layout) |
| Newton step ends below 1e-20 | yes (|F| starts at 7e-27: the step cannot cut 10x; no stop on that, the floor reading of the job rule) |
| Newton step seconds | 5000 (3000-9000) |
| factor seconds | 25000 (15000-45000) |
| RII steps | 9 (4-10), 150 s each (70-300) |
| whole run | 34000 (22000-60000) |
| peak RSS | 3.4 GB (2.7-5.5) |
| lam within 1e-8 relative of the M 384 lam, gamma(384) - gamma(320) | within 1e-8 |
