# I366-exact-sprite: Theorem B(1) at u* = 0.00919681, the exact flow and continuity

Machine: choptuik-sprite3, 2026-12-23.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/366
Code: `solver/proof/b5_labelflow.py`, `b5_flow.py --cont`. Note: `proof/B_chain.md` 17.

- Top level: the runs' logs and records, the forecasts and the agent's report (chains A, B and C, the scans and the controls `ctl_*`).
- `rerun/`: the coordinator's rerun of chain C from the stored inputs with 14 controls (`summary.txt`, `jobs.txt`). `cmp.py`: every number equals the stored record's; only the times differ. `bounds` exits 1, as `B_chain.md` 17.5 says.
- `rerun2/`: controls with lemma S's radius at 0.143, and the coarse flow after `b5_flow.py` got its check of the record.
