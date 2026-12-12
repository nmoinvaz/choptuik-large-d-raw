# Result: D 3.15 M 384 -> 512 (tag lift1231v), 2026-12-12 04:25 UTC, forecast in predict_D3.15_M512.md

Machine dh610, 10 threads, nice 10, started 2026-12-11 21:55:20 UTC. The solve ended 04:25 UTC (6.5 h wall); I stopped unit i1231v at 04:52 UTC
during the timed Newton step that highm_check lift runs after the solve (t5's order: the table reads Delta, F, tails and times from the _points.jsonl
row, which holds them). So there is no lift1231v.rc and no row in lift_D3.15_M512.jsonl; the row is the second record of `out/lift_D3.15_M512_points.jsonl`.
Pass 1: 2 Newton calls, 11170 s (5152 + 5907 s), 1911 steps. Pass 2: 3 calls, 12130 s (4122 + 3941 + 3995 s), 1198 steps.
States: `states/lift1231v_D3.1500_M512.npz`, `states/lift1231v_p1_D3.1500_M512.npz` (cmp equal to the run's).

| quantity | forecast | measured | score |
|---|---|---|---|
| start \|F\| | 3e-10 (1e-11 .. 1e-8) | 4.0e-11 | inside range |
| call 1 time | 5000 s (3500 .. 8000) | 5152 s | hit |
| \|F\| after call 1 | 1e-17 (1e-23 .. 1e-13) | 1.42e-16; pilot bar 4e-15: passed (cut 2.8e5x) | inside range |
| pass 1 two calls | P 0.70 | two calls | hit |
| pass 2 calls | one 0.50, two 0.40 | three (|F| 1.2e-21 -> 1.51e-26 -> 2.40e-29) | missed |
| row \|F\| | 1e-27 (1e-29 .. 1e-25) | 2.40e-29 | inside range, at its low end |
| total wall | 3.5 h (2.2 .. 8) | 6.5 h | inside range |
| peak RSS | 4.5 GB (3.3 .. 9) | 6.36 GB | inside range |
| Delta(512) - Delta(384) | 5e-18 (1e-19 .. 1e-16), P(negative) 0.5 | -5.15e-21 | below range (about 1000x low), negative |

Delta(512) = 2.9613196424559987 + (-1.0485924694697686e-16) (hi + lo of the pass 2 record). The M 384 row is the same hi with lo -1.0485409454109645e-16.
The difference is -5.15240588e-21, exact in decimal from the two lo parts (the hi parts are equal). The table's M 320 -> 384 change at D 3.15 was -6.2e-18 (row err).
Error bar: the shift is a difference of two converged solves at one D, a spread of two solves, not an enclosure; it is the M 384 row's truncation error
(M 512 taken as the reference), not a rigorous bound. Pass 1's record (|F| 1.17e-21) has lo -1.0485931398472846e-16: the two passes differ by 6.7e-23.
