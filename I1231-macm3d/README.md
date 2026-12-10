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
