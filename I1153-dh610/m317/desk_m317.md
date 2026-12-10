# desk: the M 320 march below 3.018 (t5's order, 2026-12-09)

Method of the predictions: P3 = (D-D1)(D-D2)(D-D3), K3 = start |F| / P3 (measured: 1.59e6 at 3.019, 2.34e6 at 3.018, rising), first |dz| per 1e-8 of P3
(0.79 at 3.019, 1.11 at 3.018), Delta by extrapolating the increments per 0.001 (0.012317 at 3.0195, 0.012609 at 3.0185; their own increments
0.000408, 0.000292).

## D 3.017 from the parabola through 3.018 (`m318b/m318br_D3.0180_M320.npz`), 3.019 (`m319/m319r_D3.0190_M320.npz`), 3.020 (`march/mqfr_D3.0200_M320.npz`)

Written 2026-12-09 19:50 UTC, pushed at 705b91e75 before the run. P3 = (-1e-3)(-2e-3)(-3e-3) = -6.0e-9. Tag m317, folder `D3.017/`, K3 2.8e6, tolerance 1e-20.

| quantity | prediction | wrong if |
|---|---|---|
| start \|F\| | 0.0168 (0.011 to 0.027) | outside |
| first Newton \|dz\| | 0.85 (0.4 to 2) | above 2.5 |
| \|F\| after call 1 | 6e-5 (2e-5 to 3e-4) | above 1e-3 stops (gate) |
| outcome | converges to 1e-20 with probability 0.8; floor_cut stop 0.1; margin or other 0.1 | |
| calls | 4 with probability 0.55, 5 with 0.3, other 0.15 | |
| converged Delta | 2.16555 (2.16545 to 2.16562) | outside: the increment trend (-0.00021 per step) fails |
| first-Jacobian pivot | 4.0e-5 (3.0 to 5.0e-5) | below 1e-6 stops |
| converged margin_min | 5.75e-4 (5.6 to 5.9e-4); stop below 2.8e-4 | |
| replan at the own plan | 0 calls, p 0.8 | |
| wall per call | 1000 s (700 to 1500) at 10 threads beside D 32000's 8 | |

## D 3.017: scored (2026-12-09 23:57 UTC; unit `i1153m317_3017`, 10 threads, hp rev a449041d)

Converged, Delta 2.16545964086071106364, |F| 5.38e-28 in 5 calls (reason tol). The replan at the own plan (1652 steps) did 0 calls. Both build controls fired (B1: FAIL).

| quantity | predicted | measured |
|---|---|---|
| start \|F\| | 0.0168 (0.011 to 0.027) | 0.01410 (inside; K3 2.35e6 against 2.8e6) |
| first \|dz\| | 0.85 (0.4 to 2) | 0.883 (inside) |
| \|F\| after call 1 | 6e-5 (2e-5 to 3e-4) | 8.18e-5 (inside) |
| outcome | converges, p 0.8 | converged |
| calls | 4 with p 0.55, 5 with 0.3 | 5: \|F\| 8.18e-5, 1.09e-7, 6.45e-13, 3.68e-20 (above 1e-20), 5.38e-28; dz 0.883, 0.453, 1.62e-4, 4.48e-9, 2.11e-17 |
| converged Delta | 2.16555 (2.16545 to 2.16562) | 2.1654596409 (inside, 9.0e-5 below the centre: the increment per 0.001 rose to 0.012918 from 0.012609, not fell as the trend had it) |
| pivot | 4.0e-5 (3.0 to 5.0e-5) | 3.8e-5 (inside) |
| margin | 5.75e-4 (5.6 to 5.9e-4) | 5.742e-4 (inside) |
| replan | 0 calls, p 0.8 | 0 calls |
| wall per call | 1000 s (700 to 1500) | 2952, 3111, 3014, 2956, 2315 s (outside, 2 to 3 times over: D 32000's 8 threads run beside, load 10 to 16 on 20 threads) |

First |dz| per 1e-8 of P3: 0.79 (3.019), 1.11 (3.018), 1.47 (this, P3 6.0e-9). K3: 1.59e6, 2.34e6, 2.35e6.
Delta increments per 0.001, centred at 3.0195, 3.0185, 3.0175: 0.012317, 0.012609, 0.012918 (second differences 2.92e-4, 3.09e-4).

## D 3.016 from the parabola through 3.017 (`D3.017/m317r_D3.0170_M320.npz`), 3.018 (`m318b/m318br_D3.0180_M320.npz`), 3.019 (`m319/m319r_D3.0190_M320.npz`)

Written 2026-12-09 23:58 UTC before the run. P3 = (-1e-3)(-2e-3)(-3e-3) = -6.0e-9 again. Tag m317, folder `D3.016/`, K3 2.4e6, tolerance 1e-20.

| quantity | prediction | wrong if |
|---|---|---|
| start \|F\| | 0.0144 (0.011 to 0.019) | outside |
| first Newton \|dz\| | 1.0 (0.5 to 2) | above 2.5 |
| \|F\| after call 1 | 8e-5 (2e-5 to 3e-4) | above 1e-3 stops (gate) |
| outcome | converges to 1e-20 with probability 0.85; floor_cut stop 0.07; margin or other 0.08 | |
| calls | 4 with probability 0.4 (call 4 ended at 3.7e-20 at 3.017 and 8.6e-23 at 3.018), 5 with 0.45, other 0.15 | |
| converged Delta | 2.15222 (2.15214 to 2.15230) | outside: a second difference of 3.2e-4 per step fails |
| first-Jacobian pivot | 3.8e-5 (3.0 to 4.8e-5) | below 1e-6 stops |
| converged margin_min | 5.75e-4 (5.65 to 5.85e-4); stop below 2.8e-4 | |
| replan at the own plan | 0 calls, p 0.85 | |
| wall per call | 2800 s (2200 to 3200) while D 32000 runs | |

The cap (14 h from 19:50 UTC, ends 09:50 UTC 10 Dec) then ends the march during 3.015 or 3.014: at about 4 h per D, 3.016 ends about 04:00, 3.015 about 08:00, 3.014 about 12:00.

## D 3.016: scored (2026-12-10 01:45 UTC; unit `i1153m317_3016`, 10 threads, hp rev a449041d)

Converged, Delta 2.15221381211241739383, |F| 7.67e-21 in 5 calls (reason tol), margin 5.769e-4. The replan at the own plan (1654 steps, the solve used 1619) did 0 calls. Both build controls fired (exit 1, logged correctly from this D).

| quantity | predicted | measured |
|---|---|---|
| start \|F\| | 0.0144 (0.011 to 0.019) | 0.02119 (outside; K3 3.53e6 against 2.4e6) |
| first \|dz\| | 1.0 (0.5 to 2) | 1.12 (inside) |
| \|F\| after call 1 | 8e-5 (2e-5 to 3e-4) | 1.44e-4 (inside) |
| outcome | converges, p 0.85 | converged |
| calls | 4 with p 0.4, 5 with 0.45 | 5: \|F\| 1.44e-4, 2.74e-7, 2.00e-9, 2.64e-13, 7.67e-21; dz 1.12, 0.699, 2.94e-4, 3.03e-6, 4.37e-10 |
| converged Delta | 2.15222 (2.15214 to 2.15230) | 2.1522138121 (inside) |
| pivot | 3.8e-5 (3.0 to 4.8e-5) | 3.6e-5 (inside) |
| margin | 5.75e-4 (5.65 to 5.85e-4) | 5.769e-4 (inside) |
| replan | 0 calls, p 0.85 | 0 calls |
| wall per call | 2800 s (2200 to 3200) | 1173, 1291, 1258, 1272, 1256 s (outside, 2.3 times under: D 32000's pc formed at about 23:50 and its cgroup fell from 26.7 to 11 GB, so the calls no longer share memory bandwidth with it) |

First |dz| per 1e-8 of P3: 0.79, 1.11, 1.47, 1.87 (3.019 to 3.016). K3: 1.59e6, 2.34e6, 2.35e6, 3.53e6. Delta increments per 0.001 at 3.0175 and 3.0165: 0.012918, 0.013246 (second difference 3.27e-4).

## D 3.015 from the parabola through 3.016 (`D3.016/m317r_D3.0160_M320.npz`), 3.017 (`D3.017/m317r_D3.0170_M320.npz`), 3.018 (`m318b/m318br_D3.0180_M320.npz`)

Written 2026-12-10 01:46 UTC, pushed at c8b5fece2 before the run. P3 = (-1e-3)(-2e-3)(-3e-3) = -6.0e-9 again. Tag m317, folder `D3.015/`, K3 4.5e6, tolerance 1e-20, `run_m317b.sh` (cap 15:00 UTC, threads 10 while D 32000's units run).

| quantity | prediction | wrong if |
|---|---|---|
| start \|F\| | 0.027 (0.019 to 0.039) | outside |
| first Newton \|dz\| | 1.4 (0.8 to 2.5) | above 3 |
| \|F\| after call 1 | 2e-4 (5e-5 to 8e-4) | above 1e-3 stops (gate after 3 calls) |
| outcome | converges to 1e-20 with probability 0.85; floor_cut or gate stop 0.1; other 0.05 | |
| calls | 5 with probability 0.5, 6 with 0.3, 4 with 0.05, other 0.15 (3.016 ended at 7.7e-21, a hair under the bar) | |
| converged Delta | 2.13862 (2.13857 to 2.13867) | outside: a second difference of 3.45e-4 per step fails |
| first-Jacobian pivot | 3.4e-5 (2.7 to 4.2e-5) | below 1e-6 stops |
| converged margin_min | 5.79e-4 (5.7 to 5.9e-4); stop below 2.8e-4 | |
| replan at the own plan | 0 calls, p 0.85 | |
| wall per call | 1250 s (900 to 1500) at 10 threads; 900 s (600 to 1300) if restarted at 18 | |

## D 3.015: failed at call 1 (2026-12-10 02:11 UTC; unit `i1153m317_3015`, 10 threads)

Start |F| 2.73e-2 (predicted 0.027, 0.019 to 0.039: inside), first |dz| 1.39 (predicted 1.4, inside), margin 5.776e-4. The call's lam went to 0.125 (the stop_lam bound) and |F| rose to 3.09e-2 (cut 0.884, below 10): `floor_cut`, stop rule 4 of t5's order. The call took 1358 s. Delta after the call 2.13879356 (start 2.13882178, dDelta -2.82e-5). Not retried.
Per the order: jac_diag at the failed start (`m317s_D3.0150_M320.npz`) and at the last converged state (`D3.016/m317r_D3.0160_M320.npz`), then stop and report.

### Predictions, jac_diag at both (written 2026-12-10 02:12 UTC, before the runs)

| quantity | converged 3.016 state | failed 3.015 start |
|---|---|---|
| sigma_min | 1.6e-7 (1.2 to 2.0e-7; the 3.019 value 2.46e-7 and 1.155 per 0.001) | 1.0e-7 (3e-9 to 1.6e-7) |
| pairing | four pairs, centre, harmonics 280 to 315 | an unpaired mode below 1e-7 at p 0.4 (the old 3.018 start had 1.2e-8 at harmonic 203 and 5.8e-8 at 219) |
| linear model of the f64 step (\|F + lam J dz\| against \|F(z + lam dz)\| at lam 1) | not applicable (\|F\| 1e-21) | holds to 10% at lam 1 with p 0.5: the failed step is then nonlinearity, not the f64 LU |

### jac_diag at the failed 3.015 start and the converged 3.016 state: scored (2026-12-10 02:57 UTC; 5 threads each, 2758 s and 2718 s, exit 0 both)

| quantity | predicted | failed 3.015 start | converged 3.016 |
|---|---|---|---|
| sigma_min | 1.0e-7 (3e-9 to 1.6e-7) for the start; 1.6e-7 (1.2 to 2.0e-7) for 3.016 | **5.53e-9** (inside), then 1.28e-7, 3.31e-7, 4.66e-7, 7.19e-7, 8.27e-7, 1.18e-6, 1.26e-6 | **4.34e-7** (outside: 3.019's was 2.46e-7, so no 1.155 per 0.001 trend), then 4.61e-7, 5.61e-7, 5.76e-7, 7.53e-7, 7.55e-7, 8.76e-7, 8.85e-7 |
| pairing | unpaired mode below 1e-7 at p 0.4 | yes: sigma 0 and sigma 1 (5.5e-9, 1.3e-7) have no partner; all eight are centre p1 harmonics (243, 229, 305, 237, 293, 307, 299, 283) | four pairs, centre p1 harmonics 295 to 313, 277 to 281, 303 to 307 (inside 280 to 315 but for 277) |
| first-Jacobian pivots | 3.6e-5 | 4.03e-5 to 1.40e1 | 3.64e-5 to 3.40e1 |
| linear model of the f64 step at lam 1 | holds to 10% | the linear model holds (\|F + J dz\| 2.8e-13, 1e-11 \|F\|) but the real \|F(z + dz)\| is 1.39e4, 5.1e5 \|F\| (prediction false) | converged: 7.7e-21 to 7.2e-28 |

Reading: the f64 LU solves the linear system to 1e-11, so the failed step is the nonlinearity: dz 1.39 along a start whose weakest centre direction has sigma 5.5e-9 (80 times below 3.016's 4.3e-7), with Delta component -9.4e-7. The start's F is in block 5 (node 4 to 5): p 2.73e-2 at harmonic 57, m 1.13e-2 at 29, a 1.69e-2 at k 0 (75% of it at k up to 8); then the valley segment, a 9.6e-3 at k 0. Files: `D3.015/diag/`.

## D 3.0155 (half step, `--delta0 quad`) from 3.016 (`D3.016/m317r_D3.0160_M320.npz`), 3.017 (`D3.017/m317r_D3.0170_M320.npz`), 3.018 (`m318b/m318br_D3.0180_M320.npz`)

Written 2026-12-10 03:05 UTC, before the run. Tag m317, folder `D3.0155/`, 10 threads (D 32000 still runs), tolerance 1e-20, cap 15:00 UTC. P3 = 1.875e-9. The start state is the m315t build `q155` (deterministic: |F| 8.773e-3 and margin 5.8369e-4 are known, not predicted).

| quantity | prediction | wrong if |
|---|---|---|
| first Newton \|dz\| | 0.45 (0.2 to 0.9; the per-P3 values 0.79 to 2.3 per 1e-8 give 0.15 to 0.45, doubled for the weak mode) | above 1.2 |
| \|F\| after call 1 | 3e-5 (5e-6 to 2e-4) | cut under 10x stops the march |
| outcome | converges to 1e-20, p 0.85 | |
| calls | 4 with p 0.3, 5 with 0.45, 6 with 0.15, other 0.1 | |
| converged Delta | 2.145468 (2.14545 to 2.14549; the parabola's error is about 6e-6 here) | outside |
| first-Jacobian pivot | 3.7e-5 (3.0 to 4.5e-5) | below 1e-6 stops |
| converged margin_min | 5.80e-4 (5.7 to 5.9e-4) | below 2.8e-4 stops |
| replan at the own plan | 0 calls, p 0.85 | |
| wall per call | 1250 s (900 to 1500) | |
Next D after it: 3.015 from 3.0155, 3.016, 3.017 (P3 = -1.0e-9), then 3.0145 from 3.015, 3.0155, 3.016 (P3 = -7.5e-10), and so on in steps of 0.0005, nodes the last three converged states.

### D 3.0155: stalled at call 3 (2026-12-10 04:12 UTC; unit `i1153m317_30155`, 10 threads, `--delta0 quad`)

Scored against the predictions above (start |F| 8.77e-3 and margin 5.8369e-4 were known):

| quantity | predicted | measured |
|---|---|---|
| first \|dz\| | 0.45 (0.2 to 0.9) | 0.453 (inside) |
| \|F\| after call 1 | 3e-5 (5e-6 to 2e-4) | 2.18e-5 (inside, cut 402x) |
| outcome | converges to 1e-20, p 0.85 | **stopped by the pilot's floor rule after call 3** (other, p 0.05 to 0.1) |
| calls | 4 to 6 | 3, then stop |
| \|F\| by call | | 8.77e-3, 2.18e-5, 4.57e-7, 2.23e-7 (cuts 402, 48, 2.05); \|dz\| 0.453, 0.0926, 1.18e-3 |
| Delta | 2.145468 (2.14545 to 2.14549) | 2.1454618704772517 after call 3, moving by 1.9e-9 in the last call (inside) |
| first-Jacobian pivot | 3.7e-5 (3.0 to 4.5e-5) | 3.5e-5 (inside); 3.6e-5, 3.5e-5 in calls 2, 3 |
| margin_min | 5.80e-4 | 5.839e-4 (inside) |
| wall per call | 1250 s (900 to 1500) | 1364, 1368, 1235 s (inside) |

Call 3 cut |F| by 2.05, under 10: the pilot's `floor_cut` (reason in run.out; the stop rules of t5's order, "the pilot's own rules"). Failed-D procedure: jac_diag at the 3.0155 start (`m317s_D3.0155_M320.npz`) and at the last converged state (3.016: `D3.015/diag/diag316c`, done at 02:57, state unchanged, reused). As an extra, read-only: jac_diag at the stalled state (`m317_D3.0155_M320_fail.npz`).

Predictions, written 04:13 UTC before the runs:
- start: sigma_min 5e-8 (5e-9 to 3e-7; the 3.015 start had 5.5e-9 at 3.3 times the |F|), at least one unpaired mode below 1e-6 at p 0.6; the linear model of the f64 step holds at lam 1 (|F(z + dz)| under 10 |F|) at p 0.8, since dz is 0.45 and call 1 cut 402x.
- stalled state: |F| 2.2e-7 (to 10%); sigma_min 4e-7 (1e-7 to 6e-7, as the converged 3.016's 4.3e-7); the largest F block is block 0 (the centre) at p 0.5, high harmonics (k above M/4) dominating; the linear model holds to 10% at lam 1 at p 0.4 (a step of 1.2e-3 cutting only 2x means the f64 step's accuracy, not nonlinearity).

### jac_diag at the 3.0155 start and at the stalled state: scored (2026-12-10 04:59 UTC; 5 threads each, 2813 s and 2637 s, exit 0 both)

| quantity | predicted | 3.0155 start | stalled state (after call 3) |
|---|---|---|---|
| \|F\| | 2.2e-7 (stalled) | 8.773e-3 | 2.2295e-7 |
| sigma_min | 5e-8 (5e-9 to 3e-7); 4e-7 (1e-7 to 6e-7) | 2.50e-7 (inside) | 4.49e-7 (inside) |
| sigma 0 to 7 | | 2.50, 4.17, 5.25, 6.40, 7.99, 8.28, 9.48, 10.16 (e-7) | 4.49, 5.02, 6.31, 7.19, 8.31, 8.42, 8.84, 9.11 (e-7) |
| pairing | unpaired mode below 1e-6, p 0.6 | sigma 0 and 1 unpaired (2.5e-7, 4.2e-7); pairs (4,5), (6,7) | pairs (0,1), (2,3), (4,5), (6,7): four clean pairs |
| harmonics | | all eight centre p1, harmonics 273 to 317 | all eight centre p1, harmonics 279 to 317 |
| pivots | | 3.48e-5 to 4.13e1 | 3.96e-5 to 4.39e1 |
| linear model at lam 1, \|F + J dz\| | | 3.5e-14 (4e-12 \|F\|) | 6.2e-17 (2.8e-10 \|F\|) |
| linear model at lam 1, \|F(z + dz)\| | holds: under 10 \|F\| (p 0.8); under 0.1 \|F\| (p 0.4) | 2.18e-5 (2.5e-3 \|F\|), the call 1 result of the solve | 2.16e-8 (0.0968 \|F\|): a cut of 10.3x |
| largest F block | block 0, high harmonics, p 0.5 | block 5 (node 4 to 5): p 8.8e-3 at k 57, a 5.3e-3 at k 0 | block 0 (centre): **a 2.23e-7 at k 25** (share k over M/4 0.12); p, m 1.6e-8 at k about 150 (share 0.99); every other block under 5e-13 |

Reading, from these numbers (no new solve):
- The weak directions do not carry the stalled residual. F = -J dz, so the part of F along a weak left direction is at most sigma_i |dz|: for the eight, at most 9.1e-7 x 4.53e-4 each (about 4e-10, under 0.2% of 2.2e-7 for any one; sqrt(sum sigma_i^2) x |dz| = 9.5e-10 for all eight, 0.4%). The step has |dz| / |F| = 2.0e3, against 1/sigma_min = 2.2e6.
- No mode is near round-off: sigma_min 4.5e-7 at the stalled state, four clean pairs, the same as the converged 3.016 (4.3e-7). The f64 LU solves its own system to 3e-10 |F|.
- The stall is the pilot's rule meeting a quadratic regime. |F| after the step is c |F|^2 with c = 1.07e6 (call 3: 4.57e-7 to 2.23e-7) and 4.3e5 (the diag's step: 2.23e-7 to 2.16e-8 by the linear model's own evaluation, a real F). The cut is 1 / (c |F|): 2.05 at 4.57e-7, 10.3 at 2.23e-7. 3.016's calls had c = 2.7e4 (2.74e-7 to 2.0e-9). So the constant is 15 to 40 times larger at 3.0155, and the F is a field at k 25 of the centre block.
- The floor_cut rule (min cut 10) ended a Newton run whose next step by this diag cuts 10.3x. No retry was made.

## D 3.0155 resumed from the call-3 checkpoint (t5's order, 2026-12-10 05:00 UTC)

Run: `resume3155.sh` (unit `i1153m3155r`), `pilot.py` on `m317s_D3.0155_M320.npz`, the march's flags (`--min_cut 2 --gate_calls 3 --gate_F 1e-3 --tol 1e-20`) with `--it_max 8` (five more calls) and `--floor_cut 2`. Why not `--floor_cut 10` unchanged: a resumed pilot applies the floor rule to the last recorded call (pilot.py `floor_stop` after the resume, line 405), and call 3's cut is 2.05, so the unchanged command stops with no call. With 2, the recorded call passes (4.57e-7 against 2 x 2.23e-7 = 4.46e-7, by 2.5%). The 10x rule for each new call is applied by the script's guard: a call k >= 4 with |F| >= 1e-20 and a cut under 10 stops the pilot, and the state after call k is in the checkpoint. 10 threads (the trueres of #1235 runs, 8), hard stop 14:30 UTC.

Predictions, written 05:09 UTC before the run (t5's: call 4 about 2.2e-8, call 5 2e-10 to 5e-10, call 6 below 3e-13):

| quantity | prediction | wrong if |
|---|---|---|
| \|F\| after call 4 | 2.16e-8 (1.9 to 2.4e-8: the diag's own evaluation of this step) | outside |
| \|F\| after call 5 | 1e-10 (1e-11 to 5e-10) | above 5e-10 |
| \|F\| after call 6 | 4e-15 (1e-17 to 3e-13) | above 3e-13 |
| c = F_next / F^2 per call | 4.3e5 (call 4), then falling; 3.016's calls: 2.7e4, 1.1e5 | c above 1.1e6 at any call |
| outcome | converged at call 7, p 0.6; at call 8, p 0.2; guard or floor stop, p 0.15; it_max, p 0.05 | |
| converged Delta | 2.14546187 (2.1454618700 to 2.1454618730) | outside |
| converged margin_min | 5.839e-4 (5.8e-4 to 5.9e-4) | |
| wall per call | 1250 s (1000 to 1500) | |

### D 3.0155 resume: result (2026-12-10 06:31 UTC)

Converged by `--tol 1e-20` after call 7 (four calls on top of the stalled three): `m317_D3.0155_M320.npz`, Delta 2.1454618697785045626474699203088129698448157329451, |F| 2.68e-25, margin_min 5.8387e-4, own plan 1629 of 1694 steps used, resumed session 5248 s. The stalled state's Delta (2.14546187048) was 7.0e-10 above it.

| call | \|F\| after | cut | c = F_next/F^2 | dDelta |
|---|---|---|---|---|
| 3 (before) | 2.23e-7 | 2.05 | | |
| 4 | 2.16e-8 | 10.3 | 4.3e5 | -1.11e-9 |
| 5 | 1.45e-10 | 149 | 3.1e5 | +4.11e-10 |
| 6 | 9.98e-16 | 1.45e5 | 4.7e4 | +1.79e-12 |
| 7 | 2.68e-25 | 3.7e9 | 2.7e5 | +1.45e-17 |

Scored against the 05:09 predictions: |F| after calls 4, 5 and 6 all inside their ranges (t5's range for call 5, 2e-10 to 5e-10, was missed on the low side: 1.45e-10). c at every call 3.1e4 to 4.3e5, below 1.1e6. Outcome: converged at call 7 (p 0.6). Wall per call 1305 s (range 1000 to 1500). Margin 5.8387e-4 (range 5.8e-4 to 5.9e-4). **Delta missed:** 2.14546186978 is below the range 2.1454618700 to 2.1454618730 by 2.2e-10; the call 4 step moved Delta by -1.11e-9 and I had centred the range on the stalled state. c is not monotone (call 7: 2.7e5 against call 6's 4.7e4): at |F| 1e-15 the residual is at the double-double floor of the call's arithmetic, so call 7's c is not a quadratic-regime value.
The floor_cut rule at 10 stopped the earlier run at call 3 with the cut 2.05, and the next cut was 10.3: a run still in its quadratic regime, as the jac_diag reading said (c 4e5 to 1e6 there against 2.7e4 for 3.016).

## D 3.0150 from the quad predictor over 3.0155, 3.016, 3.017 (t5's order, 2026-12-10 06:33 UTC; nodes confirmed by t5)

Folder `D3.015q/` (the failed series-start run is in `D3.015/`), tag `m3150q`, script `run_m3150.sh` (unit `i1153m3150`): replan of the 3.0155 state (tag `m317r`, in `D3.0155/`), sign and zero control builds (must exit 1), the build with `--delta0 quad`, then `pilot.py --it_max 8 --tol 1e-20` with its own floor rule (`floor_cut` 10: a call cutting |F| by less than 10 while |F| >= 1e-20 stops the run, which is the order's guard; fresh run, so no `floor_cut 2`). Stop 12:30 UTC. 10 threads while `i1235tr` runs.

**K3 x P3 check (written pass rule: predicted start |F| = K3 x P3 <= 1.5e-2, else stop and report before any solve).**
P3 = |(3.015-3.0155)(3.015-3.016)(3.015-3.017)| = 1.000e-9. K3 from the last measured (3.0155: 8.773e-3 / 1.875e-9) = 4.68e6; the three measured K3 so far are 2.35e6, 3.53e6, 4.68e6, and the failed 3.015 start gave 4.55e6. Predicted start |F| = 4.7e-3 (range 3.5e-3 to 7e-3, K3 3.5e6 to 7e6). The rule's bound is 1.5e-2, K3 1.5e7, 3.2 times the last. **Pass.**

Predictions (written 06:35 UTC before the build):

| quantity | prediction | wrong if |
|---|---|---|
| start \|F\| | 4.7e-3 (3.5e-3 to 7e-3) | outside |
| Delta0 (quad predictor) | 2.1386239088047 | differs from the build's line in the 13th digit |
| converged Delta, centred on the predictor | 2.138624 +- 1.0e-5 (2.138614 to 2.138634); expected 2.1386206 (cubic term -3.3e-6 from f[3.0155..3.018] = 3322, perhaps up to -6.6e-6 as Delta''' grows) | outside the range |
| \|F\| after call 1 | 6.6e-6 (3e-6 to 1.5e-5; F1/F0^2 was 0.28 at 3.0155, 0.32 at 3.016) | outside |
| \|F\| after call 2 | 5e-8 (5e-10 to 1e-7; F2/F1^2 was 960 at 3.0155, 13 at 3.016) | outside |
| \|F\| after call 3 | 2e-8 to 1e-12 | a cut under 10 at call 3 stops the run: p 0.4 (the 3.0155 pattern) |
| outcome | converged at call 6 to 8, p 0.4; stopped by the cut rule, p 0.4; 8 calls without tol, p 0.1; build or control failure, p 0.1 | |
| margin_min | 5.85e-4 (5.8e-4 to 5.95e-4) | outside |
| wall per call | 1300 s at 10 threads (1000 to 1500) | |
| B1, B2, controls | both checks pass, both controls exit 1 | |

### D 3.0150 result (2026-12-10 07:27 UTC, scored 08:15 UTC): call 1 cut |F| by 1.14; the pilot's cut rule stopped it

Run `D3.015q/` (tag `m3150q`, first start stopped 07:03 and restarted: its replan of the 3.0155 state had run at the pilot's default tol 1e-28, two Newton calls, where the march's replans use 1e-20 and take none; the discarded replan files are in `D3.0155/replan_tol1e-28_discarded/`). Sign and zero controls exit 1, B1 and B2 pass (B2 difference 5.93e-10).

| quantity | predicted | measured |
|---|---|---|
| start \|F\| | 4.7e-3 (3.5e-3 to 7e-3) | 5.006e-3, K3 5.01e6 (hit) |
| Delta0 (quad) | 2.1386239088047 | 2.13862390880475 (hit) |
| \|F\| after call 1 | 6.6e-6 (3e-6 to 1.5e-5) | **4.38e-3, cut 1.14 (miss)**; the step had lam 0.125, \|dz\| 0.443, dDelta taken -5.16e-7 |
| outcome | stop by the cut rule p 0.4, at call 3 | stopped at call 1 (the rule, not the 3.0155 pattern) |
| wall per call | 1300 s | 1286 s (hit) |
| converged Delta, margin | | not reached; start margin 5.7995e-4 |

The full step's Delta component is -5.16e-7 / 0.125 = -4.1e-6, so the step would put Delta at 2.13861978: inside the predicted range and next to the cubic estimate (-3.3e-6 to -6.6e-6). The Delta direction is right; the rest of the step is not usable.

jac_diag (`D3.015q/diag/`, 5 threads each, 2540 s and 2430 s), against the 3.0155 start and the converged 3.0155 state:

| state | \|F\| | \|dz\| | sigma 0..3 | real \|F(z+dz)\| (lam 1) | linear model (lam 1) |
|---|---|---|---|---|---|
| 3.0155 start | 8.77e-3 | 0.453 | 2.50, 4.17, 5.25, 6.40 (e-7) | 2.18e-5 (2.5e-3 \|F\|) | 3.5e-14 |
| 3.0150 start | 5.01e-3 | 0.443 | 1.59, 3.97, 6.10, 6.41 (e-7) | 296 (5.9e4 \|F\|) | 3.8e-14 |
| 3.0155 converged | 2.68e-25 | 4.1e-21 | 4.55, 4.93, 6.27, 6.66 (e-7) | 3.9e-28 (1.4e-3 \|F\|) | 5.9e-34 |
| 3.015 old start (series Delta0) | 2.73e-2 | 1.39 | 5.5e-9, 1.28e-7, 3.3e-7, 4.7e-7 | 1.4e4 | 2.8e-13 |

- The f64 step solves the linear model to 4e-14 at every state, so the linear algebra is sound. The step has the same size at the two 3.0155 and 3.0150 starts, 0.44 to 0.45. At 3.0155 the full step cuts |F| 400 times; at 3.0150 it multiplies |F| by 5.9e4.
- sigma 0 at the start: 1.59e-7, with no unpaired mode (the old 3.015 start had 5.5e-9). All eight weakest modes are centre p1 harmonics 247 to 317; the weakest pair's harmonic centre fell from 283 (3.0155 start) to 257 (3.0150 start). Each weak mode's Delta component is 1e-6 to 3e-6.
- The residual has the same layout at all three starts (node 4 to 5 block, p at k 47 to 57; valley block a at k 0; blocks 10 to 14 m at k 150 to 160), scaled by K3 x P3, so the failure is not a new residual structure. The weak directions carry at most sigma x |dz| = 7e-8 of |F| (1e-5 of it).
- Reading: the step's size and direction are as at 3.0155, the sigma are as at 3.0155 within 1.6, and the quadratic neighbourhood has still shrunk: the same |dz| is inside it at 3.0155 and 5.9e4 times outside it at 3.0150. This fits macm3's centre-series finding (the first node's series stops converging below about D 3.018); it does not test it.
