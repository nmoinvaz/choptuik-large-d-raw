# forecast_D3.03_M320_f: D 3.03 (p5y) re-solved on a fresh plan, then rii on it

Written 2026-12-13 11:24 UTC (clock) by mm5, after the plan-only check at A 2.5e-3 started (11:23:44) and before I read its
result. t5's order of 2026-12-13 11:01: after D 3.015, the same for D 3.03.

Inputs. State `p5y_D3.0300_M320.npz` (dh610, A 2.5e-3, solved on 2103 valley steps, floor rule at |F| < 1e-20). dh610's replan of
the valley segment alone (tag p5yr, `--A 2.5e-3`, default tol_step 1e-30, 10 threads): 2103 -> 4922 steps in 30 s, |F| 1.21e-11 at
state 0, call 1 (5807 s, t_jac 5445 s) only 9.10e-12 (cut 1.33x, lam 0.25, |dz| 1.77e-5), call 2 stopped by t5.
My first two checks ran at the pilot's default A 1.45e-3 and never finished the plan (wrongA_aborted/).

| quantity | forecast | range |
|---|---|---|
| check: valley steps after `--replan --replan_all` (A 2.5e-3, tol_step 1e-30) | 4922 | 4800 - 5050 |
| check: replan time at 2 threads | 90 s | 30 - 400 s |
| check: state-0 max\|F\| on the fresh plan | 1.2e-11 | 2e-12 - 1e-10 |
| pilot, 8 threads: call 1 cut of max\|F\| | 1.3x | 1x - 10x (probability 80% of < 10x) |
| pilot: call 1 wall time | 80 min | 40 - 150 min |
| pilot: converged (|F| < 1e-26) within 4 calls | no | probability 85% no |
| pilot: max\|F\| at the end | 5e-12 | 1e-13 - 9e-12 |
| pilot: Delta move from p5y's | 4e-15 | 1e-15 - 2e-14 |

Why. dh610's replan found the 2103-step solution off by 1.2e-11 on the fine plan, and a Newton step there left it at 9e-12:
the step lies in the near-singular directions of J, where the weak scan finds sigma_1 of 1e-6 at D 3.011 and 2.1e-7 at D 3.020
(the high-k doublet, falling with D; a log fit puts it near 4e-8 at D 3.03, an extrapolation, not a measurement). I expect the
same stall. [Correction of 11:52 UTC: this passage first quoted 5e-9 at D 3.03 as a singular value of J; that number is dh610's
sigma on Delta (the point's error estimate), a different quantity.] A cut under 10x with |dz| above 1e-12 is not a floor by the rule in AGENTS.md, so
the run goes on to its cap; I cap it at 4 calls (it_max 4), which is 5 - 10 h, and stop earlier if two calls in a row cut
by less than 2x.

Decision for t5 if it stalls. rii on a state with |F| near 1e-11 is the job 6 situation (state offset 1.4e-9 there, lambda
2.1e-6 off). I run rii on it only if you say so; otherwise I report the stall and the gamma it would have fixed.

## Score of the check (read 11:27 UTC, `D3.03_M320_f/chk/chk.log`, rc 1 is the it_max 0 exit)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| valley steps | 4922 (4800 - 5050) | 4922 | in range |
| replan time, 2 threads | 90 s (30 - 400) | 67 s | in range |
| state-0 max\|F\| on the fresh plan | 1.2e-11 (2e-12 - 1e-10) | 1.12e-8 | MISS, 3 orders high |
| total steps, all segments | not forecast | 3226 -> 6344 | |

The miss: dh610's 1.21e-11 is for the valley segment replanned alone, with the 19 other segments on the 2103-step solve's plan.
`--replan_all` also replans those (segment 5: 361 -> 710, segment 4: 91 -> 101, the outer ones by 0 - 30%), and the old solution's
error on the finer outer plans is 1.1e-8. I wrote the forecast with the valley-only number and did not separate the two.

## Pilot forecast, revised after the check, before the pilot starts

Start |F| is 1.12e-8, not 1.2e-11. p5y's own first call went 1.49e-7 -> 1.56e-13 -> 1.03e-19 and its floor rule fired at call 4.

| quantity | forecast | range |
|---|---|---|
| call 1 cut of max\|F\| | 1e3 | 1e1 - 1e6 |
| max\|F\| after call 2 | 1e-14 | 1e-18 - 1e-11 |
| converged (|F| < 1e-26 or floor rule below 1e-20) within 4 calls | probability 35% | |
| call 1 wall time, 8 threads, shared machine | 80 min | 40 - 150 min |
| Delta move from p5y's | 1e-14 | 1e-15 - 1e-13 |

The 35% is for dh610's p5yr, which stalled (1.33x cut, lam 0.25) at 1.2e-11: a step of |dz| 1.8e-5 left the linear range of J,
where the doublet's sigma is of order 1e-8 by extrapolation (not measured at D 3.03; first written as 1e-9 from t5's sigma on Delta, corrected 11:52 UTC). A start 1000 times higher gives no reason for a better step. The decision for t5 stands.
