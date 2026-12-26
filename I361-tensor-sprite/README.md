# I361-tensor-sprite: modes of tensor type (gravitational waves) on the echoing solutions 1 and 2

Machine: a cloud machine (x86-64 Linux, 8 cores), 2026-12-26. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

- `REPORT.md`, `TASK.md`, `forecast.md`: the report, the task and the forecast written before the table.
- `states/`: the background states of `solver/inner_conv/conv.py` (solution 1 at D = infinity, 10000, 2002, 1114, 500, 200; solution 2 at D = infinity).
- `run_all.log`, `counts.log`: every check and control of `solver/inner_conv/mode_tensor.py` with its exit code.
- `table1.log`, `table2.log`, `mode_tensor_run1.csv`: the two runs of the table (`solver/inner_conv/data/mode_tensor.csv` is the second).
