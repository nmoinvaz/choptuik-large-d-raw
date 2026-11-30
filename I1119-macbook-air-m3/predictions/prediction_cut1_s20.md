Written 2026-11-30 15:43 UTC, while the C = 1 row (started 15:33 UTC) runs; no C row of this list has finished.

Prediction for cut 1 on the dd Jacobian, D 20000 (S20), ks 21000, 4 threads, one run each.
Known: C = 0 peak 1999.9 MiB (97.5 KiB per order), 3650 s. Cut 1 at 2 threads: octo horizon columns at ks 21000 C = 1 against
C = 0: -41.8% peak, +9.5% time; whole octo Jacobian at D 1291, ks 2400: C = 1 -35.7% peak, +6.7% time; C = 2 (= threads) +7% peak, -1.7% time.
No dd per-thread fit exists. Step 3's per-thread cost per part, window build: octo 74.2/8 = 9.3, qd 41.1/4 = 10.3 KiB per order,
so dd is about 2 x 9.8 = 19.6 per thread; the shared 17.7 plus 4 x 19.6 = 96.1 KiB per order, against 97.5 measured at C = 0.
peak(C) = C=0 peak - (4 - C) x 19.6 KiB per order x 21000 / 1024:

| C | peak MiB | against C = 0 | time s |
|---|---|---|---|
| 0 (measured) | 1999.9 | | 3650 |
| 1 | 794 | -60% | 3900 to 4000 (+7 to +10%) |
| 2 | 1196 | -40% | 3600 to 3750 (within 3%) |

Addendum, 2026-11-30 15:43 UTC, still before any C row finished. The residual's own peak in the C = 0 row is 1386.9 MiB
(67.6 KiB per order; 171 MiB at ks 2400 for every precision). If the Jacobian's profile holds that residual's memory, C = 1 cannot go
below it, and the rows would read C = 1 near 1387 MiB (-31%) and C = 2 near 1387 to 1500 MiB. The two readings differ: the table above
takes the Jacobian's peak as shared + T x per thread with no residual floor, as step 3's fit does at D 1291 (qd within 5%).
The rows decide between them.
