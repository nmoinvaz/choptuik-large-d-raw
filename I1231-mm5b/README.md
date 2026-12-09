# I1231-mm5b: low-D lifts, round 2

Machine: macmini-m5-pro (Apple M5 Pro, 18 cores, 48 GB, arm64). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231

Round 1 is `I1231-mm5/`. Its lifts often ended "NOT converged" at |F| near 1e-28, because the final pass asked for 1e-28,
below the floor. Main's `highm_check.py lift` (4492bf59e) accepts 1e-25 in the final pass and stops at its floor
(`--accept=1e-25 --floor_ratio=0.1`, both defaults). Three points are redone with it.

Written 2026-12-09 19:50 UTC, before the lanes start.

## Build

- Code: main `b999329158fd` (contains 9d210bda2 and 4492bf59e), worktree `~/Source/choptuik-main-lift2`, a uv venv
  `.venv` (python 3.14.10, numpy 2.5.4, scipy 1.18.1, python-flint 0.9.0), `hp/build.sh` natively, fat LTO,
  `CARGO_INCREMENTAL=0`. Its time and memory are in the report on the issue, not here.
- The venv's own hpkernel is used. No `PYTHONPATH`, none of round 1's `site_i1129_port`.

## Command

    PY=~/Source/choptuik-main-lift2/.venv/bin/python HP=~/Source/choptuik-main-lift2/hp LANES=3 THREADS=5 HOURS=60 bash tools/lowd_lift.sh <raw clone> I1231-mm5b

- `tools/`: from commit 22b96a7f3 of this repository (`I1231-dh370/tools/`), which names a state by `lowD_dd.dname(D)`
  (six decimals when D has more than four: D 3.05625 is `..._D3.056250_...`). The copy now at `I1231-dh370/tools/` on
  origin/main is the four-decimal one again (overwritten by commit 1a2158c55); `I1231-dh370b/tools/` holds the dname
  version, byte for byte the same. Round 1's copy used `.4f` and would not find 3.05625's state.
- `inputs/list.txt`, in the lanes' order: 3.05625 (M 320 start, then 384, 512), 3.0625 (M 320 start, then 384, 512),
  3.045 (M 384 start, then 512). The start states are copies of `I1231-mm5/inputs/` (unchanged, byte for byte).
- Not rerun: D 3.04315 and 3.04335 (they stall at |F| near 1e-6 with tiny line-search factors, a different problem).

## Predictions

Written before any lift of this round has run. A prediction is checked against the run's `run.log` and `out/*.jsonl`.

Seconds per lift (3 lanes, 5 threads each, nice 10; the time cap per lift is 86400 s at M 384 and 144000 s at M 512):

| lift | predicted | basis |
|---|---|---|
| M 320 → 384 | 30 ks (range 20–45 ks) | converged M 384 lifts of round 1 on other machines: 21.4, 29.0, 38.1, 42.5 ks |
| M 384 → 512 | 85 ks (range 70–110 ks) | round 1: 72.6 ks at D 3.05; 101–104 ks at 3.0475 and 3.075 |

So D 3.05625 and 3.0625 take about 30 + 85 = 115 ks (32 h) each, and D 3.045 about 85 ks (24 h, nearest to the
critical point, so toward the upper end). With the final pass now stopping at its floor, no lift is expected to run to
its cap or to end "NOT converged".

Change in Δ, the change in the solved Δ, which is not an error bar. The table values quoted in the order (4.1e-10 at
3.05625 and 2.0e-10 at 3.0625; `hp/data/delta_dd_lowD.csv`, column `change_from_lower_M`) are the M 256 → 320 steps,
not M 320 → 384. The step 320 → 384 is not in the table at those two D.

| point | prediction | basis |
|---|---|---|
| 3.05625, \|Δ(384) − Δ(320)\| | 1e-11 (range 4e-12 – 3e-11) | notes/LOW_D.md: at D 3.05 the step 320 → 384 is 2.1e-11, 56 times below its 256 → 320 step; the step doubles about every 0.00625 in D |
| 3.0625, \|Δ(384) − Δ(320)\| | 5e-12 (range 2e-12 – 1.5e-11) | the same |
| 3.05625, \|Δ(512) − Δ(384)\| | 1e-13 (range 3e-14 – 1e-12) | the ratio 384 → 512 over 320 → 384 near D 3.045 is about 1/110 (6.7e-11 in the table, about 6e-13 in round 1's lifts: −8.1e-13, −7.7e-13, −6.6e-13 at 3.04355, 3.04375, 3.044375) |
| 3.0625, \|Δ(512) − Δ(384)\| | 5e-14 (range 1.5e-14 – 5e-13) | the same |
| 3.045, \|Δ(512) − Δ(384)\| | 6e-13 (range 4e-13 – 1e-12) | round 1's three points above, by their trend in D |

The order's bar is 3 to 10 times below the previous change. It gives 1e-12 – 3e-12 at 3.05625 and 5e-13 – 2e-12 at
3.0625, above my predictions above. Both are checked.

At 3.045 the previous change is the table's 6.7e-11 (M 320 → 384, T82-win), so the order's bar gives 7e-12 – 2e-11. Round
1's data put it near 6e-13, about 100 times below, so a value in the order's range would be a surprise.

Each lift also passes if the run's final |F| is at most 1e-25 (the new acceptance) and the lift stopped for that reason,
or at its floor with a stated floor.

## Files

- `out/lift_D<D>.jsonl`: one record per lifted M; `_points.jsonl` and `.log` beside it: the solves of both passes.
- `states/`: the converged states (`lift1231_D<D>_M<M>.npz`, pass 1 as `lift1231_p1_*`).
- `run.log`: the script's log (its first line names the HP checkout); `push.log`: the pushes.
- `build/`: the build log and the memory samples.

## Run record

- Build: 2026-12-09 19:48:35 – 20:06:44 UTC, 1088 s (18 min 8 s) wall; largest process 17.08 GB (`/usr/bin/time -l`), all
  build processes together 15.87 GB at the peak of the 10 s samples (`build/mem.log`); lowest free+inactive+speculative
  memory 22.0 GB. `CARGO_INCREMENTAL=0`, build.sh's `nice -n 2`, 18 cores. Kernel: `hpkernel neon multidouble neon`,
  multidouble 6.10.0.
- Lanes started 2026-12-09 20:07:21 UTC (`run.log`); the kernel line of each lift's log names
  `.venv/lib/python3.14/site-packages/hpkernel/_hpkernel.cpython-314-darwin.so`, built 2026-12-09 20:06 UTC.
- Before the start: `grep -c "lowD_dd.dname" tools/lowd_lift.sh` prints 2; `test_lowd_lift_names.sh` on this copy
  (HP, PY as above): ALL PASS, and its four-decimal mutant fails as it must.
