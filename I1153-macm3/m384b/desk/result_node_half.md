# #1153 node-halving remedy: result (predictions and rules: predict_node_half.md, pushed 34127cbe7 before the run)

Machine macm3, desk work, no solve. Scripts: node_half_ab.py (a, b), node_half_build.py + nh_build_all.sh (seeds), nh_resid_all.sh
(jac_diag.py --blocks_only, residual only), node_half_c.py (tables). Outputs: node_half_ab.out/.json, nh/res*.

## (a), (b): M 320 states' centre series, kc = 100, t = x0/sigma = 1.2861 at every D (state nodes[0] is the same)
tail = max over field, theta of |term 100| / |sum|. ratio = envelope of |term| over orders 91-100 against 81-90, tenth root, at the tail's
(field, theta). "max over points" is the largest such ratio over all (field, theta) (an envelope estimate; terms oscillate).

| D | tail at x0 | at (field, theta) | ratio at x0 | max over points | tail at x0/2 | ratio at x0/2 | max over points | half/x0 |
|---|---|---|---|---|---|---|---|---|
| 3.028 | 6.2e-32 | a, 4 | 0.633 | 0.723 | 4.9e-62 | 0.316 | 0.401 | 0.500 |
| 3.024 | 1.9e-26 | a, 318 | 0.681 | 0.789 | 1.5e-56 | 0.341 | 0.450 | 0.500 |
| 3.020 | 1.4e-17 | a, 12 | 0.754 | 0.928 | 1.1e-47 | 0.377 | 0.525 | 0.500 |
| 3.018 | 6.7e-13 | a, 17 | 0.799 | 0.931 | 5.3e-43 | 0.400 | 0.498 | 0.500 |
| 3.017 | 1.6e-11 | a, 23 | 0.808 | 0.999 | 1.5e-41 | 0.402 | 0.632 | 0.497 |
| 3.016 | 3.8e-08 | a, 14 | 0.852 | 1.009 | 3.0e-38 | 0.426 | 0.606 | 0.500 |
| 3.0155 | 6.1e-08 | a, 18 | 0.859 | 1.009 | 4.8e-38 | 0.430 | 0.592 | 0.500 |

Controls: C-a (Horner at t minus stored node 0) 2.2e-16 at worst, PASS; C-b planted series, ratio 0.75652941 = t/rho, a rho x 2 mutation
differs, PASS; C-c (Horner at t/2 against 40-digit mpmath sum) 1.7e-17 at worst, PASS.

Scoring:
- (a) prediction met: tail 6e-32 at 3.028, rising monotonically as D falls (the 3.018 -> 3.0155 rise is 8 orders); ratio at 3.0155 0.859 > 0.8.
  The M 320 states carry a truncation of 6e-8 (field a, theta 18 of the M 320 grid) at 3.0155 and 3.8e-8 at 3.016, in the stored solutions.
  The 1e-20 rule of notes/LOW_D.md (halve the first node when the tail passes it) first fires between 3.024 (1.9e-26) and 3.020 (1.4e-17).
- (b) tail below 1e-20 at every D: met (worst 3e-38). Ratio halves at every D: met, but it is an identity of the argmax ratio (term k scales as 2^-k),
  not a test; the substantive result is the tail. Reject rule (ratio at x0/2 above 0.6 at 3.0155): the ratio at the tail's point is 0.430, and the
  largest over all points is 0.592, under 0.6 by 0.008. At 3.017 the largest over points is 0.632 (not in the rule's scope). Not rejected.

## (c) the M 384 seed with a node at x0/2 = 0.0000785
Node 0's values: the seed's own centre series, scaled coefficients, Horner at x0/2 / sigma, hi part, lo = 0. The other 20 nodes and the plan
are the seed's; the new segment [x0/2, x0] has 5 equal Taylor steps in x (the stored plan has 5 for [x0, 2 x0]; planning all 20 segments at M 384
took over ten minutes). Residual blocks by jac_diag.py --blocks_only. Block 0 = series at x0/2 minus node 0; block 1 = Taylor step x0/2 -> x0 minus
old node 0; block 2 = the old block 1.

| D | original block 0 max (idx 18) | new block 0 | new block 1 max (theta) | new block 1 at idx 18 | block 2 at idx 18 | total |F| original -> new |
|---|---|---|---|---|---|---|
| 3.028 | 1.2e-05 (9.1e-08) | 1.1e-16 | 1.2e-05 (231) | 9.1e-08 | 9.4e-08 | 1.25e-04 -> 1.25e-04 |
| 3.016 | 2.6e+00 (2.6e+00) | 1.1e-16 | 1.8e-04 (237) | 3.0e-07 | 1.4e-06 | 2.6e+00 -> 1.3e-03 |
| 3.0155 | 2.1e+02 (2.1e+02) | 1.1e-16 | 2.0e-04 (237) | 5.0e-07 | 9.9e-07 | 2.1e+02 -> 1.5e-03 |

Controls:
- 3.028: new block 1 equals the original block 0 to 1.1e-16 (the added node reproduces the series sum where the series converges). PASS.
- Mutation (values from the series at 1.01 x0/2, node still at x0/2): 3.0155 block 1 idx 18 2.6e-04, max 2.4e-03, block 0 1.2e-03. The check fires: PASS.
- 10 steps instead of 5 in the new segment: identical to the printed digits (block 1 idx 18 5.0e-07). The step count is not the floor.
- Block 2 and every later block are the original's to the printed digits (4.2e-04 max at 3.0155).

Scoring against the order:
- The idx-18 residual falls from 2.1e+02 to 5.0e-07 at 3.0155 (3.0e-07 at 3.016), nine orders. The largest residual in the centre blocks falls from 2.1e+02 to 2.0e-04.
- Prediction "3.028's level, 1e-9 or below": NOT met. 3.028's own level in these tables is 9.1e-08 at idx 18 (the order's 1e-9 does not match the
  measurement), and the new seeds are 3.3 (3.016) and 5.5 (3.0155) times that. The reject rule (above 1e-6) does not fire: 5.0e-07 is under it by a factor 2.
- At 3.0155 and 3.016 block 1's largest entries sit at theta 237 (a, c), not at idx 18, at 2.0e-04 and 1.8e-04, 16 and 15 times 3.028's 1.2e-05 (theta 231).
  The seed's high-theta content (the aliasing difference) is there and is not removed by the node.
- The total |F| max is now 1.5e-03 (3.0155) and 1.3e-03 (3.016), not in the centre blocks (block 1 and 2 are 2e-4 and 4e-4); it is in block 6 of the new numbering (the segment ending at node 6 of 21; see nh/res/*.json), then blocks 7 and 5 at 5-6e-04; the original seeds had these too, hidden under the centre block.

Caveat: driver.renode's centre branch (series below the first node) sums the unscaled coefficients, which overflow to inf at kc 100 and
sigma 1.2e-4 (series(zh, zl, 0) max |coef| inf here); a run with `lift --nodes` below the first node would fail the same way. The desk copy uses
the scaled series, as renode's horizon branch does.
