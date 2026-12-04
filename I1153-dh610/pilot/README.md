# I1153-dh610/pilot: tilted-chart Newton solves at D 3.04315 (M 320, M 384) and the nochart control, pilot step P1 of #1153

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

## Files

- `pilot_D3.043150_M<M>.{json,jsonl,log}`: the result, one record per state (F, Delta, profile fields, step and timings), the log.
- `pilot_D3.043150_M<M>.npz`: the converged state. `_ckpt.npz`: the last checkpoint.
- `pilot_nochart_D3.043150_M320.{json,jsonl,log}`, `_fail.npz`: the control.
- `i1153p1-*.out`, `i1153p1-*.rc`: stdout and pilot.py's exit code per unit: m320 0, m384 0, ctl 1 (pilot.py exits 1 when it does
  not converge).
- `p1_check.log`, `run_p1.sh`, `start_time.txt`, `selftest/`.
