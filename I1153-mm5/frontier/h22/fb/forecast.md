# Forecast: fblocks --step at W1's copy start and at the R1 reference (written 2026-12-14 07:54 UTC, before either run starts)

Reference: the same script on the 21-node cgr state (`../../fblocks/qstep.out`, D 3.010890625, h = -1.5625e-5): max|F| 9.803e-03 at node 7 x 0.02 (f2); step max|dz| 2.256 at the centre (f0, top share 0.974), nodes 3.6e-3 to 2.0e-2 (node 6 largest), horizon 5.8e-2 (f1), node 20 f3 top share 0.703; dDelta +9.038e-06; 2150 s on 8 threads at nice 10 (16,620 user s, 1.80 GB). The walk's own call 1 (pilot, same state, W1): copy-start max|F| 1.9628e-02, |dz| 4.43, dDelta -7.36e-06. The residual and the step are about linear in h, W1's h is twice q's.

| row | forecast | range | P |
|---|---|---|---|
| fblocks takes the 22-node state (prints 22 node blocks and the horizon block, exits 0) | yes | | 0.92 |
| w1 max abs F at the copy start | 1.963e-02 (equal to the pilot's copy start) | 1.90e-02 to 2.02e-02 | 0.9 |
| w1 residual's largest block | node 7 x 0.02 tilted, field f2 | node 6 or 8 otherwise | 0.85 |
| last entry (Delta row) of the residual, both cases | below 1e-20 (the copy start sets Delta) | | 0.9 |
| r1 max abs F at the copy start | 2.0e-02 | 1.5e-02 to 3.0e-02 | 0.8 |
| w1 Newton step max abs dz, and where | 4.43 at the centre, f0 (equal to the pilot's call 1 |dz|) | 4.3 to 4.6 | 0.85 |
| w1 dDelta of the step | -7.36e-06 (equal to the pilot's call 1) | -7.0e-06 to -7.7e-06 | 0.8 |
| w1 horizon block max abs dz | 0.12 | 0.05 to 0.30 | 0.7 |
| w1 largest non-centre block | the horizon block | node 6 (x 0.005) otherwise | 0.7 |
| w1 nodes 20 and 21, max abs dz each | 7e-03 | 3e-03 to 2.5e-02 | 0.7 |
| w1 f3 top share at nodes 20 and 21 | at least 0.5 (q's node 20: 0.703) | | 0.7 |
| r1 step: centre max abs dz, horizon max abs dz | 4.4 and 0.12 | 3.0 to 6.5 and 0.04 to 0.40 | 0.7 |
| ratio w1/r1 of the horizon block max abs dz | 1.0 | 0.5 to 2.0 | 0.85 |
| t5's rule, w1's step "mostly in the last two nodes or the horizon block" (read as the horizon or a last-two node holding at least half the centre's max abs dz) | no | | 0.9 |
| wall per case, 2 threads at nice 19 on a machine at 0% idle (8 threads took 2150 s) | 4.5 h | 2.5 h to 9 h | |
| max resident set per case | 1.9 GB | 1.5 to 2.4 GB | |
| exit code, both | 0 | | 0.9 |
| the walk's call 2 (starts 07:49:18) takes more than 42 min with my two runs beside it | no | | 0.8 |

What would count as a surprise: a horizon block holding most of the step in w1 and not in r1 (then the chart is the suspect); w1's |dz| or dDelta differing from the pilot's call 1 by more than 2% (then fblocks and the pilot do not take the same step, and that is reported before anything else).

## Scored (07:57 UTC): the residual part came out; both runs were stopped by me at 07:56:32 (kill, rc 143) before their Jacobian finished

| row | forecast | actual | verdict |
|---|---|---|---|
| fblocks takes the 22-node state | yes (0.92) | yes: "22 nodes, tilted segment 6", the residual of 23 blocks printed for both cases; the step part was not reached | hit for the residual; the step part is open |
| w1 max abs F at the copy start | 1.963e-02 (1.90e-02 to 2.02e-02) | 1.963e-02 (the pilot's copy start 1.9628e-02) | hit |
| w1 largest residual block | node 7 x 0.02 tilted, f2 (0.85) | node 7, f2, 1.963e-02 | hit |
| last entry (Delta row), both cases | below 1e-20 | 1.234e-27 and 1.234e-27 | hit |
| r1 max abs F at the copy start | 2.0e-02 (1.5e-02 to 3.0e-02) | 1.954e-02, node 7, f2 | hit |
| rows of the step (w1 and r1 max abs dz, dDelta, horizon block, nodes 20 and 21, f3 top share, ratio, t5's rule) | see table above | not run | open |
| wall per case, 2 threads at nice 19 | 4.5 h (2.5 to 9 h) | stopped at 2 min | open |
| the walk's call 2 takes more than 42 min with my two runs beside it | no (0.8) | not measured; the stop rule fired first (below) | |

Residual per block, W1 and R1 side by side (max abs F; the horizon block is the one after node 21):

| block | w1 | r1 |
|---|---|---|
| node 6 x 0.005 | 7.364e-03 | 7.358e-03 |
| node 7 x 0.02 tilted | 1.963e-02 | 1.954e-02 |
| node 8 x 0.05 | 9.117e-03 | 9.087e-03 |
| node 19 x 0.95 | 1.194e-04 | 1.194e-04 |
| node 20 x 0.975 | 6.565e-05 | 6.559e-05 |
| node 21 x 0.9875 | 6.516e-05 | 6.511e-05 |
| horizon | 2.991e-05 | 2.993e-05 |

The residual sits at the tilted node 7 and the nodes 6 and 8 beside it in both cases (7e-3 to 2e-2); nodes 20, 21 and the horizon hold 6.5e-5, 6.5e-5 and 3.0e-5, 3e-3 to 1.5e-3 of the peak. The two cases differ by at most 0.5% in any block (h = -3.125e-5 against +3.125e-5 from F, so the residual is odd in h to that accuracy).

## Stop (07:56:32 UTC)

Rule written before the launch: stop both if the walk's top pcpu falls more than 10% below 713% (or the 2-sample mean under 640%). Top, instant, after the launch (07:55:35 to 07:56:17, 4 samples after the first):

| job | before (07:54:16) | with both fblocks (07:55:35 to 07:56:17) | after the kill (07:56:52) |
|---|---|---|---|
| walk (pilot, 8 threads) | 713% | 602, 644, 621, 644, 646 | 739, 786 |
| gamma22 (rii, 10 threads) | 893% | 752, 806, 777, 806, 808 | 923, 980 |
| each fblocks (2 threads, nice 19) | | 144 to 162% | |

Both big jobs lost about 11% to 15% of their CPU: the machine has 0% idle, so nice 19 does not keep the walk untouched. The rule fired and I stopped both (kill of the two python pids; logs `w1.out`, `r1.out` end with job rc 143).

# Forecast 2: fblocks.py --diff (main d96ad9d5) for W1's call-1 state and R1's _fail state (written 2026-12-14 08:02 UTC, before the new file is installed and before any run)

Order (t5, hc after 08:00 UTC): the planted check on F against itself, then W1 and R1 diffs against F's start. No Jacobian, no solver, one core, nice 10. W1's checkpoint after call 1 (07:49:18, meta it 1) was copied to `W1_after_call1_ckpt.npz` (sha256 becf7838b873633276466bef1ab268b9df05bc30e1ebcae4ff02c968eaee7f03, identical to `../W/`'s ckpt) at 08:02, since call 2 overwrites it near 08:26.

Known before the run: W1's call 1 took the full step (lam 1: Delta after - Delta0 = -7.358e-6 = the pilot's dDelta -7.36e-6, |dz| 4.43 by the pilot's line). R1's 22-node run started from node_half's state of the 21-node row (own plan 2366 steps) and F's start has 2431 steps; the unknowns' layout is the same (M 320, 22 nodes, valley 2, both metas). So R1's diff is "R1's state after 2 calls minus F's copy start at D 3.0109375 with the 21-node Delta0", the movement of the solution from F to R1's D together with whatever each state's centre carries in its weak band-edge directions. It is not R1's own call-1 step (0.19).

| row | forecast | range | P |
|---|---|---|---|
| plant:7 on F against F passes (exit 0: node 7 holds the largest, at least 100 times the rest) | pass | | 0.9 |
| noplant:7 exits 1 | exit 1 | | 0.9 |
| w1 diff: largest block | the centre, f0 | | 0.9 |
| w1 diff: centre max abs dz | 4.43 (the pilot's call 1 |dz|) | 4.40 to 4.46 | 0.85 |
| w1 diff: Delta row | -7.358e-06 | -7.35e-06 to -7.37e-06 | 0.9 |
| w1 diff: horizon block max abs dz | 0.12 | 0.05 to 0.30 | 0.7 |
| w1 diff: node 6 max abs dz (the largest node block in q's step) | 4e-02 | 1.5e-02 to 1.0e-01 | 0.6 |
| w1 diff: nodes 20 and 21 max abs dz each | 7e-03 | 3e-03 to 2.5e-02 | 0.65 |
| r1 diff: Delta row (R1's 22-node Delta after call 2 minus the 21-node Delta0) | -8.196e-07 | -8.20e-07 to -8.19e-07 | 0.95 |
| r1 diff: largest block | the centre, f0 | node 6 or the horizon otherwise | 0.7 |
| r1 diff: centre max abs dz | 3 | 0.3 to 6 | |
| r1 diff: centre max abs dz above 1 (the centre of F's start and R1 differ by as much as W1's step) | yes | | 0.6 |
| ratio w1/r1 of the centre max abs dz | 1.5 | 0.5 to 15 | 0.7 |
| r1 diff: horizon block max abs dz | 0.10 | 0.02 to 0.40 | 0.6 |
| horizon block over centre, w1 and r1 both at most 0.1 | yes | | 0.75 |
| wall per diff, one core, nice 10 | 20 s | 5 s to 90 s | 0.9 |
| exit codes: w1 and r1 diffs | 0 | | 0.95 |

What would count as a surprise: the centre of W1's diff far above R1's and every other block alike (then W1's step is the centre alone, the weak band-edge directions); or R1's centre also near 4 (then the centre movement is common to the walk and R1 and the 4.4 is not special to W1).

## Scored (08:04 UTC): fblocks.py --diff, main d96ad9d5 (git blob 5edce80f07ca, sha256 f93ca522c1a7322575cc81c70ffa772b928b7b0379feebc02f81b1ed6ee86e4e, installed in worktree choptuik-1153m 08:02:40; the file there before was 8b0eae05's)

All three runs took 0.13 to 0.15 s (`diff_plant7.out`, `diff_noplant7.out`, `diff_w1.out`, `diff_r1.out`, exit codes 0, 1, 0, 0).

| row | forecast | actual | verdict |
|---|---|---|---|
| plant:7 on F against F | pass (0.9) | pass: node 7 holds 1.353e-08, every other block 0 | hit |
| noplant:7 | exit 1 (0.9) | exit 1: "FAILED", largest block 0 | hit |
| w1: largest block | the centre, f0 | the centre, f0 | hit |
| w1: centre max abs dz | 4.43 (4.40 to 4.46) | 4.428 | hit |
| w1: Delta row | -7.358e-06 (-7.35e-06 to -7.37e-06) | -7.358e-06 | hit |
| w1: horizon block max abs dz | 0.12 (0.05 to 0.30) | 7.142e-03 | MISS, 17 times below the forecast and below the range (q's step, a different 21-node state, had 5.8e-02 there) |
| w1: node 6 | 4e-02 (1.5e-02 to 1.0e-01) | 4.068e-02 | hit |
| w1: nodes 20 and 21 | 7e-03 (3e-03 to 2.5e-02) | 7.153e-03 and 7.148e-03 | hit |
| r1: Delta row | -8.196e-07 | -8.196e-07 | hit |
| r1: largest block | the centre, f0 | the centre, f0 | hit |
| r1: centre max abs dz | 3 (0.3 to 6); above 1: yes (0.6) | 4.324 | in range; above 1: hit |
| ratio w1/r1, centre | 1.5 (0.5 to 15) | 1.024 | in range, forecast too high |
| r1: horizon block | 0.10 (0.02 to 0.40) | 7.102e-03 | MISS, below the range |
| horizon over centre at most 0.1, both | yes | 1.6e-03 and 1.6e-03 | hit |
| wall per diff | 20 s (5 to 90 s) | 0.15 s | MISS, below the range (loading is all it does) |
| exit codes of the two diffs | 0 | 0 and 0 | hit |

The surprise clause fired the second way: R1's centre is also near 4 (4.324 against W1's 4.428), so the 4.4 is not special to W1. R1's own call-1 step was 0.19 because it started from the 21-node row's state, which already holds the centre of D 3.0109375; measured from F's start its state lies 4.32 away.

## W1's call-1 move and R1's move, from F's start, side by side (max abs per unknowns' block; all 24 blocks in `diff_w1.out` and `diff_r1.out`)

| block | W1 after call 1 (D 3.010875) | R1 after call 2 (D 3.0109375) | W1/R1 |
|---|---|---|---|
| centre (f0) | 4.428 | 4.324 | 1.024 |
| node 0 x 7.85e-05 | 3.500e-04 | 3.339e-04 | 1.048 |
| node 3 x 0.000625 | 1.646e-03 | 1.628e-03 | 1.011 |
| node 6 x 0.005 (largest node block, f2) | 4.068e-02 | 4.066e-02 | 1.000 |
| node 7 x 0.02 | 1.751e-02 | 1.745e-02 | 1.003 |
| node 8 x 0.05 | 1.103e-02 | 1.097e-02 | 1.006 |
| node 12 x 0.3 | 7.895e-03 | 7.851e-03 | 1.006 |
| node 19 x 0.95 | 7.164e-03 | 7.124e-03 | 1.006 |
| node 20 x 0.975 | 7.153e-03 | 7.113e-03 | 1.006 |
| node 21 x 0.9875 | 7.148e-03 | 7.108e-03 | 1.006 |
| horizon (f1) | 7.142e-03 | 7.102e-03 | 1.006 |
| Delta row | -7.358e-06 | -8.196e-07 | (against each case's Delta0) |

W1/R1 over all 24 blocks: 0.9955 to 1.084 (the centre and node 0, 1 and 2 largest).

`dircheck.py` (numpy on the three files, read only, no planted control; its max abs values are `diff_*.out`'s): W1's move and R1's move from F are antiparallel, cosine -1.0000 on nodes 6 to 21 and the horizon, -0.9972 on the centre, -0.9972 overall; |W1|/|R1| 1.003 to 1.007 per block; |W1 + R1|/|W1| 0.008 on the nodes, 0.075 on the centre (the part not odd in h). Share of W1's |dz|_2^2: centre 0.9956, nodes 20 and 21 3.7e-04, horizon 1.9e-04.

Reading: W1's call-1 step is F's solution moving along its own D line by h = -3.125e-5, and R1's state lies the same distance on the other side, to 0.7% on the nodes and 7% on the centre (which is where the curvature in h shows). Nothing in W1's step sits in the last two nodes or the horizon block (0.037% and 0.019% of its squared 2-norm; max abs 7.1e-3 against 4.4 at the centre). By t5's rule that is the "otherwise" branch.
