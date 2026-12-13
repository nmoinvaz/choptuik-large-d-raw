# Forecast, copy start at D 3.01090625 (h 3.125e-5) from nh3109375cf (written 2026-12-13 18:02 UTC, before the start check and the run)

Basis: the same copy at h 6.25e-5 (`../D3.010875c2/`): start |F| 3.92e-02, call 1 full max|dz| 9.10, lam 1, |F| 7.25e-02, c = |F1|/|F0|^2 = 47, cut 0.54.
The nh3110f copy at h 6.25e-5 (`../D3.0109375c/`): start 3.886e-02, c = 11.6, cut 2.2. Both start |F| are linear in h, so this start reads 1.96e-02 and the step 4.55
(half of 9.10). With c unchanged, |F1| = c |F0|^2 = 47 x 3.84e-4 = 1.8e-02 (cut 1.09) or 11.6 x 3.84e-4 = 4.5e-03 (cut 4.4); the geometric middle c = 24 gives cut 2.1.
The held start (`../D3.010875p/`) at |F| 1.3e-03 had an effective c of 700, so c is not a constant here: it grows as the start nears D 3.010875.
t5 (18:00): P(call 1 cut >= 2) 0.5, P(converges) 0.4.

| quantity | forecast | range |
|---|---|---|
| start check: state 0 \|F\|, tilted steps, margin | 1.96e-02, 2366, 5.71e-04 | \|F\| 1.9e-2 to 2.05e-2 (85%); steps 2366 (90%); margin 5.69e-4 to 5.74e-4 |
| call 1: full max\|dz\| | 4.6 | 3.5 to 6 |
| call 1: line-search factor | 1.0 | 1.0: 65%; 1/2: 15%; 1/4 or less: 20% |
| call 1: cut in \|F\| | 1.9 | 0.9 to 4.5; P(cut >= 2) 45% |
| call 1: c | 25 | 11 to 50 |
| call 1: dDelta | -1.2e-5 | -2e-5 to -6e-6 (half of call 1 at h 6.25e-5: -2.38e-5) |
| P(run goes past call 1) | 45% | |
| P(converges) | 30% | (t5: 40%) |
| if converged: calls, ends by tol after call | 7 | 6 to 8 |
| if converged: Delta - Delta0 | +1e-7 | within 1e-6: 90% (the step halves, so the parabola's error falls by a factor of 4 to 8) |
| call time at 8 threads beside the 10-thread lane A job | 36 min | 30 to 50 |
| peak memory | 2 GB | 1.5 to 4 |

Verdict (t5): copy start at half the step: if it converges, the walk goes by h 3.125e-5 steps from here. If not, Levenberg-Marquardt is the next method.

## Start check scored (18:02:59 UTC, `chk/chk.log`, read by me)

state 0: |F| 1.95e-02 (forecast 1.96e-02, range 1.9e-2 to 2.05e-2: hit), 2366 tilted steps (hit), margin 5.713e-04 (range 5.69e-4 to 5.74e-4: hit), Delta -1.38e-16 from Delta0.
The pilot then started at 18:02:59 (8 threads), tag nh31090625c.
