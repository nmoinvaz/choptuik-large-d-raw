# I361-second-nk-mm5: nk_second.py's block in double-double for the second solution at D = infinity (#361)

Machine: macmini-m5-pro (M5 Pro, 18 cores, 48 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361
Code: branch wip/i361-second-nkdd (solver/inner_conv/nk_second.py `--dd`, second_361_run.py).
Scripts here hold this machine's paths (env.sh).

| file | what |
|---|---|
| block_1334_final.log, block_3844.*, block_5734.* | the block class in double-double at rho 1/48 |
| mut_dfent.log, mut_norefine.log, mut_noterm.log | the three controls at n = 1334, each exit 1 |
| keep_keep.log, keep_read.log, keep_test.sh | a run that keeps its inverse and one that reads it back |
| first_f64.*, first_dd.*, first_state.npz, start_first.*, centre_361.json | the first solution on both paths |
| old_base.log, old_new.log | the float64 path before and after the change, byte for byte equal |
| dd_verify_1334.log, window_1334.log | the window classes with a small block |
| speed_1334.log, speed.py | three ways to form I - A DF at n = 1334 |
| mem*.py, memfoot*.log | memory per stage, and the footprint with MallocLargeCache=0 |
| y0_1334.log, y0.py | Y0 of the unpolished centre against the largest the radii polynomial takes |
| fbox.*, polish_all*, centre48*.json | the centre polished on the whole stored box; centre48_full2.json is the full run's |
| forecast.md | forecasts, written before each run |
