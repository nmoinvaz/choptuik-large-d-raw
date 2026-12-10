# Is the D 5.0 M 128 stall a floor set by the truncated series? (t5, 10:48 UTC 10 Dec); desk work, written before looking at any number

## Readings (t5's, before looking)
- Supports the hypothesis (a floor from kc 80 or ks 200): tail_c or tail_h at 1e-12 or above at M 128, or max |F| in the first block (the centre) or the last (the horizon, or the last row).
- Rules it out: tails far below 1e-11 and max |F| in an interior block.
- Mixed (tails below 1e-12 but max |F| at an end, or tails at 1e-12 but max |F| interior): reported as mixed, no conclusion.

## Predictions (mine)
- tail_c, tail_h, sens exist in a points record only for a solve that ended; the stopped new run wrote none, the old run (failed at 14 calls) wrote one. I will read the old run's record as "the stalled M 128 record" and say so.
- Tails at M 128 below 1e-12: 60%; at or above 1e-12 (supports): 30%; not available: 10%.
- max |F| in the first or last block: 40%; interior: 60%.
- Hypothesis (a series floor) true: 30%.

## Result (10:49:33 to 10:50:03 UTC; desk/floor_series.py, output desk/floor_series_M128_call13.txt; venv-1231c, ecad16f9a)
There is no tail or sens in any record of the stalled M 128 run: a lift record that did not converge carries none (lowD_dd.py, the not-converged branch), and the old run's one points record (old1210/out/lift_D5.0_points.jsonl) has F only. So they are computed at the call-13 checkpoint (states/lift1231_p1_D5.0000_M128_ckpt.npz, sha256 9e9fff39dfde...) with the lift's own `lowD_dd.tails` and `lowD_dd.sensitivity` (sens from one f64-Jacobian LU at that state, `newton_mixed`, 28 s). The M 96 numbers are the dh170b records (I1231-dh170b/out/lift_D5.0_points.jsonl).

| | tail_c | tail_h | sens_max | max \|F\| |
|---|---|---|---|---|
| M 96, converged, pass 1 (|F| 1.4e-18) | 1.5e-55 | 1.9e-39 | 5.03 | 1.4e-18 |
| M 96, converged, final (|F| 1.1e-30) | 1.2e-70 | 1.5e-46 | 5.02 | 1.1e-30 |
| M 128, call-13 checkpoint (stalled) | 4.6e-36 | 3.7e-11 | 328 | 1.14e-11 |
sens at M 128, per entry: 0.23, 0.29, 0.49, 0.64, 1.19, 2.08, 4.74, 13.6, 29.2, 127, 328, 328 (M 96: 0.0014 ... 5.03, 5.03; the last two entries are the largest in both).

Residual by block at the call-13 checkpoint (L 6145 = 12 blocks of 4M = 512 rows + 1 last row; nodes 0.01 ... 0.7, kc 80, ks 200; the checkpoint meta has segs):

| block | max \|F\| | | block | max \|F\| |
|---|---|---|---|---|
| 0 (centre) | 6.3e-21 | | 6 | 2.6e-22 |
| 1 | 3.5e-21 | | 7 | 2.7e-22 |
| 2 | 5.7e-21 | | 8 | 2.2e-22 |
| 3 | 5.1e-21 | | 9 | 1.6e-22 |
| 4 | 1.7e-21 | | 10 | 1.5e-22 |
| 5 | 4.5e-22 | | **11 (last, horizon)** | **1.13e-11** |
last row 4.8e-24. Max |F| 1.135e-11 is at index 5931: block 11, row 299 (component 2 of 4, harmonic 43). Every other block is at 1e-20 or below, ten orders under block 11.

## Reading against the readings written above
- tail_h 3.7e-11 at M 128 is above 1e-12 (M 96: 1.9e-39 at pass 1, 1.5e-46 at the end, 28 to 35 orders lower) and equals the stall level of |F|: supports.
- max |F| sits in the last block, with all else 1e-20 or below: supports.
- tail_c 4.6e-36 and the centre block 6e-21: the centre series is not the floor.
- Both of t5's criteria for the hypothesis hold, for the horizon series (ks 200), not the centre (kc 80). This is a measurement at the stalled state, not a test: it does not show that a larger ks removes the stall (that is a run, not asked here).
- sens_max is 328 against 5 at M 96 (65x).
- My predictions: tails below 1e-12 (60%): no; at or above (30%): yes (tail_h); max |F| first or last block (40%): yes (last); hypothesis true (30%): the numbers support it.
