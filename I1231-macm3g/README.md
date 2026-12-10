# I1231-macm3g: D 3.06875 lift to M 512 (order of 2026-12-10 17:19 UTC; held at the premise check, nothing run)

Machine: macm3 (MacBook Air M3, 8 cores, 24 GB; terminal macbook-air-m3/t40). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231
Code: ~/Source/choptuik-i1236m3 (commit 213ce8e13 = main's kernel, hp built 2026-12-10 16:12 UTC, venv ~/Source/venv-macm3-i1236); tools from I1231-macm3f (g_point.sh, run_point.py, block_content.py).
`inputs/`: lift1231_D3.068750_M384.npz (cmp against `git show origin/main:I1231-dh370b/states/...`: identical; sha256 c8696d688a1f...), and for the check below dh370b's lift1231_p1_D3.068750_M512.npz (|F| 2.1e-26, pass 1's end) and lift1231_D3.068750_M512_fail.npz, both identical to origin/main's.

## Premise check (2026-12-10 17:22 UTC)
The order: add a node at 0.95, the cure of D 3.175. The M 384 start's nodes are already 0.000313, 0.000625, ..., 0.8, 0.9, 0.95, 0.975 (20 nodes, kc 100, ks 250, kt 36): 0.95 and 0.975 are there, so the cure is already in dh370b's run.
dh370b's pass 1 at M 512 converged (3 calls, 6.0e-8 -> 2.0e-13 -> 6.7e-21 -> 2.10e-26); its pass 2 had no decrease (f64 and dd4 Jacobians) at 2.10e-26.
Where the 2.1e-26 sits (tools/block_content.py on the pass-1 state, desk/block_content_lift1231_p1_D3.068750_M512.txt; fail_tails desk/fail_tails_p1_M512.jsonl):
- block 0 (centre series -> node 0, x 0..0.000313): p 1.9e-26, m 2.1e-26, a 3.7e-29. Every other block is 1e-29 or less (blocks 1-20: 8.7e-32 .. 1.2e-29), the horizon block 1.4e-30.
- tail_c 7.8e-43, tail_h 6.7e-92, ratio_c 0.330, ratio_h 0.420; fail_tails reading "none".
- the M 384 state for comparison: |F| 1.9e-29, block 0 7.0e-30, ratio_c 0.365, ratio_h 0.404.
So the residual that blocks pass 2 is in the centre block, 3000x larger than M 384's, with the horizon end well inside its radius (ratio_h 0.42). A node at 0.95 does not change it.

## Node x0/2 test (2026-12-10 17:5x UTC, order of 17:23 UTC)
Predictions: desk/predict_node_half_M512.md; result: desk/result_node_half_M512.md. The new block 0 falls to 1.3e-33, but the 2.1e-26 moves intact into the integration block next to it (same p and m values to six digits, same harmonics, independent of 5, 10 or 20 steps); the max |F| stays 2.0955e-26. Control (1.0001 x the position) 1.4e-5. The lift was not run.

## Pass 2 from the new-node state (2026-12-10 17:29-18:20 UTC, order of 17:28 UTC)
Predictions desk/predict_pass2_nodehalf_M512.md, result desk/result_pass2_nodehalf_M512.md. Call 1: |F| 2.10e-26 -> 2.10e-26 (lam 0.00195, max|dz| 7.6e-14), 3006.5 s, 1133 steps; stopped by the floor rule, no points row written. Delta(512) - Delta(384) = -1.70e-15. Status: the lift is not accepted as converged below 2.1e-26 (the floor); the row stays provisional.

## Call 2 from the checkpoint (2026-12-10 18:21-20:03 UTC, order of 18:21 UTC)
Predictions desk/predict_pass2_call2_M512.md, result desk/result_pass2_call2_M512.md. The points row is in out/lift_D3.06875_points.jsonl: |F| 2.089e-26, Delta 2.610334178842134 + 7.9107e-17, 1133 steps, 6076 s, peak RSS 6.07 GB (row) / 5.80 GB (watcher). Status: the M 512 row is converged at the 2.1e-26 floor, below the acceptance 1e-25 (floor of this state: the node at x0/2 does not lower it).

## Correction (2026-12-10, t5's note of 21:46 UTC)
The points row of out/lift_D3.06875_points.jsonl is not a pass 2 row. Its source is "lift from lift1231_nodehalf_D3.068750_M512_start.npz, start plan": `highm_check.py lift --no_replan=1` labels its one pass so, and it is a pass-1-type record, solved on the plan made from the start state, not a pass on the state's own re-planned plan. Every "pass 2" above (the 17:29 run, the 18:21 call) means that run, and the M 512 row stays provisional ("pass 1 only") until a pass 2 row exists (queued in I1231-macm3h).
