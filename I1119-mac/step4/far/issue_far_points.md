### Step 4, cut 2: what n = 4 adds at the far points (prediction, no far-point run)

For the opt-in qd path (n = 4, dd stays at 1 tangent). Nothing here was run at these sizes: the extra is arithmetic on the measurement below, the bases are the coordinator's, measured 2026-11-30 14:5x-15:2x UTC.

**Formula.** `extra = E x ks x T`, with `E = 46.7 KiB per series order per thread`. The input is the qd Jacobian at D 1291 (S13), ks 2400, 4 threads, n = 4 against n = 1: (919.0 - 480.9) MiB = 438.1 MiB, over 4 x 2400 thread-orders. I assume the extra is linear in ks (the dd slope at ks 21000 predicted qd n = 8 at ks 2400 to 0.05%) and that all of it is per thread. I measured n = 4 only at 4 threads, so I cannot split a shared part from the per-thread one; if some of it is shared, the extra at T > 4 is overestimated, so the figures lean high. I also assume `E` carries from D 1291 to the far points, which no run tests. The only support is step 3's qd fit from the same D 1291 state: its rings model gives 46.7 GiB for the horizon part at ks 100600 and 8 threads, against 52.7 GiB (56.62 GB) peak working set on win2's run, 11% under with the matrix on top and a build (A) that has no rings.

| point | machine, threads | extra GiB (GB) | measured base | base + extra | free | n = 4 |
|---|---|---|---|---|---|---|
| D 10000, ks 10600 | dh170, 8 | 3.78 (4.06) | 12.18 GB (cgroup MemoryPeak, page cache included) | 16.24 GB | 18 GB of 31 | fits, 1.8 GB left |
| D 32000, ks 32700 | dh610, 6 | 8.74 (9.38) | 24.43 GB (cgroup); 20.73 GB peak RSS over the first 3 h of the tail | 33.81 / 30.11 GB | 45 GB of 62 | fits, 11 to 15 GB left |
| D 50000, ks 50600 | mm5, 10 | 22.54 (24.20) | not measured; step 3's qd model, horizon part only: 22.2 GB (rings and window) to 31.3 GB (rings) | 46.4 to 55.5 GB | about 44 GB of 48 | does not fit by the model |
| D 100000, ks 100600 | win2, 8 | 35.84 (38.49) | system peak commit 81.8 GB of a 108.0 GB limit; the run's own peak working set 56.62 GB | 120.3 GB commit | 26.2 GB minimum headroom | does not fit, 12.3 GB short |

- D 10000 and D 32000: the bases are cgroup peaks, an upper bound on the process, so the margins are at least these. dh610 runs other projects' jobs.
- D 50000: the model leaves out the matrix and the other columns, so the true base is higher. At 44 GB free the model's largest T with n = 4 is 9 on the window build and 7 on the rings build. n = 1 fits at 10 threads (22.2 to 31.3 GB).
- D 100000: the binding number is the 26.2 GB minimum headroom of the commit limit, not the 95.5 GB of RAM. The extra is 38.5 GB, so n = 4 at 8 threads does not fit without cut 1. Without cut 1 it fits at 6 threads or fewer (98.6 GB commit, 9.4 GB left). The mem.log is not in the raw repo yet; these are the coordinator's readings of it.
- Units: the first figures I was given (4.0, 9.2, 23.6, 37.6 GB) are KiB x ks x T / 1e6, so they read low; the byte-exact numbers are above, in GiB with GB beside. `scripts/far_points.py` prints the table.

Cut 1 + cut 2 at D 100000 on 8 threads follows with cut 1's C = 1 and C = 2 rows.
