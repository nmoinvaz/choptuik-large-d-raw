Written 2026-11-30 16:42 UTC. The C = 1 row has finished; the C = 2 row (started 16:39:53 UTC) has not.

C = 1 against `prediction_cut1_s20.md` (written 15:43 UTC), dd Jacobian, D 20000 (S20), ks 21000, 4 threads, one run each:

| | predicted | measured |
|---|---|---|
| Jacobian peak, MiB | 794 (-60%) | 1000.0 (-50.0%) |
| Jacobian seconds | 3900 to 4000 (+7 to +10%) | 3692.6 (+1.2%) |
| residual peak, MiB | not predicted | 1352.9 (C = 0: 1386.9) |

The peak is 25.9% above the table, so the table's per-thread cost (19.6 KiB per order) and shared part (17.7) were off. The
alternative of the addendum (the Jacobian's profile holds the residual's 1387 MiB, so C = 1 cannot go below it) is refuted: 1000 < 1387.
The seconds were over-predicted: the Jacobian is +1.2% (the residual, which does not depend on C, differs by +6.5% between the
two runs, so the time difference is within the run-to-run spread).

Fit to the two measured rows (peak = shared + C x per, C = threads in flight at C = 0):
per thread-column 333.3 MiB = 16.3 KiB per order, shared 666.7 MiB = 32.5 KiB per order (17.7 at D 1291: shared grows with D here).
The C = 1 profile has 11 allocations of 20.51 MiB on one thread where C = 0 has 44 on four: the big allocations scale with C.

Prediction for C = 2 (made from the two rows, before the third finishes):

| C | peak MiB | against C = 0 | Jacobian s |
|---|---|---|---|
| 2 | 1333 | -33.3% | 3650 to 3750 (within 3% of C = 0) |

If the C = 1 peak sits on a phase that C does not touch (light columns at four threads), C = 2 would read near 1000 to 1100 MiB.
