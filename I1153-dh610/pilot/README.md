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
