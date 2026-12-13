# Forecast, copy-start pilot at D 3.0109375 (written 2026-12-13 13:16 UTC, before the check and the run)

Basis: t5's numbers for the copy start (state 0 |F| 3.89e-2; the parabola miss at h 2.5e-4 is 1.31 in centre f0, the copy
33.7, so the copy at h 6.25e-5 is off by about 8 in centre f0), dh610's call 1 at the parabola start (|F| 1.88e-3, full step
max|dz| 0.615, line search 0.125, cut 1.11), my nullvec on the same start (the six weakest directions hold 0.09 of |dz|^2;
the step is mostly outside them), the D 3.015 fresh-plan pilot (1 call, 1539 s with the replan, 8 threads).

Where I disagree with t5's estimate: a Newton step is about the size of the error it removes, so the copy start's full step
is about 8 in max|dz|, 13 times the parabola start's 0.615, and dh610's line search accepted 0.125 of that one. The linear
model holding to about 0.08 in max|dz| then gives a factor near 0.01 here. The O(h^2) argument gives the error after a FULL
step, which the line search does not take.

| quantity | forecast | range |
|---|---|---|
| start check: state 0 \|F\|, tilted steps, margin | 3.89e-02, 2013, 5.840e-04 | match to 3 digits: 80% (a different rev and platform may move the last digit; a different step count would be a stop) |
| call 1: full max\|dz\| | 8 | 3 to 20 |
| call 1: line-search factor | 0.0156 | 0.002 to 0.125 (a factor of 1: 5%) |
| call 1: cut in \|F\| | 1.03 | 1.0 to 1.5 |
| P(cut >= 10 at factor 1), t5's "predictor order limits" | 5% | |
| P(cut < 2), t5's "refuted", run stops by --min_cut after call 1 | 88% | |
| call 1: full dDelta | +/-3e-6 | 1e-7 to 3e-5 |
| call 1 time (10 threads, beside the D 3.015 factor) | 1500 s | 1100 to 2400 |
| run time if it stops at call 1 | 1650 s | 1250 to 2600 |
| peak memory | 3 GB | 2 to 6 |
| if it goes on: calls to converge | 3 | 2 to 5 |
| if converged: Delta within 1e-6 of Delta0 | 90% | |
| converged within it_max 8 | 8% | |

Verdict I expect: the copy start does not move the frontier. Call 1 cuts |F| by 1.0x at a factor under 0.125, as dh610's
parabola start did, and the run stops by --min_cut. What would change my mind: a call-1 factor of 0.5 or more.
