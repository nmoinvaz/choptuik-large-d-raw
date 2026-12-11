# fail_tails at the D 3.25 M 384 and D 3.6 M 256 starts, one fixed state at several kc (residual evaluations only, 2 threads)

States: `states/start_D3.25_M384.npz` (M 320 input resampled and planned by `tools/make_start.py`, 1138 steps; the lift
kept no checkpoint at D 3.25) and `states/lift1231_p1_D3.6000_M256_ckpt.npz` (the start, 740 steps). Output
`tails.jsonl`, log `desk/fail_tails.log`, block tables `desk/block_table.txt`. max|F| is the largest entry (the lift logs
the 2-norm).

| state | kc | max F | block of max | tail_c | tail_h | ratio_c | reading |
|---|---|---|---|---|---|---|---|
| D 3.25 M 384 | 100 | 9.8e-12 | 2 of 16 | 1.7e-17 | 4.2e-19 | 0.765 | other |
| D 3.25 M 384 | 150 | 9.8e-12 | 2 | 4.1e-24 | 4.2e-19 | 0.735 | other |
| D 3.25 M 384 | 200 | 9.8e-12 | 2 | 5.3e-32 | 4.2e-19 | 0.698 | other |
| D 3.25 M 384 | 300 | 9.8e-12 | 2 | 1.1e-47 | 4.2e-19 | 0.717 | other |
| D 3.6 M 256 | 100 | 7.7e-10 | 0 of 14 | 2.4e-9 | 9.9e-65 | 0.893 | centre |
| D 3.6 M 256 | 150 | 5.2e-10 | 0 | 2.3e-13 | 9.9e-65 | 0.831 | other |
| D 3.6 M 256 | 200 | 5.2e-10 | 0 | 1.4e-16 | 9.9e-65 | 0.859 | other |
| D 3.6 M 256 | 300 | 5.2e-10 | 0 | 7.5e-25 | 9.9e-65 | 0.830 | other |

Per block (max |F|, kc 100; kc 300 differs only in D 3.6 block 0, 5.16e-10):

| block | 0 | 1 | 2 | 3 | 4 | 5 | 6..K-1 | K (horizon) | phase |
|---|---|---|---|---|---|---|---|---|---|
| D 3.25 M 384 | 4.9e-12 | 7.5e-12 | 9.8e-12 | 9.1e-12 | 1.9e-12 | 3.2e-15 | 3e-16..6e-16 | 3.9e-16 | 7.9e-14 |
| D 3.6 M 256 | 7.7e-10 | 1.7e-11 | 1.2e-11 | 2.3e-12 | 2.5e-15 | 1.2e-16 | 7e-17..9e-17 | 8.6e-17 | 2.2e-15 |

Reading (measured, per the fixed rule):

- D 3.25: max|F| does not move with kc (9.8e-12 at 100, 150, 200, 300) and the centre tail at kc 100 (1.7e-17) is already
  far below it. The residual sits flat in blocks 0-4 (x0.5..1), blocks 5 and beyond are at the 1e-16 floor. Not the centre
  series, not the horizon tail (4.2e-19).
- D 3.6: kc 100 to 150 cuts max|F| 7.7e-10 to 5.2e-10 (1.5x) and then nothing, to kc 300, while the tail falls from 2.3e-13 to
  7.5e-25. The centre tail at kc 100 (2.4e-9, ratio 0.893) was above max|F|, so about a third of block 0 is series truncation.
  The remaining 5.2e-10 in block 0 is not. Blocks 1-3 are 1.7e-11..2.3e-12, 30x to 220x below block 0.
- So the floor is not the centre series at either row. Nothing else has been run on these lanes.
