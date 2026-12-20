# I1302-dh610/stage3: the walk below W66 on the stretched grid (#1302 stage 3)

Machine: dh610 (Fedora 45, i7-12700, 20 threads, 62 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1302
Approved by Nathan on 2026-12-18. Written on 2026-12-18 before any run of this stage.

Code: main 19c03597 (worktree `~/Source/t5-1302s3`; it was 34bab131 when this file was first pushed, and 19c03597 adds only `hp/i1302/walk_s3.py`, before the seed ran any code); the walk path (pilot.py, map_start.py, rechart.py, tau_map.py) is
unchanged since stage 2's c5231111. Kernel: `~/Source/venv-prab-L` (main 556128db with #1297's head bfc3be1ea, the
#1301 bench's L arm; its Newton step equals main's bit for bit there, `I1301-dh370/bench/verdict.txt`).

## The seed (`seed.sh`, output in `seed/`)

W66 (D 3.00884375, the walk's lowest point: raw `I1153-mm5/frontier/h22/W66_r5/`, uniform grid, M 320) gets
`rechart.py --taper 10`'s smooth chart. It goes onto stage 2's stretched grid (arctan s0 1.94, L 0.42) with
`map_start.py` at M′ 256, 320 and 384. pilot.py solves each with stage 2's flags, three solves at once, 6 threads each,
nice 10, at most 14 h each. Gates, each stops the run: W66's sha256, rechart's R1–R3, map_start's S1–S3 at each M′,
and one smoke call on A320 whose |F| must be finite and below 1.

Score (`hp/i1302/seed_score.py`; its planted test passes and its controls `--mutate tail` and `bar` exit 1):
- **S1:** each solve converged, |F| ≤ 1e-20.
- **S2**, with d1 = Δ(320) − Δ(256), d2 = Δ(384) − Δ(320) and r = d2 / d1:
  - PASS: 0 < r ≤ 0.1;
  - FLOOR: |d2| ≤ 1e-15, and the M′ 320 error is quoted as |d2|;
  - WATCH: 0.1 < r < 0.5;
  - FAIL: anything else.
- PASS gives the rate a = −ln(r) / 64 and the estimates Δ∞ − Δ(320) = d2 / (1 − r) and Δ∞ = Δ(384) + d2 r / (1 − r).
  They are estimates resting on the exponential form, not bounds.
- Reported only: Δ(stretched 320) − Δ(uniform 320) at W66, the walk's M error there.

The walk starts only on S1 and S2 PASS or FLOOR.

## The walk (`walk.sh`, output in `walk/`), registered now, started after the seed

Points W67, W68, ... at D = 3 + k/32000 (the walk's step 3.125e-5; W66 is k 283), all at M′ 320 on the seed's map and
chart. Two lanes run at once, 9 threads each, nice 10, at most 10 h per point. Point n starts from point n−2's
converged state, with pilot.py's `--D` and `--Delta0` and the predictor of whichever of points n−2, n−3 and n−4 are
solved on this grid: a copy, the secant (`--prev`) or the parabola (`--prev` and `--prev2`).
Δ0 is the parabola through the Δ of points n−2, n−3 and n−4. A point with no solve on this grid takes its uniform walk
Δ plus the offset Δ(stretched 320) − Δ(uniform 320) at W66.

Bars for each point. A failure stops both lanes once their running points end.
- **P1:** converged, |F| ≤ 1e-20.
- **P2:** margin_min ≥ 4e-4, rechart's R1 bar (0.8 eps0). A failure means the chart needs renewing at the last good point.
- **P3**, on parabola starts only: |Δ − Δ0| ≤ 1e-7. The uniform walk's parabola at the lanes' spacing (points n−2, n−3,
  n−4) misses by 2.9e-9 to 3.6e-9 at D 3.0091–3.0108.
- **P4:** if the converged state's own plan has more tilted steps than its solve used, the point is replanned at its own
  D (`pilot.py --replan`), and `replan_check.py NEW STORED` must exit 0, before any later point starts from it.

The walk stops at W90 (k 259, D 3.00809375; 24 points) for review. Each point's M′ 320 error is the seed's estimate
scaled by F2's law (rate ∝ √(D − 3)), quoted as an estimate.

Departures from the plan in the #1302 comment:
- The map is held fixed over the walk, not rebuilt for each point, so that the predictor's states share one grid.
- The extra M solve every few points needs a resample from one stretched grid to another, which is not written yet.
  Until it is, the walk's M errors rest on the seed's rate alone.

## Extension W91–W102 (`walk2.sh`, output in `walk/`), registered 2026-12-20 before it starts

The review at W90: all 24 points pass P1–P4 (`walk/points.csv`; main's `hp/data/stretched_walk.csv`, F751). Under
Nathan's standing goal (lower D), the walk goes on with the same driver, code (main 19c03597), kernel, chart, map,
lanes and bars, to W102 (k 247, D 3.00771875; 12 points). `walk_s3.py --k_end 247` skips the 24 passed points (their
`points.csv` rows) and starts W91 from W89 by the parabola.

Forecasts, written before W91 starts:
- **P2 margin:** the margin's first differences grow by 1.74e-8 a point (mean of the last 10 second differences,
  W80–W90). Carried on, W102 is at 4.06e-4, just above the 4e-4 bar, and W103 would be at 3.97e-4. So all 12 points
  pass P2, with a fair chance (about 0.3) that W101 or W102 fails it; a P2 failure stops the walk there for a new chart.
- **P1:** |F| between 1e-28 and 1e-26, as W67–W90 (3.6e-28 to 7.6e-27).
- **P3:** Δ − Δ0 between −1.9e-9 and −1.1e-9, the trend of W70–W90 (−2.9e-9 rising to −1.9e-9). Bar 1e-7.
- **P4:** no replan, as none was needed in W67–W90.
- **Time:** 1.84 h per pair, 6 pairs, about 11 h.
