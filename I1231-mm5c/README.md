# I1231-mm5c: low-D lifts, round 3 (two M 384 points that round 1 logged as failed)

Machine: macmini-m5-pro (Apple M5 Pro, 18 cores, 48 GB, arm64). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231

Order: t5, 2026-12-10 07:59 UTC. Same build, driver and stop rules as round 2 (`I1231-mm5b/`): main b99932915,
`~/Source/choptuik-main-lift2` (uv venv, its own hpkernel, no `PYTHONPATH`), `tools/` from `I1231-dh370b/tools/` (the
`lowD_dd.dname` version; `grep -c "lowD_dd.dname" tools/lowd_lift.sh` prints 2), 5 threads a lane, final pass accepts 1e-25
and stops at its floor (`--accept=1e-25 --floor_ratio=0.1`).

Written 2026-12-10 08:00 UTC; lanes started 08:00:57 UTC, before the lanes start.

## Why these two points

dh370's round 1 (`I1231-dh370/`) logged D 3.0875 and D 3.08125 as failed at M 384 although they reached |F| 1.2e-28 and
1.4e-28, far below the 1e-25 acceptance. Round 1's lift code had no floor-acceptance rule.

## Inputs

- `inputs/lift1231_D3.0875_M384_fail.npz`, `inputs/lift1231_D3.081250_M384_fail.npz`: dh370's last M 384 states, copied
  byte for byte from `I1231-dh370/states/` of origin/main (`cmp` against `git show`). Their meta holds D, M, nodes (19,
  0.000313 to 0.95), kt, kc and ks, and **no `segs`**. The lift does not need them: `highm_check.py lift` plans every
  pass from the state itself (`s.plan(zh, zl, 1e-30, 0.05)`), and reads a start's `segs` only for `--nodes` re-noding.
  The plans are stored in dh370's `lift1231_p1_*_M384.npz` and `*_ckpt.npz` (neither used here).
- `inputs/lowDhm_x0.000313-0.95_D3.0875_M320.npz`, `..._D3.0812_M320.npz`: the M 320 states, for Δ(384) − Δ(320). Not
  in the queue.
- `inputs/list.txt`: 3.0875 then 3.08125, each "384,512".

Command (two lanes):

    PY=~/Source/choptuik-main-lift2/.venv/bin/python HP=~/Source/choptuik-main-lift2/hp LANES=2 THREADS=5 HOURS=60 bash tools/lowd_lift.sh <raw clone> I1231-mm5c

The machine is not idle: round 2's D 3.045 M 512 (5 threads) and D 3.05625's last Newton step run beside these two lanes.

## Predictions

Written before any lift of this round has run. A miss is reported, not explained away.

1. M 384 is accepted at the floor within 2 Newton calls of the start. I expect one call per pass: the start |F| is
   already below tol1 (1e-14) and below the 1e-25 acceptance, so each pass takes its last step and ends converged.
   Time for the M 384 lift: 6.5 ks (range 5–9 ks), from round 2's M 384 Newton steps (2.5 ks in pass 1, 3.0 ks in
   pass 2) and its 0.9 ks timing step.
2. |Δ(384) − Δ(320)| lies below the table's err of the row (`hp/data/delta_all.csv`, `err` of the M 320 row, kind `dM`):
   7.0e-12 at 3.0875 and 2.1e-11 at 3.08125. That err is the M 256 → 320 step. The table also holds the provisional
   pass-1 M 384 rows of these two points (`delta_dd_lowD.csv`, from dh370's pass 1), so the check is not independent of
   them: they give −2.6e-14 at 3.0875 and −7.2e-14 at 3.08125. I predict pass 2 moves each by less than 1e-15 from those.
3. M 512 converges within the 40 h cap (144000 s) on both points, as D 3.0625's did (28.9 ks, pass 1 18.4 ks). Time
   per M 512 lift: 29 ks (range 20–40 ks).
4. |Δ(512) − Δ(384)|: 3e-16 at 3.0875 (range 3e-17 – 3e-15) and 9e-16 at 3.08125 (range 9e-17 – 1e-14). Basis: at D
   3.0625 round 2 gave 8.7e-13 for 320 → 384 and 1.1e-14 for 384 → 512, a ratio of 1/80, applied to the two predicted
   384 − 320 values above, with a factor of 10 either way.

## Files

- `out/lift_D<D>.jsonl`, `_points.jsonl`, `.log`: records and solves; `states/`: converged states; `run.log`, `push.log`.
