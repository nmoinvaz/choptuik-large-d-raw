# Result: node at x0/2 on dh370b's pass-1 M 512 state, D 3.06875 (no solve; 2026-12-10 17:27 UTC)
Predictions are in predict_node_half_M512.md. Build: tools/node_half.py (series at x0/2 in 200-bit mpmath, rounded to hi + lo), residual and content by tools/block_content.py, kernel of 213ce8e13 (venv-macm3-i1236). Output: desk/test_node_half_M512.txt, desk/test_block_content.jsonl, test/nh_*.npz.

| State | max |F| | new block 0 (x 0..x0/2) | block 1 (x0/2 -> x0) p / m | blocks 2-21 |
|---|---|---|---|---|
| dh370b pass-1 state (20 nodes) | 2.0955e-26 | old block 0 (x 0..x0): p 1.8737e-26, m 2.0955e-26 | | 8.7e-32 .. 1.2e-29 |
| + node x0/2, 5 steps | 2.0955e-26 | 1.3e-33 | 1.873655e-26 / 2.095529e-26 | unchanged |
| + node x0/2, 10 steps | 2.0955e-26 | 1.3e-33 | 1.873655e-26 / 2.095529e-26 | unchanged |
| + node x0/2, 20 steps | 2.0955e-26 | 1.3e-33 | 1.873654e-26 / 2.095530e-26 | unchanged |
| control: value summed at 1.0001 x x0/2 | 1.39e-05 | 7.0e-06 | 1.4e-05 | unchanged |

Reading: the new block 0 is 1.3e-33 (as predicted, by construction). The 2.1e-26 moves intact into the integration block: the same p and m values to six digits (1.87365e-26, 2.09553e-26), the same peak harmonics (p 145, m 31), and it does not depend on the step count (5, 10, 20), so it is not the integration. The control fires (1.4e-5).
So the residual is a mismatch between the stored node 0 (x0 = 0.000313) and the exact series carried to x0 (series at x0/2 integrated, or the series at x0 itself): the p and m values of node 0 are 2.1e-26 off. It is a property of the solved state (Newton's last step took 6.65e-21 -> 2.10e-26 and pass 2's step could not reduce it), not of the series' evaluation, its truncation (tail_c 7.8e-43, 2.5e-72 at x0/2) or the node layout. Case (ii) of the prediction (45%) happened; case (i) (55%) did not.
Rule (t5): the max |F| did not fall, so the 8 h lift with this node is NOT run.
