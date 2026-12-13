# Forecast, copy-start pilot at D 3.010875 (h 1.25e-4) (written 2026-12-13 14:35 UTC, before the start check and the run)

Basis: the h 6.25e-5 copy start (`../D3.0109375c/`): calls 1 and 2 took the full step (lam 1) and cut |F| by 2.215 and 6.77, so
r = |F_new| / |F_old| = 0.4515 at |F_old| 3.886e-2 and 0.1477 at 1.755e-2, c = r / |F_old| = 11.62 and 8.42. Over those two calls
r grows as |F_old|^1.40 (c as |F_old|^0.40). Twice the step doubles the start |F| (t5's start check: 7.81e-2, twice 3.89e-2), and the
same law gives r = 0.4515 x 2.01^1.40 = 1.2 at the start: the full step does not cut |F|, the line search shortens it, and the cut is
about 1.2, below --min_cut 2. If c is the lower 8.4 instead, r = 0.66 and the cut is 1.5, still below 2.
Newton's c |F_old| < 1 is the condition for a full step to cut at all.

| quantity | forecast | range |
|---|---|---|
| start check: state 0 \|F\|, tilted steps, margin | 7.81e-02, 2013, 5.808e-04 | match to 3 digits: 85% |
| call 1: full max\|dz\| | 18 (about 2 x 8.915 of the h 6.25e-5 call 1) | 10 to 35 |
| call 1: line-search factor | 0.4 | 0.1 to 1.0 (factor 1: 25%) |
| call 1: cut in \|F\| | 1.25 | 1.0 to 3 |
| P(cut >= 2 at call 1), the run goes on | 25% | |
| P(run stops by --min_cut after call 1) | 70% | (5%: a hard stop or a non-finite residual) |
| call 1: c = \|F1\| / \|F0\|^2 | 14 | 8 to 25 |
| call 1: dDelta | -6e-5 (twice call 1 of the h 6.25e-5 run) | -2e-4 to -1e-5 |
| call 1 time at 8 threads (beside the 10-thread lane A job) | 1900 s | 1500 to 2600 |
| peak memory | 3 GB | 2 to 6 |
| if it goes on: calls to converge | 7 | 5 to 8; not within it_max 8: 35% |
| if converged: Delta within 1e-6 of Delta0 | 85% | |

What the two outcomes mean: a call 1 cut under 2 at lam 1 or a shortened step says a full step holds only below
about |F_old| 0.05 at this start, and the walk's step is limited near h 6e-5. A cut of 2 or more at lam 1 says it holds at twice the
step, as t5 asked. What would change my mind about the c law: a call 1 cut above 2.

## Start check and launch (read 14:53 UTC)

Start check (`chk/chk.log`, `--it_max 0`, 2 threads, hp 59e8fc15, ran 14:52:40 to 14:53:22, 42 s, 508 MB): state 0 |F| 7.81e-02 Delta 2.0783652205595287 (-5.32e-17); 2013 tilted steps, margin 5.808e-04.
This matches t5's numbers (7.81e-02, 2013, 5.808e-04): hit. The first launch at 14:53:30 ended at once (rc 1) on a relative state path (`states/...`, which `pj.sh` resolves from the
worktree), before any state was read; the run began at 14:53:41 with the absolute path and `run.log` holds that run only. Call 1 ends about
15:20 (14:53:41 plus 34 s of start and 1500 to 1900 s; range 15:18 to 15:32). Lane A's 10-thread pilot runs beside it (18 threads in all on 18 cores).
