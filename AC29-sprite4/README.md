# AC29-sprite4: the Larson-Penston solution continued in gamma to the Yahil family, 1 <= gamma < 4/3, at two precisions

Machine: Fly sprite (Linux x86-64, Python 3.14, python-flint, mpmath, scipy), 2026-12-11 06:53 to 09:15 UTC, code at main
780432ea plus the yahil_*.py files of `solver/harmony/larson_penston/` (now in main; copies of the versions run are here).
The results are summarized in notes/HARMONY.md, section "Larson-Penston to Yahil".

- `CRITERIA.md`: the criteria, written before the first run.
- `raw/A256_*.jsonl`, `raw/B384_*.jsonl`: the family at 256 bits / order 64 and 384 bits / order 96 (`yahil_continue.py`,
  `yahil_refine.py`), merged in `raw/A256_all.jsonl` and `raw/B384_all.jsonl`; `raw/*_end_m349525.jsonl`: the last point.
- `family_table.csv`, `family_table.md`, `AvsB.csv`: the table (`yahil_table.py`) and the two precisions' differences.
- `*.log`: the derivation, planted, comparison, controls, float64 check, limits and outer-integration runs.

Not pushed: the task text and the agent's report.
