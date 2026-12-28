
## `stopped/`: state of the box run when it was stopped (2026-12-28, 18:14 UTC)

The run over D 100 to 175 (e in [1/173, 1/98], 41 nodes, M 37, J 90) was stopped before its end and is not planned to go on.

- `dh610/refine/out`, `dh370/refine/out`: refined states of 22 nodes: 0 1 2 5 6 9 10 13 14 20 29 to 40. Of node 40 there are two; the bounds use the one beside them.
- `dh610/defect/node*`, `dh370/node*`: defect bounds (`defect.json`) of 8 nodes: 0 1 2 5 20 36 39 40; node 40 on both machines, equal. Node 35 was cut off.
- Not done: refining 3 4 7 8 11 12 15 to 19 21 to 28, the bounds of the other 33 nodes, the closing.
- To go on: the closing of the code at wip/i89-far-box (f31384889) understates the box's tail (branch wip/i89-boxrev3, proof/A_far_box_review3.md, section 7).
  Store the centers in double-double, refine again from these states, make that section's changes, run `far_box_review3.py tau` on all 41 nodes first.
