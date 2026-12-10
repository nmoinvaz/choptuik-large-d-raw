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
