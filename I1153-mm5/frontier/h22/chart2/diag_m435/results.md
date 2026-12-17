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
