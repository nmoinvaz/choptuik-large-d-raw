# I363-sprite: the circle of complex amplitude for the multiplier S_1 (sprite2, 2026-12-22)

Machine: choptuik-sprite2 (Fly sprite, x86-64 Linux, 8 cores). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/363
Code: solver/inner_stokes/complex_amp*.py; the note is proof/P5_scope.md section 7.

`circle/`:

- `circle_M3_R2_N128.jsonl`, `circle_M3_R5_N128.jsonl`: the two circles that closed, one record per tuned point.
- `circle_M3_R10_N64.jsonl`, `circle_M3_R15_N64.jsonl`: the runs stopped by the time cap. The last record of R = 15 (x = 11.89) is another root.
- `S_late_M3_R*.npy`: S_1 on the 128 points of each closed circle.
- `old*/`: earlier solver versions, discarded; nothing in the note uses them.
- `patches/`: the task's commits; 0001 is the forecast, committed before any solve. `REPORT.md`, `TASK.md`, `*.log`: the report, the task and its logs.
- `review/`: the checks, the four mutations and the circle table rerun on a Mac with the scripts as merged.
