# I1302-dh610/stage5/mcheck150: the M′ check of stage 5's last point W150 (M′ 256, 320, 384, and 512 if needed)

Machine dh610 (Fedora 45, i7-12700, 20 threads). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1302.
Written and pushed before any run of `mcheck150.sh`.

Code: branch `wip/i1302-s4` at 8cf6b120 (worktree `~/Source/t5-1302s4`), kernel `~/Source/venv-prab-L`: the walk's. Every
run is at nice 10. The steps, flags and bars are `../../stage4/mcheck126/`'s, plus step 5.

## Why

Stage 5 ended at W150 (D 3.00621875), 24 of 24 points passing. Its error column is an extrapolation of the checks at W102
and W126. This check measures the error at the lowest point.

## Steps and bars (`mcheck150.sh`, unit `i1302-m150`)

1. W150's state (`../walk/w150s5_D3.006219_M320.npz`) must have sha256 f676fa71…6ddfa.
2. `resample_tilted.py` to M′ 256 and 384, every gate passes; a smoke call at M′ 256 with |F| finite and below 1.
3. pilot.py solves both with the walk's flags (8 and 12 threads, at once), each compared with the next M′.
4. `seed_score.py`: S1 (converged, |F| ≤ 1e-20), S2 (PASS 0 < r ≤ 0.1). Selftest passes, controls `tail` and `bar` exit 1.
5. Only if S2 is not a PASS: M′ 512 (resample, smoke, solve at 18 threads), judged by bar T on d3 = Δ(512) − Δ(384) and
   d2 = Δ(384) − Δ(320), two changes in which M′ 256 has no part:
   T PASS |d3| ≤ 0.1 |d2|: M′ 320 is resolved, its error is d2 + d3 (measured, the rest at most about |d3|);
   T WATCH up to 0.5; T FAIL above: the grid runs out of harmonics here, re-node before going lower.
   S2's bar and its verdict stay as they are and are reported beside T.
   Control: the same rule with M′ 256 put in place of 384 in d3 must not give the same d3 (`--mutate`).

## Forecasts (written before the run)

At W102 and W126 the changes were d1 = Δ(320) − Δ(256) = 4.06e-9 and 7.73e-10, d2 = 2.35e-11 and 5.60e-11. d1 falls
while d2 rises, so M′ 256's error is passing through zero, and r = d2/d1 stops measuring the decay.

| quantity | forecast | range | basis |
|---|---|---|---|
| S1 | all converge, \|F\| about 1e-27 | 1e-28 to 1e-26 | W126's check |
| d2 | +1.34e-10 | +1.0e-10 to +1.8e-10 | the same growth again, 2.38 times in 24 points |
| d1 | about 0 | −3e-9 to +5e-10 | W102 and W126 continued in a line or as an exponential |
| S2 | not a PASS (r above 0.1 or negative) | | d1 above |
| T | PASS, \|d3\| about 1e-11 | 1e-12 to 4e-11 | r 0.0725 at W126, W102's 0.006 |
| e320 = Δ∞ − Δ(320) | +1.5e-10 | +1.0e-10 to +2.0e-10 | the walk's column says +1.54e-10 |
| time | M′ 256 and 384 1 h 40 min, M′ 512 about 2.6 h | 1.5 to 7 h in all | W126's check, times (512/384)³ on 18 threads |
