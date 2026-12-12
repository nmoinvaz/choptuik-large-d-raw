# Result: D 3.5 M 256 -> 320 (tag lift1231w), 2026-12-12 05:38 UTC, forecast in predict_D3.5_M320.md

Machine dh610, 10 threads, nice 10, started 04:52 UTC after i1231v was stopped. The solve ended 05:38 UTC (46 min wall; rc 0, the timed Newton step 454 s). Pass 1: 2 Newton calls (1021.5 + 1145.9 s), 1087 steps; pass 2: 1 call (426.8 s), 452 steps.
States: `states/lift1231w_D3.5000_M320.npz`, `states/lift1231w_p1_D3.5000_M320.npz` (cmp equal to the run's). Records: `out/lift_D3.5_M320_points.jsonl`.

| quantity | forecast | measured | score |
|---|---|---|---|
| start \|F\| | 1e-11 (1e-13 .. 1e-8) | 7.5e-13 | inside range |
| \|F\| after call 1 | 1e-22 (1e-25 .. 1e-17); P(fall >= 1e4x) 0.9 | 1.10e-24 (cut 6.8e11x) | inside range, pass |
| row \|F\| | 1e-28 (1e-29 .. 1e-25) | 3.12e-29 (pass 2: 5.88e-30 -> 3.12e-29, the residual floor) | inside range |
| wall | 45 min (30 .. 90) | 46 min | hit |
| peak RSS | 2.6 GB (2.2 .. 3.5) | 2.32 GB | inside range |
| Delta(320) - Delta(256) | 2e-23 (1e-26 .. 1e-19), P(negative) 0.5 | -1.33e-24 | inside range, negative |

Delta(320) = 3.4227909330884545 + 1.3375181183218245e-16 (hi + lo of the pass 2 record; pass 1's lo is 1.337518118321811e-16). The M 256 row (the input's last entries) is
the same hi with lo 1.3375181316214243e-16. The difference is -1.32995998e-24, exact in decimal from the lo parts. The table's M 256 row err was 4.2e-18.
Error bar: a difference of two converged solves at one D, a spread of two solves, not an enclosure: the M 256 row's truncation error (M 320 taken as the reference).
