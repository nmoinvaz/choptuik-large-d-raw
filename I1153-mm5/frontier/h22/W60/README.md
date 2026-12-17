# W60: point 61 (D 3.00903125), lane A, from a built start

Machine mm5, issue #1274 (and #1153). t5's order m446 (2026-12-17): rebuild W60. Its copy run (from W58's state, `--D 3.00903125 --Delta0` of the walk check)
was stopped at 07:25:45 UTC, 1 h 27 min into Newton call 2: call 1 took |F| from 5.13e-2 to 8.10e-4 in 2,860 s, and W57 and W58 from copies took 7 calls each.
The run is kept in `../W60_copy_killed_m446/` and `../run_W60_copy_killed_m446.out`.

Reason: a built start for point n needs points n-2 to n-5, so W62 (point 63) and W63 (point 64) both wait for point 61. W60 from its copy would end
about 11:00 UTC and hold both lanes; from a build (points 59, 58, 57, 56) it ends about 08:45. The copy control at this D is already answered by W57, W58 and call 1.

The start is built by `build_start.sh` (a shim to `build_start_m445.sh`; shas in `../m445/README.md`) with the gates of m441 and m445: state 0 max|F| <= 1e-3,
B2's consistency clause (model vs kernel margin), KEEP. The margins of B1 and B2 are reported in the lane log, not gated. If a gate fails, W60 starts from the copy.
Everything after the start is unchanged: tol 1e-26, 8 calls, chords, the walk check (bar 5e-11), m426's rerun rule.
