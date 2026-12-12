# Main run stopped by the coordinator

Stopped 2026-12-12 10:46 UTC (`systemctl --user stop i1274-main`, which ends the timeout wrapper, /usr/bin/time and python
2333584), 1 h 59 min after its start at 08:47 UTC. Reason (t5, hc): the run shares dh610's 12 cores with the M 384 walk
(#1153), the critical path of #1274, which ran 40% slow beside it (call 4 at 90 min against 65). The dense cross-check
stays at D 3.04 (dh170 against mm5), and mm5 reruns D 3.043 M 320 in block storage.

State when stopped: still in the column phase. `rss.log` (every 30 s, kB: current and peak) reads 1 327 356 at 10:12:41
and 1 427 964 at 10:46:12. The jump to about 14 GB that marks the end of the columns (multishoot `mode_matrix_real`
forms every column first and allocates the dense matrix after the last, t5 10:15 UTC) had not come. So the column phase
at M 320 took more than 1 h 59 min on 8 threads beside the walk, and the LU, the steps and lam were not reached.

No `rii_m320.rc` and no result row exist. `rii_m320.log` holds the one line printed before the columns started
(|F| 1.078e-27).
