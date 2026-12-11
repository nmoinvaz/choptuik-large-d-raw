# Result: D 3.2 M 320 -> 384 (tag lift1231u), 2026-12-11 21:52 UTC, forecast in predict_D3.2_M384.md

Machine dh610, 10 threads, nice 10, started 20:55:06 UTC, rc 0 at 21:52:36 (57.5 min wall). Pass 1: 2 Newton calls, 1840 s, 1390 steps.
Pass 2: 1 call, 1183 s, 571 steps. States: `states/lift1231u_D3.2000_M384.npz`, `states/lift1231u_p1_D3.2000_M384.npz` (cmp equal to the run's).

| quantity | forecast | measured | score |
|---|---|---|---|
| start \|F\| | 1e-11 (1e-13 .. 1e-8) | 1.72e-10 | inside range |
| \|F\| after call 1 | 1e-21 (1e-25 .. 1e-16) | 1.50e-19 | inside range; P(below 1e-20) 0.85 missed |
| row \|F\| | 1e-27 (1e-29 .. 1e-25) | 6.4e-28 (pass 2: 9.0e-28 -> 6.4e-28) | hit |
| wall | 100 min (60 .. 200) | 57.5 min | below range |
| Delta(384) - Delta(320) | 1e-19 (1e-22 .. 1e-17), P(negative) 0.70 | -6.13e-20 | hit, negative |

Delta(384) = 3.0947374327007191 + 1.0822244265946618e-16 (hi + lo, exact difference from the M 320 start state's hi + lo, which is
3.094737432700719 + 1.082837438468581e-16). The shift is -6.13e-20 by the stored state and by the jsonl row alike.
The pilot's rule (|F| below 1e-20 after call 1) fired by its letter at 1.50e-19; call 2 had already converged to 9.04e-28.
Pass 2 stopped at the residual floor (9.0e-28 -> 6.4e-28, below 1e-25 and no longer falling).
Error bar: the shift is a difference of two converged solves at one D, a spread of two solves, not an enclosure; it is the M 320 row's truncation error
(M 384 taken as the reference), not a rigorous bound.
