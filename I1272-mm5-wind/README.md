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
