# I1302-dh610/stage4/mcheck126: the M′ check of stage 4's last point W126 (M′ 256, 320, 384 on the re-noded layout)

Machine dh610 (Fedora 45, i7-12700, 20 threads). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1302.
Written and pushed before any run of `mcheck126.sh`.

Code: branch `wip/i1302-s4` at 8cf6b120 (worktree `~/Source/t5-1302s4`), the walk's code; `seed_score.py`,
`resample_tilted.py` and `pilot.py` there are the same files as in `I1302-mm5/s4mcheck/`'s main 3f572526. Kernel:
`~/Source/venv-prab-L`, the walk's. Every run is at nice 10.

## Why

The walk's `e320_estimate` column came from the old nodes' checks and was replaced on export by the re-noded W102's check
(+2.36e-11, `hp/data/stretched_w102s4_mconv.csv`), held for every stage 4 point until the next check. This is that next
check, at the walk's lowest point, D 3.00696875, 24 points below W102. It measures W126's M′ 320 error on the layout the
walk used, so the walk's error column can be read at both ends of stage 4.

## Steps and bars (`mcheck126.sh`, unit `i1302-m126`)

1. W126's state (`../walk/w126s4_D3.006969_M320.npz`, raw 5bf2bd108) must have sha256 b89d2c18…bbff682.
2. `resample_tilted.py` to M′ 256 and 384: every gate passes. Then one smoke call (`--it_max 0`) at M′ 256: |F| finite and
   below 1, or stop.
3. pilot.py solves both with stage 3's flags (M′ 256 at 8 threads and M′ 384 at 12, at once, at most 14 h each). Each is
   compared with the next M′ (`--compare`).
4. `seed_score.py` with W126's walk record as M′ 320: its bars S1 (converged, |F| ≤ 1e-20) and S2 (PASS 0 < r ≤ 0.1).
   Its `--selftest` must pass, and its controls `--mutate tail` and `bar` must each exit 1.

There is no bar C here: W126 has only one layout.

## Forecasts (written before the run)

| quantity | forecast | range | basis |
|---|---|---|---|
| S1 | both converge, \|F\| about 1e-27, 1 to 2 Newton calls each | 1e-28 to 1e-26 | W102's check: 4.0e-28 and 9.1e-27 |
| S2 | PASS, r about 0.006 | 0.002 to 0.02 | W102's r 0.0058 |
| a per harmonic | 0.08 | 0.06 to 0.10 | W102 on these nodes 0.0805 |
| e320 = Δ∞ − Δ(320) | +5.6e-11 | +1.9e-11 to +1.7e-10 | W102's +2.36e-11 times 2.39, the growth of the old nodes' law (W66 to W102, 3.69 times in 36 points) over 24 points |
| time | M′ 256 about 35 min, M′ 384 about 80 min | 15 min to 3 h | mm5's 17 and 39 min, at about half its speed |

A sign change of e320 (negative) is a miss of the forecast, not a failure of a bar: W102's own sign flipped with the
re-node.

Files: README.md, mcheck126.sh, mcheck126.log, resample_*.out, R256_*/R384_* (the resampled starts), smoke/, m256s4*,
m384s4* (pilot's records and states), cmp320*, cmp384*, verdict.txt, mcheck126.csv, selftest*.txt.
