# I1302-dh610/stage5: the stretched-grid walk on from W126, W127-W150, on stage 4's nodes

Machine dh610 (Fedora 45, i7-12700, 20 threads). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1302.
Written and pushed before any run of `stage5.sh`.

Code: branch `wip/i1302-s4` at 8cf6b120 (worktree `~/Source/t5-1302s4`), stage 4's code, merged into main as 8cf6b120.
Kernel: `~/Source/venv-prab-L`, stage 4's. Every run is at nice 10.

## Why

Stage 4 ended at W126 (D 3.00696875) for review, 24 of 24 points passing, with margin_min 1.836e-3 against P2's bar of
4e-4. Its M′ check at W126 passed (`../stage4/mcheck126/`, raw d12c3775b, F797), with e320 = +6.04e-11. Nothing needs
re-noding, so stage 5 walks on from W126 with the same nodes, chart, flags and bars.

## Steps and bars (`stage5.sh`, unit `i1302-s5`)

1. W126's walk state (`../stage4/walk/w126s4r_D3.006969_M320.npz`, the replanned state its row names) must have sha256
   6116baf4…437287. The two records of W102's M′ check made on mm5 are copied into `est/` (from raw
   `I1302-mm5/s4mcheck/`, blobs 75496bf15d05 and 8d20dbf58d3e), and `est/SHA256SUMS` must check.
2. `walk_s3.py --selftest` must exit 0, and its controls `--mutate delta0`, `order`, `p3` and `est` must each exit 1.
3. The walk: `walk_s3.py --seed_k 223 --tag s5 --k_end 199`, 2 lanes of 9 threads, at most 10 h a point, into `walk/`.
   It covers W127–W150 (k 222–199, D 3.0069375 to 3.00621875) with stage 3's bars P1–P4. Points 224 and 225 come from
   stage 4's `walk/points.csv`, with their states (same nodes), so every point starts from a secant or a parabola.
   - The `e320_estimate` column is an estimate, not a bound: log|e320| linear in D through the two M′ checks on these
     nodes, W102 (+2.363e-11) and W126 (+6.038e-11). Beyond W126 it is an extrapolation.
4. The walk stops at W150 for review. An M′ check at W150 is planned after it.

## Forecasts (written before the run)

| quantity | forecast | range | basis |
|---|---|---|---|
| P1 | \|F\| about 1e-27, 1 to 2 Newton calls a point | 1e-29 to 1e-26 | stage 4: 1.2e-29 to 9.4e-27, 1 or 2 calls |
| margin_min at W150 | 1.72e-3 | 1.68e-3 to 1.74e-3 | stage 4 lost 4.9e-6 to 5.0e-6 a point |
| P3 at W150 | \|Δ − Δ0\| about 7.5e-9 | 5e-9 to 1.5e-8 | stage 4's last six rose by 1.47e-10 to 1.67e-10 a point, 5e-12 more each time |
| time a point | about 5950 s | 5700 to 7000 s | stage 4's median 5931 s on parabola starts |
| walk, 24 points | about 20 h | 18 to 23 h | 12 pairs at stage 4's pace, no copy starts |
| e320 estimate at W150 | +1.54e-10 | | the column's own extrapolation, to be scored by the W150 check |

The M′ check at W102 gave r = 0.0058 and the one at W126 r = 0.0725, against S2's bar of 0.1. If r keeps rising, the
W150 check may fail S2. That would call for a re-node before going lower, not for a change of the bar.

## Load beside the walk

- 2026-12-21, 22:17:03 to 22:32 UTC: a one-core job of another session (`cbprelim`, Nice 10, CPU 13). It overlapped
  the points running then, W132 among them, so their wall times are not clean timings. It does not touch the values.
