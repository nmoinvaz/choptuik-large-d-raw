# I1153-dh610/pilot: tilted-chart Newton solves of #1153, P1 at D 3.04315 and P2/P3 at D 3.0430 and 3.0425 (M 320, M 384), and the nochart control

Machine: dh610 (Fedora, Linux 7.3.3, i7-12700, 10 threads, nice 10). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153

Code: `hp/i1153/pilot.py` and `hp/i1153/p1_check.py` at d9a62394 of origin/wip/i1153-pilot (from feat/i1153-tilt 448c64b8). The
native `hp` module is the 448c64b8 build of `I1153-dh610/bits/`. Run started 2026-12-03 21:13 UTC, control ended 2026-12-04 02:00 UTC.

Inputs: the x-chart states `I945-win2/leg/states/lowD343_D3.043150_M320.npz` (blob c23b9cb3) and `_M384.npz` (blob ac964813).
The tilt is the valley's: h' = A(phi - <phi>), A 1.45e-3, kappa 5.5, on the segment [0.01, 0.02] (`set_tilt`, plan, `set_segs` as in
`tilt_k2.py`). Newton is `driver.newton_solve` (f64 Jacobian, block storage), one step per call, with the residual-floor rule:
stop when |F| < 1e-20 and a step cuts |F| by less than 10 times.

## Commands

Each as its own systemd unit with a 6 h cap, in sequence (`run_p1.sh`):

    python3 i1153/pilot.py <state> <this folder> --threads 10                # i1153p1-m320, i1153p1-m384
    python3 i1153/pilot.py <M 320 state> <this folder> --threads 10 --mutate=nochart   # i1153p1-ctl
    python3 -I i1153/p1_check.py <this folder>                                # p1_check.log

Checks run first (`selftest/`): `pilot.py --selftest` (h = 0 profile against p1's `valley_fit.json`, tilted profile against p2 and
K2, four floor-rule cases) and its mutations `--mutate=idx|chart|rule` (each exits 1); `p1_check.py --selftest` and
`--mutate=bar` (exits 1).

## Result

| | M 320 | M 384 |
|---|---|---|
| reason | floor | floor |
| Newton steps (wall) | 4 (5612 s) | 4 (10294 s) |
| \|F\| per state | 7.6e-7, 1.1e-12, 2.5e-23, 1.7e-28, 4.8e-29 | 1.1e-7, 3.7e-14, 9.7e-26, 1.5e-28, 1.5e-28 |
| Delta | 2.4315907418847315207 | 2.4315907417839909508 |
| x chart's Delta | 2.4315907418847831523 | 2.4315907417839929569 |
| tilted minus x chart | -5.2e-14 | -2.0e-15 |
| tilted segment's steps | 1409 | 1512 |
| min(c - x + omega x_theta), the margin | 1.116e-3 | 1.153e-3 |
| min(c - x) on the plan | 1.692e-6 | 1.588e-6 |
| least <c - x> | 0.027104460466265 | 0.027104460466403 |
| end mismatch of the tilted segment (rel), start / end | 7.95e-8 / 2.8e-31 | 1.16e-8 / 5.9e-31 |
| peak RSS | 2331 MB | 3190 MB |

| Bar | Value | Pass |
|---|---|---|
| \|Delta(384) - 2.431590741783993\| <= 1e-9 | 2.049e-15 | yes |
| \|Delta(384) - Delta(320)\| <= 1e-9 | 1.007e-10 (x chart: 1.008e-10) | yes |
| both solves converged | floor, floor | yes |
| control `--mutate=nochart` not converged or misses the first bar | not converged: `ValueError: singular or non-finite pivot at column 642 (NaN)` after 0 steps, 1325 s | yes |

`p1_check.py` exit code 0. The control's residual is non-finite at the start (|F| inf), so it fails by non-convergence. Its Delta
stays at the start value 2.4315907418847831523, which is 1.008e-10 from the bar's reference, inside 1e-9: the control does not
miss the first bar, it never produces a Delta.

Each iteration costs 1310-1410 s at M 320 and 2360-2700 s at M 384, almost all in the Jacobian (`t_jac`); the LU is 1.5-3.4 s.
The last step of each solve is at the floor: lam 0.125 at M 320 and 1/1024 at M 384, no change in Delta.

## P2 and P3: D 3.0430 and 3.0425

Code: `hp/i1153/pilot.py` (with `--D` and `--Delta0`, 4ddcb1bb) and `hp/i1153/p23_check.py` (9b0e817b) of origin/wip/i1153-pilot, with the
same 448c64b8 native build. Started 2026-12-04 02:12 UTC (`start_time_p23.txt`), last solve ended 20:14 UTC.

Each solve starts from the converged tilted state of the D above at the same M (3.043150 for 3.0430, then 3.0430 for 3.0425). D in the
state is set to the new D and Delta is replaced by the series' M512 value (`I1153-mac/p3/pilot_predictions.csv`): 2.430367360516 at
3.0430, 2.426271035955 at 3.0425. The state's saved tilted plan and valley index are reused, since planning from a state that does not
solve the new D is irregular at the sonic line. Newton and its floor rule are P1's.

    python3 i1153/pilot.py <state of the D above> <this folder> --D <D> --Delta0 <Delta> --threads 10
        # units i1153p2-d30430-m320, i1153p2-d30430-m384, i1153p2-d30425-m320, i1153p2-d30425-m384
    python3 -I i1153/p23_check.py <this folder> <pilot_predictions.csv> <oval.csv>              # p23_check.log

One unit at a time, 10 threads at nice 10. `run_p23.sh` ran the first three with a 21600 s cap; it was stopped while the third ran,
and `run_p23b.sh` ran the fourth with a 36000 s cap (3.0430 M 384 had used 19919 s of 21600 s). Solves 1-3 were not interrupted.

Checks run first (`selftest_p2/`): `pilot.py --selftest_reuse` reproduces the stored P1 state bit for bit (`reuse_none`), and each of
`--mutate=noD` and `--mutate=noDelta` fires; P1's `--selftest` after the edit is unchanged; `p23_check.py --selftest` and `--mutate=bar`
(exits 1).

| | 3.0430 M 320 | 3.0430 M 384 | 3.0425 M 320 | 3.0425 M 384 |
|---|---|---|---|---|
| stop reason | floor | floor | tol | tol |
| Newton steps (wall) | 5 (7368 s) | 6 (19919 s) | 6 (12920 s) | 6 (24702 s) |
| \|F\| per state | 2.1e-2, 1.0e-4, 5.1e-8, 7.8e-15, 1.4e-27, 1.1e-27 | 2.1e-2, 1.0e-4, 5.2e-8, 8.2e-15, 1.3e-26, 3.0e-28, 2.2e-28 | 6.9e-2, 1.1e-3, 6.5e-6, 1.1e-10, 8.2e-20, 5.3e-28, 2.1e-29 | 6.9e-2, 1.1e-3, 6.6e-6, 1.1e-10, 4.6e-20, 1.1e-27, 9.4e-29 |
| time per step | 1238-1548 s | 2829-3517 s | 1683-1854 s | 3397-3577 s |
| min(c - x + omega x_theta), the margin, least over states | 1.104e-3 | 1.141e-3 | 1.064e-3 | 1.101e-3 |
| min(c - x) of the converged state | -6.870e-6 | -6.913e-6 | -3.545e-5 | -3.529e-5 |
| oval.csv gap_line | -6.834e-6 | -6.834e-6 | -3.531e-5 | -3.531e-5 |
| least <c - x> along the segment | 0.027088 | 0.027088 | 0.027031 | 0.027031 |
| \|Delta - series\| | 1.033e-10 | 8.2e-13 | 1.122e-10 | 4.2e-12 |
| tilted steps used (own plan of the converged state) | 1409 (814) | 1512 (886) | 1409 (841) | 1512 (906) |
| peak RSS | 2248 MB | 3334 MB | 2332 MB | 3361 MB |

| D | \|Delta(384) - Delta(320)\| | the x chart's above the closing |
|---|---|---|
| 3.0430 | 1.042e-10 | 1.0e-10 |
| 3.0425 | 1.164e-10 | 1.0e-10 |

Bars (`p23_check.py`, exit code 0): every solve converged, the margin stays positive at every state, min(c - x) of the converged state is
negative, and |Delta - series| <= 1e-8: all four pass. At 3.0425 the last call to Newton, made with |F| already below tol, spent a full step
(1843 s at M 320, 3373 s at M 384) before returning "converged" with the state unchanged.

## Step 1: a converged state returns at once (2026-12-04)

Code: `hp/i1153/pilot.py` and `hp/i1153/tol_check.py` at 40ed0cfc of origin/wip/i1153-pilot, same 448c64b8 native build. The budget of
30 h started 2026-12-04 20:18 UTC (`start_time_p4.txt`). `pilot.py` tests |F| < `--tol` before each Newton call; `--no_tol_check`
is the control (Newton first, as the P2/P3 runs did). `tol_check.py` runs pilot.py on the converged D 3.0425 M 320 state (no `--D`)
and checks: exit 0 within 600 s, reason tol, 0 Newton steps, 0 Newton calls, no log line `Newton call N of at most`, and the saved
state's hi and lo words, D and M equal to the input's bit for bit.

| Run | Result |
|---|---|
| `selftest_p4/tol_pos` (`tol_check.log`, rc 0) | all six checks pass; 38 s; log `|F| 2.11e-29 < 1e-28: no Newton call` |
| `selftest_p4/tol_ctl` with `--no_tol_check` (`tol_check_control.log`, rc 1) | six checks fail; Newton call 1 starts and is killed at the 420 s cap |

A first control run was discarded: the check searched the log for the text `Newton call`, which also matched the new line
`no Newton call`; it now matches `^<time> Newton call N of at most`. The Newton call that the check saves is a full Jacobian,
1843 s at M 320 and 3373 s at M 384.

## Step 2: replanning at the converged state (2026-12-04)

Code: `hp/i1153/pilot.py --replan` (94f93a6a), `replan_check.py` (c6b0026e), same build. `--replan` plans the valley segment again at
the start state (a converged one, no `--D`) on the true chart; the other segments keep their plan. `replan_check.py` compares the
replanned run with the stored run at the same D and M: converged, |Δ(new) − Δ(stored)| ≤ 1e-10 at M 320 and 1e-11 at M 384
(written before the run), margin > 0, min(c − x) < 0.

| State | Tilted steps, stored → replanned | Replan | Start \|F\| on the new plan | Newton steps | Δ(new) − Δ(stored) | Check |
|---|---|---|---|---|---|---|
| D 3.0425, M 320 | 1409 → 841 | 7 s | 2.11e-29 | 0 | 0 (same bits) | rc 0 (`replan_check_M320.log`) |
| D 3.0425, M 384 | 1512 → 906 | 30 s | 9.42e-29 | 0 | 0 (same bits) | rc 0 (`replan_check_M384.log`) |

Both starts are below `--tol` (1e-28), so step 1's pre-check returns before any Newton call, and the Δ bar passes with a difference of
exactly 0. What the run measures is the residual of the same state on a plan with 40% fewer steps, an independent discretization of the
integration, equal to the stored plan's to the tolerance of the plan (tol_step 1e-30). The Δ bar alone cannot fail on a state that
passes this residual test.

Control (`replan_ctl_D3.0425_M320.{log,jsonl}`, `--tol_step 1e-6`, a coarse plan of 267 steps): start |F| 2.51e-06. One Newton step
(λ = 0.25, 867 s) moved Δ by 1.129e-10, over the M 320 bar. I stopped it by hand after that step (20:48 UTC; `control_partial.txt`):
it is not the planned run to convergence, and `replan_check.py` was not run on it. The chain script that waited for it, `run_p4b.sh`,
stopped with "did not converge" (`p4b_stopped.txt`); `run_p4c.sh` replaced it. The M 384 replan ran by hand (unit `i1153p4-m384`,
rc 0) because the chain runs the M 320 states only.

## Step 3: below the closing, M 320 (2026-12-04 on)

Code: `hp/i1153/pilot.py` (`--min_cut`, `--gate_calls`, `--gate_F`: 6bf4504a; `gate_check.py` passes, and fails under `--mutate=cut`
and `--mutate=gate`), `series_at.py` (ab45d572, the start Δ0 from the M 512 series; its control recomputes the five stored M512
predictions to 1e-12 and fails under `--mutate`), `p5_check.py`. t5's rule for the jump 3.0425 → 3.03: stop when a call cuts |F|
by less than 2, or when |F| is not below 1e-3 after 3 calls; then step through D 3.040 and 3.035, each from the converged state
above it, with Δ0 from the series.

The jump started on the stored 1409-step plan (`pilot_D3.0300_M320`, killed 20:59:48 UTC in its first call; its log and stdout
are in `stopped_stored_plan/`), then ran on the 841-step replan (`replan_D3.0425_M320.npz`). The start |F| is 2.0985645782013638
on both plans, to every digit.

| Run | Call | \|F\| | Cut | Line search λ | Full step dz | Δ | Call time |
|---|---|---|---|---|---|---|
| `p5r_D3.0300_M320`, 841 steps | start | 2.0986 | | | | 2.313268307356 (series) | |
| | 1 | 1.9678 | 1.07 | 0.0625 | 964 | 2.31655070 | 1369 s |

The rule stopped it after call 1 (reason `cut`, 21:23:55 UTC, rc 1, `i1153p5r-d3030-m320.rc`). `run_p5s.sh` then started the steps
(unit `i1153p5s-m320`): D 3.040 (Δ0 2.405351653076, tail estimate 2.3e-10), D 3.035 (2.361133864600, 2.5e-8), D 3.030 (2.313268307356)
from the converged state above, replanning a converged state whose own plan outgrows the plan it used. `run_p4c.sh` (the first
chain, which would have gone on to the stored-plan jump) was stopped by hand at 20:59:48 UTC.

### D 3.040, M 320 (2026-12-04 21:24 to 2026-12-05 00:13 UTC)

`p5s_D3.0400_M320` started from the 3.0425 state copied (D and Δ0 replaced, plan 841), as the chain `run_p5s.sh` ran it, with no
stop rule of its own. The start |F| is 0.3592 with the series' Δ0 2.405351653076. Reason `floor`, rc 0, 8 Newton calls, 10141 s,
|F| 1.27e-28 at the end. The code revision the json records (6e6302b7) is the HEAD at its end; the run started on ab45d572, and the
later commits only add `--prev` and `--start_max`.

| Call | \|F\| | Cut | λ | dz | dΔ | Call time |
|---|---|---|---|---|---|---|
| start | 0.3592 | | | | | |
| 1 | 2.019e-2 | 17.8 | 1 | 90.1 | +2.48e-3 | 1288 s |
| 2 | 4.812e-3 | 4.2 | 1 | 55.0 | -2.88e-3 | 1329 s |
| 3 | 2.774e-5 | 173 | 1 | 4.61 | +4.0e-4 | 1408 s |
| 4 | 7.238e-9 | 3.8e3 | 1 | 5.6e-2 | +8.8e-7 | 1194 s |
| 5 | 3.750e-14 | 1.9e5 | 1 | 2.3e-4 | +1.5e-10 | 1207 s |
| 6 | 5.141e-25 | 7.3e10 | 1 | 1.0e-10 | +4.7e-16 | 1179 s |
| 7 | 2.699e-28 | 1.9e3 | 1 | 6.9e-21 | +5.7e-28 | 1151 s |
| 8 | 1.267e-28 | 2.1 | 0.5 | 1.3e-25 | +3e-31 | 1165 s |

| Quantity | Value |
|---|---|
| Δ | 2.4053516530505993052 |
| series M512 Δ(3.040) | 2.405351653076 (tail estimate 2.28e-10, bar 3 × tail 6.8e-10) |
| Δ − series | -2.5e-11 |
| min(c − x + ω x_θ), the margin, least over states | 8.31e-4 (the state after call 1; 8.62e-4 at the end) |
| min(c − x) of the converged state | -1.795e-4 |
| tilted steps used, own plan of the converged state | 841, 1002 |

The own plan (1002) is longer than the 841 steps used, so the plan does not close (p5_check.py bar 5): the converged state is
replanned (`p5sr_D3.0400_M320`, unit `i1153p5s-d30400-m320-replan`) before the next D.

The secant predictor (t5's instruction after call 2, for D 3.040 and every later step): the start is z(D) = z1 + r (z1 − z2), r = (D − D1)/(D1 −
D2), in double-double, from the last two converged states, with Δ0 from the series (`pilot.py --prev`, 96daca5f; `--start_max`
ends a fresh run whose start |F| is not below it before any Newton call). At D 3.040 from 3.0425 and 3.0430 (r = 5) the start
|F| is 6.66e-2, against 0.359 for the copy (`probeX_D3.0400_M320.*`, no Newton call). `secant_check.py` (6e6302b7; logs
`secant_check*.log`, rc 0, and rc 1 under `--mutate=Dswap` and `--mutate=zswap`): on planted quadratic families in double-double the
prediction is the line through the two states to 2e-31; on the stored states the prediction of D 3.04315 from 3.0430 and 3.0425
(r = 0.3) has a z error 2.89e-2 against 2.16 for the copy and |F| 8.5e-4 against 2.06e-2; the stored 3.04315 state's |F| is 4.8e-29
on the plan. `probeSa` (`--start_max 0.1`: runs on, reason `it_max`) and `probeSb` (`--start_max 0.05`: reason `start`) test the
start rule. The copy solve was not stopped: its call 3 was under t5's 1e-3 gate. The copy chain `i1153p5s-m320` was stopped by hand at 22:33 UTC
(`systemctl --user stop`; the solve's own unit ran on), so that D 3.035 and 3.030 start from the predictor. `run_p5x.sh` runs the later steps (unit
`i1153p5x-m320`).

### Replan at D 3.040, and the steps below it (2026-12-05)

The replan of the 3.040 state (`p5sr_D3.0400_M320`, 1 Newton call): own plan 1002 steps, closed, |F| 7.29e-30. Later states start on
that plan and stay on it; the intermediate states are not replanned (an intermediate state converged on the shorter plan satisfies
the longer plan's equations to about 1e-27). The last D of each M gets one replan.

The secant start from 3.040 and 3.0425 (r = 2 for 3.035, 1 for 3.0375, 0.5 for 3.03875) has start |F| 0.376 at 3.035
(`startonly_r2_*`, no Newton call, rc 1 by `--start_max 0.1`), 0.125 at 3.0375 (`startonly_r1_*`) and 4.63e-2 at 3.03875 (the solve
`p5x_D3.038750_M320`). The start |F| follows K2 (D − D1)(D − D2), with K2 about 0.89e4 to 1.0e4, so the 0.1 limit allows steps of only
about 0.0013 from the secant.

The quadratic predictor (t5's instruction): z(D) = z1 + a (z1 − z2) + b (z2 − z3), the parabola through the last three states on the
same grid, with a = (D − D1)/(D1 − D2) + P/(D1 − D2), b = −P/(D2 − D3) and P = (D − D1)(D − D2)/(D1 − D3), in double-double
(`pilot.py --prev STATE2 --prev2 STATE3`, `extrapolate_quad`, 1d502610). The start |F| should follow K3 (D − D1)(D − D2)(D − D3).
`quad_check.py` (1d502610; `quad_check.log` rc 0, `quad_check_Dswap` and `quad_check_zswap` rc 1, 7 FAIL lines each): planted cubic
families in double-double give the parabola's own error e (D − D1)(D − D2)(D − D3) to 1e-31 at the four steps of the run; on the
stored states the retrodiction of D 3.040 from 3.04315, 3.0430 and 3.0425 has a z error 0.161 against 2.36 for the secant and |F|
1.35e-2 against 6.66e-2 (ratios 6.8e-2 and 0.20; bars 1/2). The stored 3.040 state's |F| on its plan is 7.3e-30.

The start probes from 3.040, 3.0425 and 3.0430 (`probeq_*`, `--it_max 0`, no Newton call) measure the law:

| D | P3 = (D − D1)(D − D2)(D − D3) | start \|F\| | K3 |
|---|---|---|---|
| 3.03875 | 1.992e-8 | 1.2945e-2 | 6.50e5 |
| 3.0375 | 6.875e-8 | 4.4482e-2 | 6.47e5 |
| 3.035 | 3.000e-7 | 0.18632 | 6.21e5 |
| 3.040 (retrodiction) | 2.3625e-8 | 1.35e-2 | 5.7e5 |

Each step's prediction is written to `p5q_predictions.csv` (D, nodes, K3, P3, predicted \|F\|) before its run, and the measured start
|F| beside it afterwards. Feeder states (states that only feed the next predictor) stop at |F| < 1e-12 (`--tol 1e-12`, reason `tol`,
no Newton call from a state already below it); the last D of each M converges to 1e-28 and is replanned once. `delta_csv.py`
(b55411d9) labels a feeder row `feeder` and gives it its own `Delta_err` (the gain of its last call times its final |F|), never the
converged rows' err. `feeder_trim_d303875.sh` cut the D 3.03875 solve (started with the default tol) at the first state below 1e-12.

### D 3.03875, M 320 (2026-12-05 00:41 to 02:15 UTC)

The solve was launched before the quadratic predictor and started from the secant through 3.040 and 3.0425, with |F| 4.63e-2 (the
parabola's start from 3.040, 3.0425 and 3.0430 is 1.29e-2, `probeq_D3.038750_M320`). Four Newton calls cut |F| to
5.60e-4, 6.33e-6, 7.96e-11 and 7.07e-19 (Delta 2.3946063639023039, 1002 tilted steps, margin 7.568e-4, min(c − x) −2.531e-4). The trim
fired at 02:14:35, when the checkpoint of state 4 was on disk and the log's last line was `Newton call 5`: it stopped the unit and
resumed it at once with `--tol 1e-12`, which ended on reason `tol` with no further call (`p5x_D3.038750_M320`, converged, own plan
1115 steps against 1002 used, so the state is a feeder and is not replanned). Delta against the M 512 series 2.394606364571 differs
by 6.7e-10 (tail estimate 9.3e-10, bar 3 x tail 2.8e-9). It saved the call 5 and any later call to 1e-28 (about 22 min each).

### D 3.035, M 320 (2026-12-05 02:15 to 04:19 UTC)

The parabola through 3.03875, 3.040 and 3.0425 started at |F| 0.106 (predicted 0.0886 from K3 6.3e5; K3 measured 7.54e5), on the 1002-step
plan, which is in 0.1-0.4, so the step ran with `--start_max 0.4`. Five calls took |F| to 1.72e-3, 1.39e-4, 2.59e-8, 1.43e-12 and
4.61e-21 (22-27 min each, 10 threads); state 4 stood just above the 1e-12 feeder bar, which cost the fifth call. Delta
2.3611338403964957537643445290188757788081918768515 against the M 512 series 2.361133864600 differs by 2.4e-8 (tail estimate 2.47e-8,
bar 3 x tail 7.4e-8). The state's own plan is 1723 steps against 1002 used (`own_plan_steps`), so it is a feeder whose plan is open.
Margin on the 1002-step plan 4.241e-4, min(c − x) −4.79e-4.

### The nonfinite start at D 3.0325 and the amended rule (2026-12-05 04:20 UTC)

The parabola's start for D 3.0325 on the reused 1002-step plan has a residual that is not finite (`nonfinite_r1_*`: |F| inf, reason
`nonfinite start`, no Newton step, rc 1). The plan of the 3.035 state does not cover that D, since its own plan is 1723 steps. t5 amended
the rule (issuecomment-7431826655): when the start on the reused plan is not finite (or above `--start_max`) while the previous state's
own plan gives a finite |F|, the previous state is replanned (`--replan --tol 1e-12`, no Newton call), the next start is probed
(`--it_max 0`) on the new plan, and the chain goes on.

| state | plan used | own plan | note |
|---|---|---|---|
| 3.0425 (M 320 replan) | 1002 | 1002 | closed |
| 3.040 (`p5sr`) | 1002 | 1002 | closed |
| 3.03875 (`p5x`) | 1002 | 1115 | only z carried to the new plan |
| 3.035 (`p5xr`) | 1723 | 1723 | replanned 04:22, 14 s planning, |F| 1.50e-18, closed |

The parabola's three states carry their z vectors only: `pilot.start_state` takes the plan and the valley angle from the first state,
so the older two states (3.03875 on 1002, 3.040 on 1002) enter as vectors on the same grid, and the start is on the 3.035 state's
1723 steps (`probeqR_D3.0325_M320`, `--it_max 0`): |F| 0.1123 (predicted 0.0884, K3 9.58e5), margin 1.765e-4, min(c − x) −6.47e-4.
`run_replan035.sh` is the replan and the probe; `probeRp_D3.0350_M320` is an earlier replan probe of the same state (`--it_max 0`,
|F| 1.50e-18).

### A and the margin (2026-12-05 04:28 UTC, `--it_max 0` probes)

The margin min(c − x + ω x_θ) falls by about 2.0-2.4e-4 per 0.0025 in D (4.24e-4 at 3.035, 1.76e-4 at the 3.0325 start), which reaches
zero near D 3.030 at A 1.45e-3. A raises the margin and leaves min(c − x) as it was:

| state | A 1.45e-3 | A 2.5e-3 | plan steps (1.45e-3 / 2.5e-3) |
|---|---|---|---|
| 3.035, converged (`probeA035`) | 4.241e-4 | 5.739e-4 | 1723 / 1379 |
| 3.0325 start (`probeA0325`) | 1.765e-4 | 3.275e-4 | 1723 / 1379 |

The 3.035 state, converged at A 1.45e-3, has |F| 4.20e-7 on the A 2.5e-3 chart, so a change of A needs a new solve, not a reuse. Delta
does not depend on A. pilot.py takes A from its command line, not from the state, so a `--replan` without `--A` returns to 1.45e-3.
Per t5 the last step (D 3.030) runs at A 2.5e-3 on both M (`chain_q.py --A_last`); the earlier states stay at 1.45e-3.

### D 3.0325, M 320 (2026-12-05 04:25 to 08:41 UTC)

On the 3.035 state's own 1723-step plan (the amended rule above). Start |F| 0.1123 (predicted 0.0884 from K3 7.54e5), in 0.1-0.4, so
`--start_max 0.4` was used. Five calls (50-52 min each, 1723 steps, 10 threads) took |F| to 1.92e-3, 1.76e-4, 1.61e-7, 5.88e-11 and
4.05e-18; |F| was below 1e-3 after call 2 and every call cut it by more than 2x, so the gate (3 calls) held, and the state of call 5
ended on `tol` with no further call. Every first-call Newton step had lam 1. Delta 2.3376979781382319102984492716361925982183876340722 against the M 512 series
2.337698111087 differs by 1.33e-7 (tail estimate 1.33e-7, bar 3 x tail 4.0e-7). Margin 1.863e-4, min(c − x) −6.348e-4. Its own plan is
3081 steps against 1723 used: the plan grows 1.8x from D 3.035 to 3.0325. `p5xr_D3.0325_M320` is the replan at A 1.45e-3 (3081 steps,
|F| 4.05e-18, no Newton call, 231 s); `p5xa_D3.0325_M320` is the replan onto A 2.5e-3 (2103 steps, margin 3.381e-4, |F| 7.48e-7 on that
chart: the state is not a solution of the new chart).

### D 3.030, M 320, first attempt at A 2.5e-3 (2026-12-05 08:50 to 09:50 UTC)

Probes (`probe030a`, `probe030c`: A 1.45e-3; `probe030b`: A 2.5e-3; `run_probe030.sh`, `--it_max 0`): the start from 3.0325, 3.035 and
3.03875 is not finite at A 1.45e-3, on the 1723-step plan and on the state's own 3081 steps, and at A 2.5e-3 it has |F| 0.133, margin
+8.03e-5, min(c − x) −8.10e-4 (2103 steps). The extrapolated margin is −0.5e-4 at A 1.45e-3 and +0.9e-4 at A 2.5e-3.

The solve (`run_q030.sh`, `chain_q.py --A_last 2.5e-3`, 83dca4e7; files `cut1_*`) took call 1 in 59 min: |F| 0.133 -> 0.116, a cut of
1.15x against the 2x bar, so it ended on reason `cut` (rc 1). The full Newton step had |dz| 27.2 and was backtracked to lam 0.125
(dDelta −1.1e-4); the first calls at 3.03875, 3.035 and 3.0325 took lam 1 with |dz| 3.9, 14.7 and 17.2. The margin stayed +8.2e-5, so
the margin rule did not fire. The smallest pivot of the first Jacobian is 4.5e-5 (4.3e-5 at 3.0325, 4.7e-5 at 3.035, 5.2e-5 at
3.03875): no sign of a fold in it. The start's |F| 0.133 is K3 1.215e6 (K3: 6.5e5, 7.5e5, 9.6e5, 1.2e6 at the four steps), 1.27x the
prediction from K3 9.58e5.

The start probes of 3.031 and 3.0315 from the same three states (`probe031`, `probe0315`, `run_probe031.sh`, A 2.5e-3): |F| 5.68e-2
(predicted 5.65e-2) and 3.14e-2, margin +1.866e-4 and +2.383e-4, min(c − x) −7.37e-4 and −7.02e-4. t5 chose 3.031 as a feeder at
A 2.5e-3 with the cut rule kept (`run_q031.sh`).

### D 3.031, M 320, feeder at A 2.5e-3 (2026-12-05 09:54 to 12:11 UTC)

`run_q031.sh`, `chain_q.py --A_last 2.5e-3`, tol 1e-12, 83dca4e7; files `p5x_D3.0310_M320.*`, `p5xa_D3.0325_M320.*`. Start |F| 5.68e-2
(predicted 5.65e-2, K3 1.22e6). Four calls, every one at lam 1, so the cut rule did not fire and A 2.5e-3 alone does not damp the
first step: |F| 5.68e-2, 4.75e-4, 1.17e-5, 1.50e-10, 3.93e-16 (34, 33, 36, 34 min). Delta 2.3231651839797692, M 512 series
2.323165507493 (tail est 3.23e-7): the difference is +3.2e-7, inside the 3 x tail bar. Margin +1.917e-4, min(c − x) −7.31e-4. The
state's own plan has 3036 steps against the 2103 used, and its residual on the used plan is 3.9e-16.

### D 3.030, M 320, second attempt from 3.031 (2026-12-05 12:12 UTC on)

`run_q030b.sh` (`pilot.py` as the chain runs it, `--A 2.5e-3`, the three nodes 3.031 at A 2.5e-3, 3.0325 and 3.035 at A 1.45e-3).
Predicted start 0.0152 (K3 1.215e6), measured 2.22e-2 (K3 1.78e6, ratio 1.46), margin +9.0e-5, min(c − x) −7.99e-4.

### D 3.030, M 320, the plan is not the floor (2026-12-05 13:52 to 13:56 UTC)

The stop was not a floor either: see the diagnostics below.

The second attempt (`run_q030b.sh`, files `p5x_D3.0300_M320.*`, unit `i1153p5q-d3030b-m320`, A 2.5e-3, 2103 steps) ended on reason `cut`
at call 3 (13:52:37):

| call | start \|F\| | \|dz\| | lam | end \|F\| | Delta | margin |
|---|---|---|---|---|---|---|
| 1 | 2.22e-2 | 0.445 | 1 | 6.35e-5 | 2.3132477811 | +9.20e-5 |
| 2 | 6.35e-5 | 0.373 | 1 | 2.11e-7 | 2.3132677462 | +9.185e-5 |
| 3 | 2.11e-7 | 9.4e-4 | 1 | 1.49e-7 | 2.3132677467 | +9.185e-5 |

Call 3 took a full step and cut |F| 1.4x against the 2x bar. The smallest first-Jacobian pivot is 4.5e-5 at all three calls. Delta is
5.6e-7 under the M 512 series 2.313268307356 (tail est 5.59e-7, bar 3 x tail 1.68e-6).

Test of the plan (`run_replan030b.sh`, `p5xp_D3.0300_M320.*`, `--replan --it_max 0`, no Newton call): the fail state on its own plan has
4929 tilted steps (the 2103 used; the 3.031 state's own plan was 3036) and |F| 1.4946726179797493e-7, the same 17 digits as on the 2103
steps, margin +9.185e-5. So the floor is not the plan: t5's bar (|F| at least 10x below 1.5e-7) is not met, and no further Newton call was run.

### D 3.030, M 320, diagnostics at the fail state (2026-12-05 14:01 to 14:43 UTC)

`hp/i1153/jac_diag.py` (hp rev 4692a7b8; `run_jac_diag.sh`, unit `i1153diag`, output in `diag/`) on `p5x_D3.0300_M320_fail.npz` at A 2.5e-3
(2103 steps), no Newton call. The linear-model step is the f64 Newton step from the fail state: call 3's own start state was not saved.

| lam | model \|F + lam J dz\| | actual \|F(z + lam dz)\| |
|---|---|---|
| 0.5 | 7.473e-8 | 7.473e-8 |
| 1.0 | 2.6e-19 | 1.563e-13 |
| 1.5 | 7.473e-8 | 7.473e-8 |

- The f64 step has \|dz\| 6.68e-7 and the exact-Jacobian GMRES step differs from it by 1.4e-14, so the f64 LU is accurate here. F is smooth
  and J consistent. The 1.6e-13 at lam 1 is the quadratic remainder, C = 1.56e-13 / (6.68e-7)^2 = 0.35. Call 3's step was 9.4e-4, so
  C \|dz\|^2 = 3e-7 against the 1.49e-7 seen. A fourth call would have cut \|F\| by 1e6.
- Smallest singular values of the first J (8 of them, \|F\| 1.49e-7 state): 1.39e-9, 1.40e-9, 6.06e-9, 6.09e-9, 1.35e-8, 1.35e-8, 2.73e-8,
  2.74e-8. All the mass is in the centre unknowns (p1, c0), none on nodes 5 and 6 or on Delta (component below 2.6e-10).
- Max \|F\| 1.495e-7 is in residual block 6 (segment xi 0.005 to 0.01, the mismatch at node 6), field a, theta index 12, harmonic 32 of 320.
  The valley block 7 has 3.75e-8 (a, theta 44, harmonic 59); blocks 2 to 5 have 1.9e-13 or less. min(c - x) -7.963e-4 is at xi 0.012450
  (theta 26), the margin minimum +9.185e-5 at xi 0.012971 (theta 46).
- Control at the converged 3.031 state with a 1e-7 perturbation (`diag031c_*`, `jac_diag.py --perturb 1e-7`, 5695 s under load): the
  f64 step passes its model bar of 1e-2 (actual \|F(z + dz)\| 1.6e-3 of \|F\|, model 7e-12) and the step scaled by 1.5 fails it, as it must.
  The smallest singular values of the first J, in cos/sin pairs with all the mass in the centre unknowns (p1, c0):

  | pair | 3.031 | 3.030 | ratio |
  |---|---|---|---|
  | 0 | 2.78e-8 | 1.39e-9 | 0.050 |
  | 1 | 4.61e-8 | 6.06e-9 | 0.131 |
  | 2 | 7.18e-8 | 1.35e-8 | 0.19 |
  | 3 | 1.07e-7 | 2.73e-8 | 0.255 |

  The same pairs sit in the centre unknowns at 3.031, but the smallest is 20x larger there, so the conditioning falls with D. A straight
  line through the lowest pair's two values reaches zero near D 3.0299 (two points, not a trend). Norm 19 against sigma_min 1.4e-9 gives
  cond about 1e10, so the f64 LU cuts \|F\| by about 1e-6 per call.
- Reading: the cut rule stopped a solve whose third call paid the quadratic remainder of a large step along a near-null direction
  (sigma_min 1.4e-9, centre unknowns p1 and c0), not a floor. A call from the fail state cuts \|F\| by 1e6.
- Replanning all 20 segments (`blk030p_*`, `jac_diag.py --blocks_only --replan_all`): steps 2103 -> 4929 in the valley and 361 -> 711 in
  segment 5; max \|F\| 1.4951e-7, with p in block 6 at 1.2e-8 (a unchanged at 1.50e-7).

### D 3.030, M 320, third start from the fail state (2026-12-05 14:45 UTC on)

t5 (hc, 14:44 UTC) approved a new solve from `p5x_D3.0300_M320_fail.npz`: `run_q030c.sh`, unit `i1153p5q-d3030c-m320`, tag `p5y`, A 2.5e-3,
2103 steps, the same rules (2x cut per call, margin, no larger A, 1e-28), then one replan (tag `p5yr`) and `p5_check.py 3.03`. The gate
count restarts at this state, so it is a new solve, not a waiver of the cut rule in the second attempt.

### D 3.030, M 320, converged on 2103 steps; the replan stopped (2026-12-05 14:45 to 19:42 UTC)

`run_q030c.sh` (unit `i1153p5q-d3030c-m320`, tag `p5y`, 10 threads, A 2.5e-3, 2103 steps) converged by the floor rule at call 4 (11769 s).
Every call took lam 1.

| call | max \|F\| after | \|dz\| | t_jac (s) |
|---|---|---|---|
| 0 (start, the second attempt's fail state) | 1.495e-7 | | |
| 1 | 1.563e-13 | 6.68e-7 | 5388 |
| 2 | 1.032e-19 | 7.76e-10 | 2099 |
| 3 | 3.168e-28 | 1.78e-19 | 1908 |
| 4 | 1.111e-28 | 1.07e-23 | 1970 |

Delta 2.3132677466802840158901721211689694477871114269052 (series M 512, k <= 8: 2.313268307356, tail 5.59e-7); margin +9.185e-5, min(c-x)
-7.963e-4 at the end state. The floor rule fired at call 4 (below 1e-20, cut 2.9x). Its own plan has 4922 steps against the 2103 it was
solved on.

The replan (tag `p5yr`, 4922 steps, 10 threads, the unit's second stage) started at max \|F\| 1.21e-11 (the 2103-step state on the finer
plan; margin, min(c-x) and Delta as in p5y). Call 1 took 5807 s (t_jac 5445 s, other agents' jobs on the machine): max \|F\|
9.10e-12 (a cut of 1.33x), lam 0.25, \|dz\| 1.77e-5, dDelta +3.98e-15, Delta 2.3132677466802880. The full and half steps did not
lower the 2-norm. t5 (hc, 19:41 UTC) stopped call 2, 3.5 min after it began (`i1153p5q-d3030c-m320-replan-stopped.txt`), since a step
that cuts max \|F\| by less than 10x is the floor of a run. The pilot's own floor rule needs \|F\| below 1e-20 as well and did not fire.

Result as it stands, with no relabeling and no threshold changed:

- The D 3.030 M 320 point is the p5y state, converged (floor rule) on its 2103-step plan.
- Bar 5 (own plan <= steps used) FAILS for it: 4922 > 2103. The plan error is 1.2e-11 in max \|F\| on the 4922-step plan.
- Bar 1 (converged, floor or tol) is not reached on the 4922-step plan: the replan ended at max \|F\| 9.10e-12.
- Delta moves 4.0e-15 per replan call (an estimator, not an enclosure), far below the point's sigma of about 5e-9 (t5).
- The replan's state after call 1 is `p5yr_D3.0300_M320_ckpt.npz`; the stop left no `p5yr` json or npz.

## Files

- `pilot_D3.043150_M<M>.{json,jsonl,log}`: the result, one record per state (F, Delta, profile fields, step and timings), the log.
- `pilot_D3.043150_M<M>.npz`: the converged state. `_ckpt.npz`: the last checkpoint.
- `pilot_nochart_D3.043150_M320.{json,jsonl,log}`, `_fail.npz`: the control.
- `i1153p1-*.out`, `i1153p1-*.rc`: stdout and pilot.py's exit code per unit: m320 0, m384 0, ctl 1 (pilot.py exits 1 when it does
  not converge).
- `p1_check.log`, `run_p1.sh`, `start_time.txt`, `selftest/`.
- `pilot_D<D>_M<M>.{json,jsonl,log,npz}` and `_ckpt.npz` for D 3.0430 and 3.0425: as above, one set per solve.
- `i1153p2-*.out`, `i1153p2-*.rc`: stdout and exit code per unit, all 0.
- `run_p23.sh`, `run_p23b.sh`, `start_time_p23.txt`, `p23_check.log`, `selftest_p2/`.
- `selftest_p4/`, `start_time_p4.txt`: step 1's check, its control and the start of the 30 h budget.
- `replan_D3.0425_M<M>.{json,jsonl,log,npz}`, `replan_check_M<M>.{log,rc}`, `i1153p4-m320.{out,rc}`, `i1153p4-m384.{out,rc}`: step 2.
- `replan_ctl_D3.0425_M320.{log,jsonl}`, `_ckpt.npz`, `control_partial.txt`, `i1153p4-ctl-m320.out`: the stopped control.
- `run_p4_replan.sh` (stopped before its first control ended), `run_p4b.sh` (stopped by the control), `run_p4c.sh` (step 2 at M 320,
  then step 3's D 3.03 at M 320), `p4b_stopped.txt`.
- `p5r_D3.0300_M320.{json,jsonl,log,_fail.npz}`, `i1153p5r-d3030-m320.{out,rc}`, `stopped_stored_plan/`: the jump.
- `p5s_D<D>_M<M>.*`, `p5sr_D<D>_M<M>.*`, `i1153p5s-d<D>-m<M>*.{out,rc}`, `run_p5s.sh`, `p5s_stopped_M<M>.txt`, `p5s_done_M<M>.txt`:
  the stepped solves, their replans after a plan that did not close, the chain and its end.
- `probeR_D3.0300_M320.*`: the `--it_max 0` probe of the 3.03 start on the 841-step plan.
- `p5x_D<D>_M<M>.*`, `p5xr_D<D>_M<M>.*`, `i1153p5x-d<D>-m<M>*.{out,rc}`, `run_p5x.sh`, `p5x_stopped_M<M>.txt`, `p5x_done_M<M>.txt`:
  the steps from the secant predictor, their replans, the chain and its end.
- `probeX_D3.0400_M320.*`, `probeSa_*`, `probeSb_*`, `i1153probe*.{out,rc}`: the secant start at D 3.040 (no Newton call) and the
  `--start_max` control. `secant_check*.{log,rc}`: the predictor's check and its two mutations.
- `probe_D3.0300_M320.*`, `probeA_D3.0425_M320.*`: `--it_max 0` probes (no Newton call) of the D 3.03 start and of a replan with A = 2.5e-3.
- `quad_check.py` output: `quad_check.{log,rc}`, `quad_check_Dswap.{log,rc}`, `quad_check_zswap.{log,rc}` (the parabola's check and its two
  mutations), `run_quadmut.sh`.
- `probeq_D<D>_M320.*`, `probeq_<D>.out`, `probeq_done.txt`, `run_quadprobe.sh`: the start probes of the quadratic predictor (`--it_max 0`).
- `probeq384_D3.0380_M384.*`, `probeq384_D3.038.{out,rc}`: the same probe at M 384 (start |F| 0.0687, 906 steps).
- `p5q_predictions.csv`: each step's predicted start |F| (K3 P3), written before its run, and the measured one beside it.
- `run_p5q.sh`: a step of the quadratic-predictor chain (`bash run_p5q.sh M WAITRC D START_MAX TOL Z1 Z2 Z3`), units `i1153p5q-d<D>-m<M>`
  and `i1153p5qc-d<D>-m<M>` (the chain waiting on the previous step's `.rc`).
- `feeder_trim_d303875.sh`: the cut of the D 3.03875 solve at the first state below 1e-12.
- `startonly_r<n>_*`: the secant starts at 3.0375 and 3.035 that ended on `--start_max 0.1` (no Newton call).
- `p5x_D3.0350_M320.*`, `p5xr_D3.0350_M320.*`, `p5xr_D3.0350.{out,rc}`, `p5q_done_M320_D3.035.txt`, `run_replan035.sh`: the 3.035 feeder, its
  1723-step replan, and the replan script.
- `nonfinite_r1_*`: the stopped 3.0325 attempt on the reused 1002-step plan (|F| inf). `probeRp_*`, `probeqR_*`: the replan probe and
  the 3.0325 start probe on the new plan.
- `probeA035_*`, `probeA0325_*`, `run_probeA.sh`: the A 2.5e-3 probes. `run_probe030.sh`: the D 3.030 probes at both A.
- `p5xr_D3.0325_M320.*`, `p5xa_D3.0325_M320*`, `p5xr_D3.0325.{out,rc}`, `p5xa_D3.0325.{out,rc}`: the 3.0325 replans at A 1.45e-3 and 2.5e-3.
- `probe030{a,b,c}_*`, `probe031_*`, `probe0315_*`, `run_probe031.sh`: the 3.030, 3.031 and 3.0315 start probes.
- `run_q030.sh`, `cut1_*`: the first 3.030 attempt and its files (checkpoint `cut1_p5x_D3.0300_M320_ckpt.npz`). `run_q031.sh`: the 3.031 feeder.
- `run_q030b.sh`, `p5x_D3.0300_M320.*` (checkpoint and fail state of the second 3.030 attempt, cut at call 3), `run_replan030b.sh`, `p5xp_D3.0300_M320.*`: its replan onto 4929 steps with no Newton call (|F| unchanged).
- `run_jac_diag.sh`, `i1153diag030.{out,rc}`, `i1153diag031c.{out,rc}`, `diag/`: the Jacobian diagnostics at the 3.030 fail state (`diag030_*`), the same on the 3.031 state with a 1e-7 perturbation as the control (`diag031c_*`), and the F-by-block runs (`blk030_*`, `blk030p_*`, the latter with every segment replanned).
- `run_q030c.sh`, `p5y_D3.0300_M320.*`, `p5yr_D3.0300_M320.*`, `i1153p5q-d3030c-m320*.{out,rc}`: the third 3.030 solve (from the second attempt's fail state) and its replan.
- `i1153p5q-d3030c-m320-replan-stopped.txt`: the stop note of the replan (t5's order, 19:41:58 UTC) with the max |F| and Delta it reached.
- `floor_cut_check.out`: `hp/i1153/floor_cut_check.py` (pilot.py's `--floor_cut` rule, wip/i1153-renode eb7bbb73) on planted and recorded |F| histories, with its two failing mutations, and the rule's resume test on the stopped p5yr checkpoint (floor_cut at 1.33x, rc 1).
