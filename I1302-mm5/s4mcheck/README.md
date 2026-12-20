# I1302-mm5/s4mcheck: the M′ check of stage 4's re-noded W102 (M′ 256, 320, 384 on the new nodes)

Machine mm5 (Mac mini, M5 Pro, 18 cores, 48 GB). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1302.
Written and pushed before any run of `mcheck4.sh`.

Code: main 3f572526 (worktree `~/Source/t5-1302s4m`). Kernel: `~/Source/venv-prab-M`, as for `I1302-mm5/w66r384`.
Every run is at nice 10.

## Why

Stage 4's seed (raw `I1302-dh610/stage4/seed/`, F763) is W102 with node 0.005 deleted, solved at M′ 320. Its Δ lies
3.1e-11 from W102's M′ 384 Δ on the old nodes. It lies −1.99e-11 from the old nodes' Δ∞ estimate (2.026831771124191,
F762), while W102's own M′ 320 Δ lay −2.47e-10 from it. So either the new nodes carry a much smaller M′ 320 error, or
their error is of another size and sign. This check measures it, and it checks that both node sets extrapolate to one Δ.

## Steps and bars (`mcheck4.sh`)

1. The seed's state (`I1302-dh610/stage4/seed/w102s4_D3.007719_M320.npz`, raw 3b4b1c56f) must have sha256
   6da38561…1fde47.
2. `resample_tilted.py` to M′ 256 and 384: every gate passes. Then one smoke call (`--it_max 0`) at M′ 256: |F| finite and
   below 1, or stop.
3. pilot.py solves both with stage 3's flags (M′ 256 at 6 threads and M′ 384 at 8, at once, at most 14 h each). Each is
   compared with the next M′ (`--compare`, as in `I1302-dh610/stage3/mcheck/`).
4. `seed_score.py` with the seed's record as M′ 320: its bars S1 and S2, as for stage 3's checks.
5. Bar C (`dinf_check.py`; its control `--mutate` moves the old value by 1e-10 and must exit 1): the Δ∞ estimate here
   lies within 5e-11 of the old nodes' 2.026831771124191297324418. A failure means one of the two extrapolations does
   not hold, and the walk's error column cannot be read from either.

## Forecasts (written before the run)

| quantity | forecast |
|---|---|
| S1 | both converge, \|F\| 1e-28 to 1e-26, 1 to 2 Newton calls each |
| S2 | PASS |
| e320 = Δ∞ − Δ(320) on the new nodes | +2e-11, within a factor 3 (+7e-12 to +6e-11) |
| C: Δ∞(new) − Δ∞(old) | below 1e-11 in size |
| time | M′ 256 about 1 h, M′ 384 about 2 h |

If e320 is near +2e-11, stage 4's `e320_estimate` column (−2.6e-10 to −5.9e-10, from the old nodes' checks) overstates
the walk's M′ 320 error by more than 10 times, and has the wrong sign.
