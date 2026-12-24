# I360-cut2-macm3: centers, logs and table of the second program for the solutions with M harmonics, M = 1 to 25

Machine: macm3 (macbook-air-m3, Apple M3, 24 GB, macOS), one thread, python-flint 0.9.0, FLINT 3.6.0.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/360

Program: `solver/inner_conv/nk_cut_second.py`, run on branch `wip/i360-cut-second` (on `wip/i361-convergent` as of
6457dee42).

- `nk_cut_second.csv`: the table, as committed.
- `centres_table/`: centers and `verify` records behind that table (block powers 60).
- `centres/`, `centres60/`, `try*`: earlier trial runs, not behind any quoted number.
- `table.log`, `table_repro.log`, `verify_M9.log`, `ctl_*.log`, `model*.log`, `compare*.log`, `doc_commands.log`: the
  runs, controls and comparisons. `$SCRATCH` stands for a temporary folder.
- `forecast.md`, `verdict_M9.md`, `REPORT.md`: forecasts with scores, the verdict written before the comparison, the
  report.
