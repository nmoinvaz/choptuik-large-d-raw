# D 3.06875 M 512: node added at x0/2 = 0.0001565, test with no solve. Written 2026-12-10 17:24 UTC before any computation.
Order: t5, 17:23 UTC (option 2). State: dh370b's pass-1 M 512 state (|F| 2.10e-26, block 0 of 0..20: p 1.9e-26, m 2.1e-26, a 3.7e-29; blocks 1-20 at 8.7e-32 .. 1.2e-29; tail_c 7.8e-43, ratio_c 0.33).
Construction: the new node's value is the scaled centre series summed at x0/2 in extended precision (Horner over the stored hi+lo coefficients, mpmath at 200 bits, rounded to hi + lo); the new segment [x0/2, x0] takes N equal steps in x (5, 10, 20 tried); the other nodes and segments are the state's. Evaluated with the kernel of 213ce8e13 at M 512 (residual only).
What can change: block 0 is now "centre series at x0/2 minus the new node 0". The old block 0 (series at x0 minus node 0) becomes the integration of the new segment, ending at the old node 0.
Why the old block 0 is 2.1e-26: tail_c is 8e-43, so it is not the series' truncation. Candidates: (i) rounding of the centre series at M 512 (growth of its terms at x0/sigma, ratio_c 0.33; 3000x M 384's 7e-30), which a smaller t = x0/(2 sigma) shrinks; (ii) the solve's floor in that block (the Newton step's f64 Jacobian), which a new node does not change.
Predictions:
- New block 0 (series at x0/2 minus its node): 1e-30 or below (it is the same sum in more bits; 95%).
- New block 1 (integration from x0/2 to the old node 0, 10 steps): case (i) 55%: 1e-29 or below (the integration is as exact as the series), so the max |F| over all blocks falls to 1.2e-29 (the old largest of the others, block 6) and the others (old blocks 1-20, now 2-21) are unchanged to the last digit (they are the same data: 100%).
  case (ii) 45%: block 1 stays near 2.1e-26 (1e-26 to 3e-26), p and m the same fields.
- With 5 steps the integration error may dominate block 1 (about 1e-20 to 1e-25?); 20 steps is the check of the step count: block 1 must not change between 10 and 20 steps by more than 2x if the steps are enough.
- Control (the node's value taken from the series at 1.0001 x x0/2): new block 0 must rise above 1e-12 (it must be able to fail).
Rule (t5): if block 0 and the new segment's block fall to 1e-29 or less, run the lift from the M 384 input with this node (pass 1 3 calls of about 4700 s, pass 2 about 2000 s a call, 7 GB); if not, stop and report the block_content.
