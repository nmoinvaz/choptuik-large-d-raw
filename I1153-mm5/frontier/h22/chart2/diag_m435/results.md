# Batch 1 results (05:08 UTC 2026-12-17)

| build | input | state 0 \|F\| | end rel | margin | \|F\|/end rel | plan steps x -> xi | old chart's own-plan steps | build wall |
|---|---|---|---|---|---|---|---|---|
| W13_newchart (06:2026-12-15, d069412f) | predicted | 3.417e-04 | 2.49e-05 | 5.928e-04 | 13.7 | 2431 -> 2081 | 1831 | 85 s |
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
