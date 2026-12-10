# Result: D 3.35 at M 320 from dh170's M 256 state, stopped by the 10x rule (2026-12-10 23:41 UTC)
Run 23:17-23:41 UTC (tools/n_point.sh, log logs/D3.35_M320.log, wall 1399 s, peak RSS 1.91 GB; no points row). Start |F| 3.0e-8, 929 steps.
| Call | lam | |F| after | dDelta | t |
|---|---|---|---|---|
| 1 | 0.125 | 3.0e-8 -> | -4.81e-12 | 683 s |
| 2 | 0.5 | 2.64e-8 | -1.45e-11 | 705 s |
Stop rule: |F| 3.00e-8 -> 2.64e-8, a cut under 10x above 1e-25. My prediction: stall risk 25%, 2-4 pass-1 calls of about 600 s: the stall came (calls 680-705 s).
block_content.py of the ckpt (desk/block_content_D3.35_M320_ckpt.txt/.jsonl, state inputs/lift1231o_p1_D3.3500_M320_ckpt_stopped.npz): max |F| 3.5e-8 sits in block 15 (node 14 x 0.9 -> horizon series), field a, peak harmonic 96; tail_c 3.4e-8 and tail_h 3.4e-8; blocks 5-14 at 1.4e-16 to 2.4e-16; block 0 (centre) 1.5e-8 in p, m (harmonic 143), blocks 1-4 2e-11 to 2e-13. Same pattern as D 3.175 M 320 before its node 0.95 (I1231-macm3f): the horizon block, last node 0.9, lam 0.125 in call 1.
Proposed cure (the macm3f recipe): add a node at 0.95 (nodes 0.0025 .. 0.9, 0.95), start from the M 256 state with renode, ks 250 -> 600 only if the horizon tail still stands after the node. Not run: the machine runs item 4 (D 3.06875 M 512 pass 2) since 23:41 UTC.
