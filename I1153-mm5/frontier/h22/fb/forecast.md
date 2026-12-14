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
