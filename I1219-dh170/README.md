# I1219-dh170: the ladder_fit rows at D 2828.43 and 5656.85, where their Delta was evaluated (#1219)

Machine: dh170 (Fedora 45, i7-7700, 4 cores / 8 threads, 31 GB), run by the dh170 agent for t5. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1219

- `result.md`: the verdict with the numbers.
- `criteria.md`: the questions, the quantities, the pass rules and the controls, written before any computation on the rows; Amendments 1 and 2 follow the data.
- `scripts/`: `band_eval.py` (the band's rows re-evaluated at a chosen D by predict.py's real path), `band_diff.py` (T1/C1/H2), `shift_table.py`, `formula_gap.py` (T2/C2),
  `same_point_gap.py`, `check_rows.py` (Amendment 1), `direct_rows_dec_vs_f.py` and `tilted_dec_vs_f.py` (effects on #1206's inputs), `run_trace.sh`.
- `trace/`: every output (band_*.json the re-evaluations; T1_*, H2, C2, T2, check_rows*, c3_*, shift_*, same_point_gap, direct_rows_*, tilted_*, verify_* and err_classes_* the logs).
- Code: branch wip/i1219 of the code repository, 04f27ffc on c7a55e5f (`hp/i1087/band_check.py`, the `--verify` check and `--mutate=ladder_D`). Not merged.
