# I366-path2-sprite: the second implementation of B_chain.md 17.6 (b5_path_review.py), its controls and a rerun on another sprite, #366

Machine: Fly sprites (x86-64 Linux, 8 cores), python-flint 0.9.0, FLINT 3.6.0, under `nice -n 10`, 2026-12-23. First run on one sprite 05:36 to 07:18 UTC,
rerun on another from 07:32 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/366

Write-up: `proof/B1_path_review.md` of choptuik-large-d. The records it quotes are in that repository, `solver/proof/b5_path_review_*.json`.

- the top level, `chain/`, `ctl/`: the first run's logs and records, development runs included (`flow_run1` to `flow_run4`, `label_run1` to
  `label_run4`; the final ones are `flow_final.log` and `label_final.log`); `forecast.md` was written before the first run.
- `rerun/`: the same commands again: `jobs.txt`, `par.txt` (each with its exit code and the wanted one), `par/` (the outputs), then `flow_box`,
  `jump_Kf`, `jump_box` and `ift`, each with its log and record.
