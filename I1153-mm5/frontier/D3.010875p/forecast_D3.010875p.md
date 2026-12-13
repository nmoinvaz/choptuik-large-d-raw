# Forecast, held parabola from the close seeds at D 3.010875 (written 2026-12-13 17:21 UTC, before the build and the run)

Basis: t5's build on its Mac (same command, rev b9389911): start |F| 1.344e-03, 2172 tilted steps, margin 5.9150e-04, HOLD max change
4.037e-03. The copy-start lane at the same D starts at |F| 3.92e-02 (29x higher). Newton's constant c = |F_new|/|F_old|^2 on the copy
start of D 3.0109375 (`../D3.0109375c/`): 11.6, 8.4, 18, 4.7, 4.8, 17 (calls 1 to 6). The h 1.25e-4 copy start at this D failed at |F| 1.65e-4
(full step 3.05, gain 125x), so a start below 1.3e-3 can still meet that wall: it is the quantity under test.

| quantity | forecast | range |
|---|---|---|
| controls sign and zero exit 1 | both | P 95% |
| plain parabola prints a start (`kernel on the new chart`), its start \|F\| | 1e-2 | 3e-3 to 8e-2 (well above the held start: P 90%) |
| held build: rc 0, start \|F\|, steps, margin, HOLD max change | 1.344e-03, 2172, 5.9150e-04, 4.037e-03 | match t5 to 3 digits: 80% |
| build wall clock (4 builds, 10 threads beside lane B's 8) | 15 min | 8 to 40 |
| call 1: line-search factor | 1.0 | factor 1: 80% |
| call 1: \|F\| after, cut | 2e-5, cut 65 | \|F\| 4e-6 to 8e-5, cut 17 to 330 |
| call 1: max\|dz\| | 0.5 | 0.2 to 2 |
| P(cut >= 2 at call 1) | 90% | (the close seeds rescue the first call) |
| \|F\| after calls 2, 3, 4 | 4e-9, 1e-16, 5e-27 | calls 2 and 3 each within a factor 20 (the exponent within 2 decades at call 3) |
| run ends by tol after call 4 or 5 | 70% | after 4: 35%, after 5: 35%; floor rule: 10% |
| P(the run converges at all) | 60% | the failure case: the weak-direction wall of lane B's h 1.25e-4 run (calls stall at lam 1/16) |
| if converged: Delta - Delta0 | +3e-7 | within 1e-6: 80% |
| call time at 10 threads beside lane B's 8 | 35 min (2172 steps) | 28 to 50 |
| run wall clock from the pilot's start to its end | 2.5 h | 1.7 to 4.5 |
| peak memory | 3 GB | 2 to 6 |

Verdict rule (t5, 17:17): a held-parabola cut under 2 at call 1 means the close seeds do not rescue it, and the walk goes on by copy
starts. Both starts converging means the race is a draw on convergence and is scored on the number of calls and the time.

## Build scored (read 17:25 UTC; `run.out`, `*_build.out`)

Build 17:21:08 to 17:24:51 (3 min 43 s; 10 threads beside lane B's 8): controls sign and zero rc 1 (B1 FAIL, model margin -1.5117e-02 for sign), plain rc 0, held rc 0.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| controls sign and zero exit 1 | both | rc 1, rc 1 | hit |
| plain parabola start \|F\| | 1e-2 (3e-3 to 8e-2) | 1.280 | miss (100x above the range's top; above the held start, as asked) |
| held build: start \|F\|, steps, margin, HOLD max change | 1.344e-03, 2172, 5.9150e-04, 4.037e-03 | 1.344e-03, 2172, 5.9150e-04, 4.037e-03 | hit, all four equal t5's |
| build wall clock | 15 min (8 to 40) | 3 min 43 s | miss (faster) |

Branch note: the build's Delta0 is 2.07836572487744867452007361261255..., t5's 2.07836572487744867452007361261257... (they agree to 2e-32, as t5 said); the branch check uses t5's.
Pilot chain `chainA.sh` (10 threads, `--tol 1e-26 --min_cut 2 --it_max 8 --start_max 0.4 --gate_calls 3 --gate_F 1e-3 --floor_cut 10`, then the branch
check and, if it passes, the `--replan --replan_all` re-converge) launched at the time `run.log` states.

## Score after call 1 (read 17:57 UTC; call 1 ended 17:56:34, `run.log`, `nh310875p_D3.010875_M320.{log,jsonl,json}`, `probe_stop.txt`)

The run ended at call 1 by `--min_cut 2` (reason cut, converged False, rc 1): |F| 1.344e-03 -> 1.260e-03 at lam 1/16, a cut of 1.07. The gate rule (3 calls) did not matter. 1882 s wall.
The chain's branch check read `no False cut F 1.26e-03 d 6.73e-07` and the replan did not start (nothing converged).

| quantity | forecast | actual | verdict |
|---|---|---|---|
| call 1: line-search factor | 1.0 (80%) | 0.0625 (1/16) | miss (the 20% case, a stronger cut than any run so far except lane B's h 1.25e-4 call 4) |
| call 1: \|F\| after, cut | 2e-5, cut 65 (4e-6 to 8e-5; 17 to 330) | 1.260e-03, cut 1.07 | miss |
| call 1: max\|dz\| (full step) | 0.5 (0.2 to 2) | 2.49 | miss (just above the range) |
| P(cut >= 2 at call 1) | 90% | no | miss (the 10% case) |
| P(the run converges at all) | 60% | stopped at call 1 | miss |
| call time at 10 threads | 35 min (28 to 50) | 30.4 min (call 1824 s, run 1882 s) | hit |
| peak memory | 3 GB (2 to 6) | 1.8 GB (pilot rss 1800 MB) | miss, 0.2 GB below the range |
| calls 2 to 4, Delta - Delta0 | n/a | not reached; the applied step's dDelta +6.7e-7, Delta 2.0783663980519468 | |

Result: the held parabola from the close seeds does not converge at D 3.010875: the full step is max|dz| 2.49 (smallest pivot 2.02e-05), the line search shortens it
to 1/16, and |F| falls 7% (1.344e-3 to 1.260e-3), the same signature as lane B's h 1.25e-4 call 4 (full step 3.05, lam 1/16, cut 1.06). By t5's
verdict rule (hc 17:17) the close seeds do not rescue the start; the copy start of lane B (`../D3.010875c2/`) did not converge either (|F| rose 1.85x at lam 1).
