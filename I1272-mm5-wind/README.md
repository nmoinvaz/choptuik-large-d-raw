# I1272-mm5-wind: winding count of the tuned M = 7 outer residual r1 on (A, w/w_inf) grids near the second zero, with the known-zero control

Machine: Mac mini M5 Pro (macmini-m5-pro, mm5), macOS, 18 cores, 48 GB; at most 8 processes under `nice -n 10`.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1272
Code: branch `wip/i1272-wind` of choptuik-large-d, `solver/proof/m7_wind.py` (commits named below), on
`m7_zero_mp.py`'s evaluation (`certify_M.numerics_point`: Taylor order 30, 256 bits, local tolerance 1e-32; Newton
steps at 768 bits). Python 3.14.10, python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, numpy 2.5.4 (uv venv, no gmpy2).

## Files

- `seeds/step8_zero.json`: `I1272-mac-mp/m7/nest/zero.json` at 2655280d3 (step 8's record), the real grid's seed.
- `pilot/`: the two pilot tunings, one point each, timed before the rules were fixed (code cd10615f, before the r1
  agreement clause): `ctl_i1_j1` at (2.7170, 0.9990) from the stored M = 7 first zero
  (`solver/proof/data/M7_zero_mp.json`), 3 evaluations, 536 s, |r1| 3.02e-19; `real_i1_j2` at (3.6605, 1.1020) from
  step 8's it 8, 4 evaluations, 815 s, |r1| 1.26e-20. The real file is named for a 4 x 4 layout considered first; in
  the 5 x 5 real grid that point is (1,3). Both seed their grids.
- `m5check/`: `m7_wind.py read` on the stored M = 5 grids of `I1272-mac/m5/` (converted by `convert.py`), before any
  M = 7 grid ran: it gives the stored bilinear zeros of gctl (2.718429, 0.999154), gctl20 and gz2f (3.661721,
  1.102855), UNDECIDED for the radius 0.13 control gctl13 (phase step 174 deg, five winding cells), and NONE for the
  offset mutation of gctl and gz2f (`read_m5_check.txt`).

## Rules, fixed before the grids ran

Posted on #1272 at 07:01 UTC (https://github.com/nmoinvaz/choptuik-large-d/issues/1272#issuecomment-7882285746),
code 121a7600, amended at 07:24 UTC (comment 7882572140: the tuning schedule and the start; the bars
unchanged). In short:

- r1 = g_o + Dg_oH s_H at a point whose H step is at most 1e-14 and whose r1 agrees with the previous evaluation's to
  1e-3 relative; at most 10 evaluations, one retry from another neighbour. System rho = xi1 = 0.12.
- Real grid: A 3.6555 + 0.005 i, w/w_inf 1.0945 + 0.0025 j, i, j = 0..4, seed (1,3) from `pilot/real_i1_j2.json`.
  Control grid: A 2.7120 + 0.005 i, w/w_inf 0.9965 + 0.0025 j, i, j = 0..3, seed (1,1) from `pilot/ctl_i1_j1.json`.
- Control: ONE, bilinear zero within one cell of (2.7192377, 1.0000256); `--mutate=offset` gives NONE.
- Noise: re-solve at 320 bits, Taylor tolerance 1e-36, from another neighbour's record, at control (1,1) and real
  (1,3), (3,2) (plus the smallest-|r1| corner of each real winding cell); |dr1| at most 1e-3 of the smallest change to
  a 4-neighbour and of |r1|.
- Resolution: every phase step between neighbours at most 160 deg. Branch: tuned harmonics within 1e-4 of the
  predicted start.
- Verdict: ONE (|box| 1, one winding cell), NONE (box 0, no winding cell), else UNDECIDED.
- Cap: 3 h of mm5 wall time from 06:45 UTC, moved to 10:30 UTC at 07:40 (the 07:24 rerun), final.

## Runs

- `superseded_121a7600/`: the first start of both grids, 07:01-07:23 UTC, stopped and not counted. On 121a7600 the
  tuning at control point (0,2) took a plain H step of 7.8e-7 while the rows from harmonic 5 up had a residual of
  7.0e-4, and the next H step was 5.6e-6 (step 5's failure). 9a64d083 takes an H5 step whenever it is above 1e-3 of
  the H step, 3333a587 adds the second-order start along the grid line (speed only), and ca86f641 lets the drivers
  read their process count from `real.procs` and `ctl.procs`. The grids that ran there had points on two codes
  (121a7600 and 9a64d083), so both were rerun from scratch (amendment, #1272 comment 7882572140).
- `ctl_grid.*`, `ctl_pts/`, `real_grid.*`, `real_pts/`: the counted grids, all on ca86f641, started 07:24 UTC.
  `real.procs` and `ctl.procs` hold the last process counts.
- `ctl_noise_i1_j1.*`, `real_noise_i1_j3.*`, `real_noise_i3_j2.*`, `real_noise_i3_j1.*`: the registered noise
  re-solves (320 bits, Taylor tolerance 1e-36), from (2,1), (2,3), (4,2) and (4,1). (3,1) is the smallest-|r1| corner
  of the winding cell (2,1).
- `ctl_read.txt`, `real_read.txt`: `m7_wind.py read` on the finished grids, and with `--mutate=offset`.
- `ctl_noise.txt`, `real_noise.txt`: `m7_wind.py noise` on the re-solves, and with `--mutate=noise`.
- `noise_selftest_pilot.txt`: the noise mode with the control pilot as a second path to (1,1), and its mutation.
- `opt/`: optional runs outside the registered bars, on 694edba1 (`--num_rate`, the integrator's rate limit) in a
  separate checkout. Control (1,1) and real (1,3) were re-solved from their own grid records with the rate limit
  halved (`--num_rate=1.0`), at the grid's precision and tolerance. That doubles the steps: [442, 344] against
  [221, 172], and [482, 393] against [242, 197]. r1 is equal in all 25 stored digits at both points
  (`opt/rate_compare.txt`).

## Results

Verdict: **ONE**. The M = 7 truncation has one isolated zero in the real box. Its bilinear location is
(A, w/w_inf) = (3.6685821, 1.0976853). Status: numerical evidence.

The grids finished at 08:57 UTC (control: 16 of 16 points, 59 evaluations) and 09:40 UTC (real: 25 of 25, 148
evaluations, at most 9 at a point). The noise re-solves finished by 10:16 UTC, inside the 10:30 cap. The reads ran
on a3d8467a, which changes only how `read` labels a box with missing corners; its output on the M = 5 grids is
byte-identical.

| check | bar | control | real |
|---|---|---|---|
| box winding | ±1 or 0 | +1 | +1 |
| winding cells | 1 or 0 | 1: (1,1) | 1: (2,1), A 3.6655–3.6705, w 1.0970–1.0995 |
| bilinear zero | control: within one cell of the stored zero | (2.7192813, 1.0000008), 0.01 and 0.01 cells off | (3.6685821, 1.0976853) |
| `--mutate=offset` | NONE | NONE | NONE |
| largest phase step | 160 deg | 120.5 deg | 139.0 deg, (2,1)–(3,1) |
| largest harmonic move | 1e-4 | 6.06e-6 | 6.82e-6 |
| noise, \|dr1\| / smallest cell change | 1e-3 | (1,1): 0 | (1,3): 1.10e-14; (3,2): 2.59e-14; (3,1): 0 |
| noise, \|dr1\| / \|r1\| | 1e-3 | (1,1): 0 | (1,3): 3.74e-15; (3,2): 2.72e-14; (3,1): 0 |
| `--mutate=noise` | FAIL | FAIL | FAIL |

A noise ratio of 0 means the re-solve's r1 equals the grid's in float64.

r1 on the real grid, as |r1|, its phase, and the number of evaluations (rows w/w_inf, columns A):

| w/w_inf \ A | 3.6555 | 3.6605 | 3.6655 | 3.6705 | 3.6755 |
|---|---|---|---|---|---|
| 1.1045 | 2.15e-20 ∠+75° (7) | 1.59e-20 ∠+63° (9) | 1.20e-20 ∠+42° (4) | 1.10e-20 ∠+12° (4) | 1.32e-20 ∠-14° (5) |
| 1.1020 | 1.86e-20 ∠+85° (9) | 1.26e-20 ∠+75° (2) | 7.94e-21 ∠+51° (8) | 7.07e-21 ∠+4° (7) | 1.05e-20 ∠-28° (7) |
| 1.0995 | 1.68e-20 ∠+98° (6) | 1.04e-20 ∠+94° (9) | 4.64e-21 ∠+74° (7) | 3.61e-21 ∠-18° (5) | 8.58e-21 ∠-48° (5) |
| 1.0970 | 1.63e-20 ∠+113° (4) | 9.89e-21 ∠+117° (4) | 3.83e-21 ∠+128° (5) | 2.50e-21 ∠-93° (6) | 8.00e-21 ∠-73° (5) |
| 1.0945 | 1.69e-20 ∠+127° (6) | 1.10e-20 ∠+137° (7) | 6.18e-21 ∠+163° (6) | 5.10e-21 ∠-134° (5) | 8.81e-21 ∠-97° (6) |

The zero lies in the same cell as step 8's low point (3.66824, 1.09881): 0.07 cells off in A and 0.45 cells in w.
It is 1.33 cells in A and 2.12 cells in w from the M = 5 zero. The move from M = 5 to M = 7 is (+6.7e-3, −5.3e-3)
here, against (+6.6e-4, +8.0e-4) for the first zero. Near the real zero |r1| is 100 to 150 times smaller than near
the control zero, on cells of the same size (smallest value 2.5e-21 against 3.0e-19, boundary minimum 5.1e-21
against 7.8e-19).

The noise check varies the precision and the start, not the integration steps. The rate limit sets the steps, so
they were the same at 320 bits. The optional runs in `opt/` double the steps at one control and one real point, and
r1 is unchanged in all 25 stored digits. So the discretization error there is below the last stored digit (1e-44
at real (1,3)), far below the smallest |r1| on the real box boundary, 5.1e-21. An error that small cannot change
the winding (Rouché). It was measured at two points, not at all of them. The path (rho = xi1 = 0.12, the start
series) was not varied.

