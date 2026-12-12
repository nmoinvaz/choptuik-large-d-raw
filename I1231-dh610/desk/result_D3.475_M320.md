# Result: D 3.475 M 256 -> 320 (tag lift1231x), 2026-12-12 06:31 UTC, forecast in predict_D3.475_M320.md

Machine dh610, 10 threads, nice 10, started 05:46 UTC (unit i1231q, after D 3.5), rc 0 at 06:31 UTC; solve 45 min wall (2702 s). Pass 1: 2 Newton calls (991.5 + 1032.7 s), 1087 steps;
pass 2: 1 call (372.2 s), 450 steps. States: `states/lift1231x_D3.4750_M320.npz`, `states/lift1231x_p1_D3.4750_M320.npz` (cmp equal to the run's). Row: `out/lift_D3.475_M320.jsonl`.

| quantity | forecast | measured | score |
|---|---|---|---|
| start \|F\| | 1e-11 (1e-13 .. 1e-8) | 1.4e-12 | inside range |
| \|F\| after call 1 | 1e-22 (1e-25 .. 1e-17); P(fall >= 1e4x) 0.9 | 2.58e-24 (cut 5.3e11x) | inside range, pass |
| row \|F\| | 1e-28 (1e-29 .. 1e-25) | 3.78e-29 (pass 2: 3.8e-29 -> 3.78e-29) | inside range |
| wall | 45 min (30 .. 90) | 45 min | hit |
| peak RSS | 2.6 GB (2.2 .. 3.5) | 2.35 GB | inside range |
| Delta(320) - Delta(256) | 2e-23 (1e-26 .. 1e-19), P(negative) 0.5 | -1.16e-23 | inside range, negative |

Delta(320) = 3.4116196409124835 + (-1.841746012950168e-16) (hi + lo of the row). The M 256 row (the input's last entries) is the same hi with lo -1.8417458968072682e-16.
The difference is -1.161428998e-23, exact in decimal from the lo parts. The table's M 256 row err was 4.0e-18.
Error bar: a difference of two converged solves at one D, a spread of two solves, not an enclosure: the M 256 row's truncation error (M 320 taken as the reference).
