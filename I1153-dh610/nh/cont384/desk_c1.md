# #1153 cont384: continuation in D at M 384 on the nh chart, from the converged D 3.022 (desk, 2026-12-11 21:12 UTC, before any M 384 call)
Order (t5, 11 Dec): start at D 3.022 (not 3.028), node_half it, re-solve once, then steps of -0.0025 with halving, the parabola or
secant predictor through 3.022/3.024/3.026 after their node_half. Stops: more than 3 halvings, or a converged top band (p1, .95-1 of
384) above 0.05. Cap 8 h from the first M 384 call. Log per converged step: D, |F|, calls, p1 max by band, time, measured against the
forecast of the top band (x1.4 per 0.002 in D).

## Why 3.021 and 3.020 failed (their logs), and what differs now
- 3.020 (macm3, rn384_D3.0200 log): seeded from the M 320 state resampled to 384 (zero p1 above k 320), start |F| 5.41e-4; call 1 cut |F|
  by 1.23 (4.41e-4) and the floor_cut rule ended it (3847 s).
- 3.021 (dh170, m384_D3.0210 log, 10 Dec): parabola from the rn states 3.022/3.024/3.026, plain (no hold), chart redesigned (2260 steps),
  start |F| 1.65e-2; call 1 of 38184 s found no decrease along the f64 step or the dd4 retry (line search).
- Now: (1) the start is a converged M 384 state with its own tail, unlike 3.020's seed; (2) every state gets the node at x0/2 (node_half), which
  turned the M 320 failures below 3.020 into 3-call solves (old chart 3.0155: 7 calls and a floor stall, 3.0150 failed; nh: 3.0155-3.0150 converged) and
  was never tried at M 384; (3) the build is the M 320 nh recipe (parabola with a_h and m_h harmonics k >= 60 held at Z1, march_rn --hold_k 60), which
  3.021 did not have; (4) a start |F| gate before any call (below). Not different: the predictor family (parabola on rn-derived states) and the
  Jacobian solver. So a 3.021-like failure is possible; the gate is the guard.

## Rules written before the builds
- Gate: a built start with |F| above 1e-2 is not run (M 320 nh runs converged from starts up to 7.4e-3 and failed from 9.8e-3; 3.021 failed from 1.65e-2).
  The step is then halved (a halving counts) and rebuilt: 3.0195, 3.0207, 3.0214, 3.0217 (1 to 3 halvings). If 3.0217 (3 halvings) is still above the gate: stop and report.
- Pilot per D: pilot.py recipe of run_nh12_pilot.sh with --tol 1e-12 on feeder steps, floor_cut 10, gate 1e-3 after 3 calls, hold k 60.
- A converged top band above 0.05 stops the march and is reported.

## Forecasts (before the builds)
| quantity | forecast (range) |
|---|---|
| node_half 3.022, 3.024, 3.026: N1-N3 pass | pass (P 0.95) |
| start |F| after node_half at 3.022 (re-solve) | 3e-11 (1e-13 to 1e-9) |
| re-solve calls to |F| < 1e-12 | 0 or 1 (1: P 0.6; the rn state had 1.8e-13) |
| D 3.0195 parabola+hold start |F| (K3 1.2e6 x 7.3e-8) | 8e-2 (2e-2 to 3e-1); P(<1e-2) 0.10 |
| D 3.0207 start |F| (K3 x 2.3e-8) | 2.8e-2 (7e-3 to 1e-1); P(<1e-2) 0.2 |
| D 3.0214 start |F| | 1.2e-2 (3e-3 to 5e-2); P(<1e-2) 0.4 |
| D 3.0217 start |F| (3 halvings) | 8e-3 (2e-3 to 3e-2); P(<1e-2) 0.55 |
| top band .95-1 at 3.0195 / 3.0207 / 3.0214 / 3.0217 (x1.41 per 0.002 from 3.022's 7.43e-3) | 1.3e-2 / 9.5e-3 / 8.4e-3 / 7.9e-3 (each x/ 1.5) |
| M 384 call wall time at 8 threads | 4200 s (3600 to 5400) |
| a converged D within the 8 h cap | 3.0217 or lower: P 0.5; 3.0195: P 0.1 |

## Predictor test (t5's order, 21:32 UTC, builds and one residual each, no Newton call; forecasts before the runs)
Starts at 3.0195 and 3.0207: (A) parabola+hold k 60 with Delta0 of the parabola (built, 3.0195: 8.634e-2 = forecast 8e-2 hit); (B) the same state with
Delta0 from the M 512 series (march_rn --delta0 series); (C) cubic through 3.022/3.024/3.026/3.028 (--z4, all four after node_half) with the series' Delta0;
(D) the cubic with its own Delta0. Per start |F| by block: blockF.py (selftest passes; --mutate=blocks and phase fail), which also reports the phase row
(the last row; Delta is a column, not a row, so "the Delta row" is read as this row).
| quantity | forecast |
|---|---|
| (B) start |F| at 3.0195 against (A) 8.63e-2 | within 10% of (A): P 0.75 (Delta is a small part: |Delta0 error| 9.5e-5 against a start that moves F by ~1e-3 at most) |
| which block carries (A) at 3.0195 | block 0 or the horizon block: P 0.6; a node block of the valley (6 or 7): P 0.3 |
| (C) start |F| at 3.0195 (error ~ 4th difference, product 6.2e-10 against 7.3e-8) | 3e-2 (5e-3 to 2e-1); P(<1e-2) 0.3 |
| (C) start |F| at 3.0207 | 8e-3 (1.5e-3 to 6e-2); P(<1e-2) 0.55 |
| (D) against (C) | within 10%: P 0.7 |
Rule: run the first D whose best start |F| is at or below 1e-2, largest step first, with the predictor that gave it. If the largest such step is
3e-4 in D or less (about 37 steps to 3.0109), stop after the first converged step and report the step size and cost per step.
