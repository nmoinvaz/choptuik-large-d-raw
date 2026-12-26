# Forecast for the four boxes, written 2026-12-26 02:35 UTC, load 49.11 52.39 70.05

A node of box 1 took 46 s of CPU and 103 s of wall time in the pilot (logs: one node, cached norms).

| box | nodes | X.npy | s of CPU a node | wall | result expected |
|-----|------:|-------|----------------:|------|-----------------|
| 1 | 25 | yes | 46 | 45 min | every control passes, norms differ by 0, Z 0.7009, R 9.17e-14 |
| 2 | 25 | no | 46 | 45 min | norms differ by 0, tF control within 1e-8, Z 0.8577, R 2.38e-12 |
| 3 | 61 | yes | 55 | 2.0 h | norms differ by 0, Z 0.8824, R 1.44e-13 |
| 4 | 55 | no | 60 | 2.0 h | norms differ by 0, Z 0.9589, R 1.46e-14 |

End about 08:00 UTC, against a cap of 08:05 UTC. It is tight: the wall time follows the load.

## Second forecast, 2026-12-26 04:19 UTC (one process per node)
Box 2 ends 04:40, box 3 05:50, box 4 07:05. Every node: norms equal the stored ones bit for bit. Without X.npy (boxes 2 and 4) tF and tV of every node follow from one |X'| within the tolerance.

## Score, 2026-12-26 07:10 UTC (times: mtime of logs/box<n>.log)
First forecast: box 1 ended 04:06, about twice the 45 min forecast (one long process, about 220 s of wall a node).
Second forecast: box 2 04:40 against 04:40; box 3 05:46 against 05:50; box 4 06:46 against 07:05.
Result: boxes 1 to 3 as forecast (norms equal). Box 4 wrong: the norms differ at 10 of 55 nodes, and no file was written.

## Lean CI run 51916230002, written 2026-12-26 07:34 UTC
Forecast: ends 08:05-08:20 UTC (recent runs took 32-46 min). Build passes. Review files pass with error counts 20, 20, 20, 2 (less sure of the counts than of the build: no Lean run here).
Score (run ended 2026-12-26 08:06 UTC, failure): time inside the range; build passed; counts wrong (got 24, 22, 22, 2:
each wrong_*_cos theorem raises two errors).

## Lean CI run 51919727366 (24569eadc), written 2026-12-26 08:08 UTC
Forecast: ends 08:37-08:50 UTC. Build passes. Review files pass with error counts 24, 23, 17.
Score (run ended 2026-12-26 08:57 UTC, success): time wrong, 7 min past the range (48.5 min in all); build and error
counts right.
