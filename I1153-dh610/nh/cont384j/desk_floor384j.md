# floor calls of the cont384j walk: forecasts (written 2026-12-13 19:45 UTC, before any floor call)

Order (t5, hc 19:41 UTC 13 Dec): after the walk ends, one more junk call to its floor for each point (3.018, 3.017, 3.016, 3.0155, 3.015), one point at a time, 10 threads:
`pilot.py <converged cj npz> <its folder> --tag <tag>f --threads 10 --junk 8 --tol 1e-15 --it_max 2` (no --D, no --Delta0). Report per point |F|, lam, max|dz|, dDelta and Delta minus the walk's Delta. A dDelta above 1e-13: report and stop.
`run_floor384j.sh` (unit i1153floorj) waits for the walk's unit to end and its "walk end: all five points passed" line; `floor_check.py` (selftest, six cases ok; control: the walk's own jsonl as the floor run exits 3) applies the bar to the max |dDelta| and to the final Delta minus the walk's, and the start check (its it-0 Delta equals the walk's final Delta to 1e-25). Exit 1 or 3 stops the chain; exit 2 (the start is already below tol, no call) is logged and the chain goes on.

t5's forecast: each ends at |F| 1e-16 to 1e-15 in 1 call (P 0.7), |dDelta| below 1e-14 (P 0.8).
Mine, from the series of A and B (call 3 of B: |F| 1.9e-10 -> 9.6e-17, dDelta -6.0e-14, max|dz| 4.3e-7 after the removal, 3.5e-4 before it):
- |F| after the call 1e-17 to 1e-15 and the run ends after call 1 (tol 1e-15 met before call 2) P 0.7 for a point that enters at |F| near 1e-12; a point that entered at 1e-16 (3 calls) ends by the floor rule or by tol with no gain, |F| stays within a factor 3 of its entry P 0.7.
- |dDelta| below 1e-14 P 0.85, guess 3e-16 (1e-18 to 3e-15), from B's call 3 scaled by |F|; above 1e-13 (the stop) P 0.05; Delta minus the walk's equals dDelta of that call.
- lam 1 P 0.9; max|dz| (after the removal) below 1e-6 P 0.8; before the removal 1e-4 to 1e-3 P 0.7, the same size as B's call 3 (3.5e-4) and the polish call (3.47e-4): it does not scale with |F|.
- 1 call per point P 0.75, 2 calls P 0.2; call time alone 2350 s (2300 to 2450) P 0.8; point 3300 s with the start (the build and the first state take about 100 s) P 0.75.
- All five pass the bar P 0.8.
