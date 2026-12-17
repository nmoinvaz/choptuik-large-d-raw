# Batch 1 results (05:08 UTC 2026-12-17)

| build | input | state 0 \|F\| | end rel | margin | \|F\|/end rel | plan steps x -> xi | old chart's own-plan steps | build wall |
|---|---|---|---|---|---|---|---|---|
| W13_newchart (2026-12-15, d069412f) | predicted | 3.417e-04 | 2.49e-05 | 5.928e-04 | 13.7 | 2431 -> 2081 | 1831 | 85 s |
| W16_newchart (d069412f) | predicted | 3.954e-04 | 2.88e-05 | 5.924e-04 | 13.7 | 2431 -> 2058 | 1913 | 77 s |
| W19_newchart (d069412f) | predicted | 5.183e-04 | 3.76e-05 | 5.940e-04 | 13.8 | 2431 -> 2068 | 1926 | 83 s |
| D1b, today (b9e24d62) | predicted | 5.183e-04 | 3.76e-05 | 5.940e-04 | 13.8 | 2431 -> 2068 | 1926 | 67 s kernel, 88 s build |
| D1, today (b9e24d62) | at_z1 | 5.162e-04 | 3.75e-05 | 5.940e-04 | 13.8 | 2431 -> 1695 | 1926 | 56 s kernel, 77 s build |
| W58 design, renewal (b9e24d62) | at_z1 | 2.063e-03 | 1.44e-04 | 5.953e-04 | 14.3 | 2839 -> 1895 | 3176 | 59 s kernel, 78 s build |

D1b against W19_newchart's build npz: `zh` and `zl` are bit-equal; only `meta` differs (rev, time). B2 difference 5.66e-10 in both. So today's code and the stored inputs give the earlier build.
D1 against it: `zh` differs by at most 9.36e-02 and `zl` by 1.92e-13 (at_z1 starts from the converged state, the earlier build from the cubic prediction); B2 difference 2.44e-11.

## D3: max|F| of the W58 design by block (fblocks.py, no --step)

max|F| 2.063e-03, |F|_2 7.328e-03. Block 7 (node 7 at x 0.02, the end of the tilted segment 6) holds all of it: 2.063e-03 in field f1, top-band share (k/M above 0.8) f0 0.011, f1 1.000, f2 0.489,
f3 0.160. Every other block is 6e-32 to 4.7e-30 (blocks 0-6 and 8-21) and the horizon block 2.0e-31; the Delta row 1.359e-28. Control, W58's converged state: max 1.359e-28 (the Delta row), block 7 4.2e-30.
So the residual sits in one block, the matching of the tilted valley segment to node 7, and in f1 its largest harmonic is in the top band.

# Batch 2 results (05:13 UTC 2026-12-17): D2, the design along the walk (renew.sh's design command, --at_z1, march_rn.py b9e24d62), with fblocks.py on each npz

| point | D | state 0 \|F\| | end rel | margin | \|F\|/end rel | steps x -> xi | old chart own-plan steps | block 7 max = \|F\|? | f1 top-band share of block 7 | other blocks max |
|---|---|---|---|---|---|---|---|---|---|---|
| W19 (D1) | 3.0103125 | 5.162e-04 | 3.75e-05 | 5.9400e-04 | 13.8 | 2431 -> 1695 | 1926 | yes, 5.162e-04 | 0.987 | 4.9e-28 |
| W30 | 3.00996875 | 8.550e-04 | 6.14e-05 | 6.0541e-04 | 13.9 | 2431 -> 1742 | 2116 | yes, 8.550e-04 | 0.914 | 7.3e-29 |
| W40 | 3.00965625 | 1.142e-03 | 8.11e-05 | 5.9641e-04 | 14.1 | 2431 -> 1683 | 2382 | yes, 1.142e-03 | 1.000 | 3.2e-28 |
| W50 | 3.00934375 | 1.645e-03 | 1.16e-04 | 5.9540e-04 | 14.2 | 2431 -> 1818 | 2725 | yes, 1.645e-03 | 0.973 | 2.5e-27 |
| W58 (renewal's design) | 3.00909375 | 2.063e-03 | 1.44e-04 | 5.9528e-04 | 14.3 | 2839 -> 1895 | 3176 | yes, 2.063e-03 | 1.000 | 4.8e-30 |

The other blocks' maxima are the converged states' own residuals (block 6 each time, 1e-30 to 2.5e-27). f0 top-band share of block 7 is 0.010 to 0.012 and f2 0.45 to 0.62, f3 0.13 to 0.17 at every point.
Growth of state 0 \|F\| per point (D steps of 3.125e-5): W19 -> W30 4.6% per point, W30 -> W40 2.9%, W40 -> W50 3.7%, W50 -> W58 2.8%; 3.6% per point over the 39 points. No jump between neighbours.
\|F\|/end rel creeps from 13.8 to 14.3. The xi step counts (1683 to 1895) do not follow end rel, which rises at every step of the walk.
Build walls 84.0 s (W30), 79.6 s (W40), 84.2 s (W50); fblocks about 20 s each.

# D4 results (05:42 UTC 2026-12-17): the W58 design npz solved on the new chart

Start: `W58/build/nh30909375h22wc2bs_D3.009094_M320.npz` (sha256 eb74c364554eb532), at its own D 3.00909375, no --D/--Delta0. Command: pjo_d.sh, pilot rev d069412f, 10 threads, nice 10, `--tag diagD4 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8 --chord_from 1e-5 --chord_max 30` (the solve step of renew.sh). Started 05:12:48, ended 05:41:26, rc 0.

Converged: yes, reason tol (|F| 5.18e-27 < 1e-26, "no Newton call" after the chords). 1 Newton call, 9 chord steps (9 taken, 0 rejected), 1 chord row. Wall 1718 s (peak RSS 1.88 GB).

| step | time | max\|F\| | Delta |
|---|---|---|---|
| state 0 (design npz) | 05:13:15 | 2.063e-03 | 2.0499356811051292 |
| Newton call 1 (1510 s, \|dz\| 4.26, lam 1, dDelta -2.83e-08) -> state 1 | 05:38:49 | 1.93e-06 | 2.0499356528430304 |
| chord 0 | 05:39:13 | 1.46e-07 | |
| chord 1 | 05:39:26 | 4.68e-11 | |
| chord 2 | 05:39:39 | 3.21e-12 | |
| chord 3 | 05:39:51 | 5.52e-16 | |
| chord 4 | 05:40:04 | 3.44e-17 | |
| chord 5 | 05:40:15 | 6.71e-21 | |
| chord 6 | 05:40:28 | 4.29e-22 | |
| chord 7 | 05:40:40 | 8.19e-26 | |
| chord 8 -> state 2 | 05:40:52 / 05:41:16 | 5.18e-27 | 2.0499357155698637477239411855621369452259651243542 |

Chord steps cut by 13x, 3100x, 15x, 5800x, 16x, 5100x, 16x, 5200x, 16x (alternating: the chord's two rates). End rel of state 0 1.44e-04, of state 1 3.58e-08, of state 2 4.58e-29. The converged state's own plan is 1708 tilted steps (1895 used; the old chart's own plan at W58 was 3176 steps).

Delta on the new chart: 2.0499357155698637477239411855621369452259651243542.
Delta_old(W58): 2.0499356811051292137956048294047026225722780518553.
**delta = Delta_new - Delta_old(W58) = +3.44647e-08** (3.446473453e-8). Outside renew's bar O2 range 2.2e-9 to 9.2e-9 (information only here). 7.7x the W19_newchart offset (+4.472e-9, a predicted-state build solved earlier) and 7.9x W13's (+4.375e-9). The Newton step's dDelta (-2.83e-8) has the opposite sign to the net change (+6.3e-8 from state 0 to state 2): the first step moved Delta the wrong way and the chords brought it back and past.

fblocks.py (`fblocks_D4conv.out`) on the converged D4 state, beside W58's old-chart converged state (`fblocks_W58conv.out`) and the W58 design npz:

| state | max\|F\| | block 7 max | block 7 largest field | block 7 f1 top-band share | largest block |
|---|---|---|---|---|---|
| W58 design npz (state 0) | 2.063e-03 | 2.063e-03 | f1 | 1.000 | 7 |
| D4 converged (new chart) | 5.184e-27 | 6.58e-28 | f1 | 1.000 | 6 (5.18e-27) |
| W58 converged (old chart) | 1.359e-28 | 4.185e-30 | f2 | 0.764 | 6 (4.75e-30) |

Horizon block of the D4 state 2.38e-29, Delta row 1.43e-28. The D4 converged state's block 7 (6.6e-28) is at the level of the other blocks (at most 5.2e-27): no leftover at node 7.

# D5 results (05:50 UTC 2026-12-17): the valley replanned at the converged old-chart and new-chart W58 states (t5 m438)

Both runs ended at state 0 with "no Newton call": the replanned start is already below tol 1e-26, so neither took a step. Delta is the start's Delta by construction (change exactly 0); the measurements are the start |F| on the new plan and the block residuals on it. Written before the runs: `D5/forecast.md` (with the probe addendum). Commands: `D5/run_probe.sh` (sha256 16 89202a67daa6ee8c), `D5/run_D5.sh` (sha256 16 a5da6c649addbd6b); pilot rev d069412f, venv-1274, D4's solve flags plus `--replan --hmax 0.05` (valley only, no --replan_all, no --D/--Delta0), 10 threads each, side by side, started 05:46:56, D5b ended 05:48:12, D5a 05:48:28.

Tolerance for D5b: the pilot has the setting (`--tol_step`). Three probes on D4's state (killed at the replan line, each 18 to 20 s): 1e-33 gives 2081 steps, 1e-35 2373, 1e-37 2706. D5b ran at 1e-36: 2534 steps = 1.48 x D4's own plan of 1708. D5a ran at the walk's default 1e-30.

| | D5a: old chart, W58 converged | D5b: new chart, D4 converged |
|---|---|---|
| start state (npz sha256 8) | 681c2eae | 41dfa2b2 |
| valley steps | 2839 used -> 3176 (own plan, tol_step 1e-30) | 1895 used -> 2534 (tol_step 1e-36) |
| replan time | 25 s | 18 s |
| max\|F\| before (stored plan) | 1.359e-28 (Delta row) | 5.184e-27 (block 6) |
| max\|F\| on the new plan (state 0) | 1.123e-27 (block 7) | 5.184e-27 (block 6), same 16 digits as before |
| block 7 before -> after | 4.185e-30 -> 1.123e-27 | 6.579e-28 -> 6.579e-28 (same 4 digits) |
| other blocks, horizon, Delta row | horizon 2.0e-31, Delta row 1.359e-28, unchanged | horizon 2.38e-29, Delta row 1.431e-28, unchanged |
| converged, reason | yes, tol (state 0 below 1e-26) | yes, tol (state 0 below 1e-26) |
| Newton calls, chords | 0, 0 | 0, 0 |
| \|F\| by step | 1.123e-27 | 5.184e-27 |
| Delta | 2.0499356811051292137956048294047026225722780518553 | 2.0499357155698637477239411855621369452259651243542 |
| change from the start state's Delta | 0 (no step; Delta_old(W58) unchanged) | 0 (no step; D4's Delta unchanged) |
| wall | 92 s | 76 s |

What bounds a re-solve's change in Delta (estimates, not measurements, since no step ran):
- A Newton step is dz = -J^-1 F, and Delta is a component of z. With |F| at most 5.2e-27 and the smallest LU pivot of D4's call 1, 2.4e-5, |dDelta| <= 2e-22. If sigma_min were 1e-9, 100 times below the M 320 sigma_1 values on record (1.5e-7), it would be 5e-18.
- R4's measured ratio (replan at W51/W52: start |F| on the new plan 2.28e-21 and 4.96e-20, Delta change 3.4e-24 and 8.0e-23, ratio 1.5e-3) applied to the |F| here gives about 2e-30 (D5a) and 8e-30 (D5b).
- Both are 9 to 22 orders below 3.446e-8 and below 1e-10 (t5's threshold).

Reading: replanning the valley moves max|F| by at most 1e-27 (old chart, block 7: 4e-30 to 1.1e-27, 300 times more than the new chart's change but 1e-27) and by less than 1e-31 on the new chart (block 7 identical to four digits at 2534 steps against 1895). The plan does not carry the 3.4e-8. The Delta difference between the charts is between two states that each solve their own discrete equations to about 1e-27 on adequate plans. What D5 does not show is that M is the cause; it removes P. Nothing here separates the harmonic truncation from another chart-dependent term (the tilt's h, h' in the matching). B384 at W56 is the test of M.
