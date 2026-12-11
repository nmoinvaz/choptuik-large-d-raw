# Start diagnosis of the stopped D 3.6 M 256 lift (desk, no Newton, 2 threads), 2026-12-11 23:20 UTC

`tools/start_diag.py LABEL STATE M_NEW` (hpkernel's resample_z, make_solver, plan, residual; main b9993291 kernel), output in
`desk/start_diag_*.txt`: per-block max|F| of the converged lower-M state on its stored plan, of the resampled start on its own
plan (the one `lift` uses), and of the start on the lower-M plan; the round trip lower M -> new M -> lower M per z block.
Controls: D 3.6 M 160 -> 192 (the lift of the same row that worked: lam 1, cut 7.6e3) and D 3.1125 M 384 -> 512 (lam 1, cut 7.8e4).
Block b of F: 0 centre series at node 0, b = 1..K-1 the Taylor step node b-1 -> b, K horizon series; plus the phase row.

## 1. Where the start residual sits (max|F| of the M_new start)

| block | D 3.6 M 256 (stopped) | D 3.25 M 384 (f64 floor) | D 3.6 M 192 (control, worked) | D 3.1125 M 512 (control, worked) |
|---|---|---|---|---|
| 0 centre | **2.31e-09** | 4.86e-12 | 1.66e-09 | 9.19e-11 |
| 1 | 6.79e-11 | 7.45e-12 | 2.57e-09 | 1.86e-10 |
| 2 | 4.74e-11 | 9.79e-12 | 2.11e-09 | 2.07e-10 |
| 3 | 9.31e-12 | 9.10e-12 | 7.07e-10 | 3.59e-10 |
| 4 | 9.86e-15 | 1.89e-12 | 8.45e-13 | 7.60e-10 |
| 5 | 4.68e-16 | 3.16e-15 | 3.22e-14 | 6.22e-10 |
| 6..K-1 | 3e-16 | 3e-16 .. 6e-16 | 9e-15 .. 4e-16 | 2.7e-11 (6), then 3e-14 (7), 2e-15 (8), 1e-15 .. 7e-16 |
| horizon | 3.44e-16 | 3.89e-16 | 4.29e-16 | 7.60e-16 |
| phase row | 8.93e-15 | 7.85e-14 | 1.11e-14 | 2.07e-13 |
| max | 2.31e-09 | 9.79e-12 | 2.57e-09 | 7.60e-10 |
| the converged lower-M state | 2.7e-27 | 9.6e-29 | 6.6e-29 | 6.3e-29 |

Every start has its residual in the innermost blocks (centre, the first 3-6 steps) and 1e-15 .. 1e-16 elsewhere. The stopped D 3.6
start differs from its working control in shape only: its centre block is 34x its block 1, where the control's block 1 is 1.5x the
centre. D 3.25's start is flat across blocks 0-3 like the controls, and 100x smaller than the controls'.

## 2. Resample round trip (lower M -> new M -> lower M, max|dz| over all z entries)

| start | max\|dz\| | worst block | max\|z\| of that block |
|---|---|---|---|
| D 3.6 M 192 -> 256 -> 192 | 3.55e-15 | p1 (block 0) | 29 |
| D 3.25 M 320 -> 384 -> 320 | 1.42e-14 | p1 | 102 |
| D 3.6 M 160 -> 192 -> 160 | 3.55e-15 | p1 | 29 |
| D 3.1125 M 384 -> 512 -> 384 | 2.84e-14 | p1 | 270 |

Every other block is at 1e-16 or below (a, c, m, p of the nodes: 1.4e-17 .. 2.2e-16); Delta is exact. Relative to the block's size
the error is 1.2e-16 .. 1.0e-16: rounding of the f64 values. A resample error of 1e-7 in one block is excluded.

## 3. Plans

| | D 3.6 M 192 -> 256 | D 3.25 M 320 -> 384 | D 3.6 M 160 -> 192 (control) |
|---|---|---|---|
| K nodes, node 0 .. last | 14, 0.005 .. 0.9 | 16, 0.00125 .. 0.9 | 13, 0.005 .. 0.8 |
| kt, kc, ks (lower M = new M) | 36, 100, 600 | 36, 100, 250 | 36, 100, 250 |
| L lower M / new M | 11521 / 15361 | 21761 / 26113 | 8961 / 10753 |
| steps of the lower M's stored plan / new M's plan from the start | 252 / 740 | 696 / 1138 | 280 / 505 |
| segments per block min / max (new M) | 8 / 142 | 6 / 317 | 7 / 119 |

Nothing differs between the lower and the new M but M: nodes, kt, kc and ks are the start's own, and the plan is recomputed (1e-30,
hmax 0.05). The lower-M plan cannot be used at the new M (|F| NaN from block 3: Taylor steps overflow), so that is not a comparison.
The stopped D 3.6 start differs from the control that worked (160 -> 192) in two settings, set by the 160 -> 192 lift itself: node
0.9 added (K 14, not 13) and ks 600 (not 250).

## Reading
1. The resample is exact to rounding (2) and the plans carry the start's own settings (3): neither explains the |dz| of 7.5e-7.
2. The start residual (1) does not separate a lift that stops from one that works: the worked control has |F| 2.6e-9 in blocks 1-2, the
   stopped D 3.6 start 2.3e-9 in block 0. A Newton step from 2e-9 with |dz| 3e-7 and lam 0.5 says the f64 Jacobian's step is poor in
   a few directions, not that the start is outside a basin of size 1e-7 in |F|.
3. Open, and not answerable without a Newton or Jacobian run: the f64 step against the exact jvp (J dz + F, as the k11 check) at
   the M 256 start, and sigma_1 of the f64 Jacobian at M 192 against 256 (k12 found sigma_1 falls smoothly by 2.9 from M 384 to 512
   at D 3.04315; the same at M 192 -> 256 would be a factor 1.3 by that law, nowhere near a failure).
   Common to both stops: D 3.6 M 256 and D 3.25 M 384 stop at the f64 Jacobian step on starts from plans with node 0.9, K >= 14;
   the lifts that worked at larger M (D 3.1125 M 512) have K 19 with nodes to 0.95 and ks 250. Not shown to be the cause.
