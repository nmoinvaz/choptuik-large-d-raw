# I1231-macm3d: resume of the stalled low-D lifts with a larger ks (D 4.25-5.75 at M 128, D 3.72-3.8 at M 192)

Machine: macbook-air-m3 (runner macm3, Apple M3, 8 cores, 24 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231
Order: t5, 2026-12-10 11:35 UTC (resume with ks from the fail_tails rule, M 128 with --jac=dd). Started 2026-12-10 11:39 UTC.

- Code: `hp/highm_check.py` of main df2c8e65d (sha256 9204bd539ac6) copied into the two worktrees that made the checkpoints,
  each original kept beside it as `highm_check.py.before_df2c8e65d`: `~/Source/choptuik-i1231m3b` (d43e1ef5, venv-macm3-i1231b,
  M 128) and `~/Source/choptuik-i1153m3` (8190f39e, venv-macm3-i1153, M 192). Nothing else of main is taken.
- `desk/ks_rule.md`: ks per point from t5's rule and the fail_tails table (I1231-macm3c). `desk/pred_*.md`: predictions, written before each start.
- `tools/run_point.py`: runs one lift under the stop rules (wall over 2x the prediction, RSS over 12 GB, a call above 1e-25 that cuts
  |F| by less than 10x); its self-test with a fake lift (`logs/selftest/`) fires each rule. `inputs/`: the starts, unchanged
  (M 96 from I1231-macm3b/inputs, M 160 from I1231-macm3/states, sha256 checked). `logs/`, `out/`, `states/`: as in I1231-macm3b.

## Run notes
- D 5.25 M 128 (pilot) ran at 8 threads. The M 128 chain (D 4.25, 5.5, 5.75) and the M 192 chain run side by side at 4 threads each.
- The first start of D 4.25 passed run_point.py a stop limit of 1000 s where it expects the prediction (limit 2x): a doubled limit. It was
  killed about two minutes in, before its first call ended; its log is not kept. The checkpoint is untouched (it is written only after an accepted step).
- D 4.25 M 128: the converged state of I1231-macm3b (|F| 8.1e-26, the floor at ks 200) was moved to the Trash and its checkpoint
  (I1231-macm3b/states/lift1231_D4.2500_M128_ckpt.npz, it 25) copied back, so that pass 2 resumes. Pass 1 stays skipped (its state exists).
- D 4.25: pass 1 is skipped (its p1 state exists), and then the lift reads its pass-1 record from the `--out` points file. A fresh `--out`
  has none (FileNotFoundError, first try, rc 1, 1 s). `out/lift_D4.25_points.jsonl` is seeded with the one pass-1 record (line 3) of
  I1231-macm3b/out/lift_D4.25_points.jsonl (M 128, F 2.5e-18, ks 200, 3 threads). The pass 1 -> pass 2 difference quoted for D 4.25
  is therefore ks 200 against ks 300, not a same-ks difference.
- D 3.75 M 192 was paused (SIGSTOP) at 12:04 UTC while D 5.5 M 128 ran its pass 2, so that the exact calls (347 s each beside the M 192 lane, against 200 s predicted) do not hit D 5.5's stop limit of 1600 s; resumed afterwards. D 3.75's wall counter in run_point.py runs through the pause.
- D 5.75: the same missing pass-1 record as D 4.25 (rc 1 in 1 s, log `logs/D5.75_try1_nopoints.log`); `out/lift_D5.75_points.jsonl` is seeded with the
  converged M 128 pass-1 record (F <= 1e-14, ks 200) of I1231-macm3b/out/lift_D5.75_points.jsonl, and the point is run after D 4.25.

## Results (t5's order of 2026-12-10 11:35 UTC)
M 128, `--jac=dd` (Delta(128) - Delta(96) from hi+lo, the estimator of the M-neighbour change; table err = kind dM of hp/data/delta_all.csv):

| D | ks | \|F\| | Delta(128) - Delta(96) | table err | tail_h | wall (pred) |
|---|---|---|---|---|---|---|
| 5.25 | 400 | 7.0e-31 | +4.45e-23 | 4.0e-12 | 1.7e-89 | 561 s at 8 threads (1100 s) |
| 4.25 | 300 | 2.2e-30 | -2.63e-15 | 5.2e-9 | 5.8e-35 | 781 s (500 s) |
| 5.5 | 400 | 2.9e-30 | -2.59e-24 | 1.7e-12 | 2.7e-97 | 1105 s (800 s) |
| 5.75 | 400 | 8.2e-30 | -5.48e-25 | 3.0e-13 | 9.3e-101 | 972 s (600 s) |

M 192, f64 Jacobian, ks 400: all six points were stopped by run_point.py's cut rule after two accepted calls, with damped steps (lam 0.016 to 0.5):

| D | \|F\| start | call 1 (lam) | call 2 (lam) | wall |
|---|---|---|---|---|
| 3.72 | 3.0e-11 | 2.97e-11 (0.25) | 2.38e-11 (0.016) | 407 s |
| 3.74 | 1.0e-11 | 1.05e-11 (0.5) | 5.25e-12 (0.031) | 418 s |
| 3.75 | 2.7e-11 | 2.70e-11 (0.25) | 2.02e-11 (0.031) | 685 s |
| 3.76 | 3.6e-11 | 3.59e-11 (0.25) | 2.69e-11 (0.016) | 427 s |
| 3.78 | 3.2e-11 | 3.23e-11 (0.125) | 2.83e-11 (0.125) | 423 s |
| 3.8 | 8.0e-12 | 8.00e-12 (0.25) | 5.99e-12 (0.125) | 418 s |

Reading of t5's rule: the monitor stops on any accepted call above 1e-25 that cuts |F| by less than 10x, not only on lam 1 steps (the reading used in
dh170c's D 5.0 round, #1231 comment of 10:48 UTC, which stopped on damped calls the same way). The M 192 stops are all on damped steps, so under a lam 1-only reading they would have run on.
The M 128 points never met the rule. States: `states/` (the converged M 128 states and the leftover checkpoints); the M 192 checkpoints stay in
`~/Source/choptuik-i1153m3/hp/data/lowD_states` (they were advanced by the accepted steps before each stop).

## D 3.72 M 192 at ks 1200, f64 Jacobian (t5's order of 12:41 UTC)
Start |F| 2.2e-11 (block 13). Calls (8 threads, alone, wall 716 s of the 4000 s limit, peak RSS 1.95 GB):

| call | \|F\| before | lam | \|dz\| | Delta | time |
|---|---|---|---|---|---|
| 1 | 2.20e-11 | 1 | 1.13e-8 | 3.466142309287590 | 129 s |
| 2 | 1.87e-13 | 0.0625 | 1.29e-8 | 3.466142309287568 | 279 s |
| 3 | 1.75e-13 | 0.0039 | 9.1e-8 | 3.466142309287565 | 303 s |

Call 1 cut |F| 118x. Call 2's step was cut to 1/16 and cut |F| 1.07x, so the stop rule fired at call 3's start (|F| above 1e-25, cut under 10x).
Pass 1 (to 1e-14) was not reached. Desk prediction (call 1 cuts 1e3 or more: missed, 118x; call time 350 s: call 1 was 129 s, calls 2-3 279-303 s).

## D 3.72 M 192, ks 1200, --jac=f64hg (t5's go of 12:54 UTC): refused by the kernel
fail_tails on the ckpt first: |F| 1.74e-13 in block 13 (first block 6e-20, the others 6e-22), tail_h 4.8e-14, tail_c 1.6e-21, ratio_h 0.980, reading horizon (fail_tails_ks1200.jsonl,
desk/pred_D3.72_ks1200_f64hg.md). The run ended at once (rc 1, 8 s, log `logs/D3.72_ks1200_f64hg.log`): `ValueError: block storage: horizon_dd is not supported (the large-D runs
use kfreeze, which block storage refuses)`, hp/src/python.rs:368. M 192 is above the dense limit (HP_DENSE_M_MAX, default 128; c016b932, in both builds), so it uses block storage.
No Newton call ran and the checkpoint is unchanged.

## D 3.72 M 160 -> 192 with a node at 0.9, ks 600, f64 (t5's order of 12:58 UTC): converged
Desk: fail_tails on the converged M 160 start has ratio_h 0.71 (ks 250) and 0.68 (ks 600), so the ratio 0.98 belongs to the unconverged M 192 state (`desk/pred_D3.72_node09.md`).
Lift from `inputs/lift1231_D3.7200_M160.npz` with the 13 nodes plus 0.9 (`tools/m192_node.sh`, `--renode_h=0.001`): re-node start |F| 3.9e-10, pass 1 converged in 2 calls, pass 2 floor 1.5e-28.
Delta 3.4661423092873025 + 7.325e-18, wall 363 s at 8 threads (predicted 2200 s), peak RSS 1.05 GB, ratio_h at 0.9 0.362 (`fail_tails_n9_M192.jsonl`), tail_h 4e-263.
Delta(192) - Delta(160) = +2.95e-19 (predicted 1e-16, range 1e-17..1e-15: missed, below range), table err 1.3e-9. Posted on #1231 (`tools/post_node9.py`, `desk/post_D3.72_n9.txt`).
The other five (`desk/pred_M192_node09_five.md`) run in two lanes (`tools/chain_node9.sh`).

## The other five with the node at 0.9 (two lanes of 4 threads, `desk/pred_M192_node09_five.md`): all converged
| D | \|F\| | wall (pred 700 s) | peak RSS | ratio_h at 0.9 | tail_h | Delta(192) - Delta(160) |
|---|---|---|---|---|---|---|
| 3.74 | 2.4e-28 | 782 s | 1.11 GB | 0.358 | 3.3e-266 | -1.30e-19 |
| 3.75 | 8.0e-29 | 589 s | 0.98 GB | 0.355 | 9.7e-268 | -4.38e-19 |
| 3.76 | 5.1e-29 | 547 s | 0.93 GB | 0.355 | 2.9e-269 | -6.30e-19 |
| 3.78 | 4.0e-29 | 641 s | 0.92 GB | 0.351 | 2.8e-272 | -6.29e-19 |
| 3.8 | 2.6e-29 | 333 s | 0.89 GB | 0.348 | 6.0e-275 | -3.66e-19 |
Predictions: all five converged (75% each), step 1e-19..1e-17 (all in range), ratio_h 0.3-0.5 (in range), RSS in range; wall 333 s at D 3.8 was below the range 400-1400. Table err 1.3e-9 (dM neighbours) at every D.
Posted on #1231 (`tools/post_node9.py`, `desk/post_D*_n9.txt`).
