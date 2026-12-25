# I89-fin-dh370: logs of the checks that close the gaps of the single-D review (#89)

Machine: dh370-fedora (Linux x86-64, python-flint 0.9.0, FLINT 3.6.0, numpy 2.5.4, one thread each, nice 19).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/89

Code: branch `wip/i89-finite-d-close` of choptuik-large-d, tip 3f9f13409, in `solver/inner_conv`. The records read are
in `I89-macm3` and the folders of `I361-box-*-macm3`; no record was rerun.

| file | what it holds |
|---|---|
| `run_all.sh`, `run_all.log` | the self-tests and their controls, `c_change_89.py` at D = 300, `--check` and its four controls (exit codes in the log) |
| `columns_pass.log`, `columns_mut.log` | `columns_89.py` at D = 300, six columns, plain (exit 0) and `--mutate=e101` (exit 1) |
| `columns_try.log` | the first run, four columns with 36 extra rows in the difference quotient (exit 0) |
| `planted_300.log` | `c_change_89.py --planted` at D = 300 (largest actual/bound 0.3182) |
| `check_final.log`, `baseline_check.log` | `--check` after and before the changes; they differ in the `m` text and the D = 300 box distance only |
| `cone_mut.log` | the point script with `--mutate=cone` (exit 1, fails at D = 300 only) |
| `point_new.log`, `csv_before.csv` | the regenerated CSV run and the CSV before it |
| `REPORT.md` | the report |
