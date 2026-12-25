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
| full_run.py, env.sh | the full block (100, 81, 80), with its memory guard |
| full.log, full.json | the full block with the probe by direct sums: the record the join reads |
| full_run1.log, block_run1.npz, classes_run1.json | the first full run, stopped by an empty radius grid after its classes |
| full_run2.log, full_run2.json, classes_run2.json | the same classes, probe by FFT: two columns over by 1.0053 and 1.0041 |
| full_run3_stopped.log | started without MallocLargeCache=0 and stopped after a minute |
| probe_direct.py, probe_direct_*.log | the probe by direct sums on the full block, and its three controls |
| centre_36_m131.json | nk_point's centre after the step to harmonic 131 at 160 bits, sha256 5981245316894f4e... |
| join_run.*, join_a_centre, join_b_closing, join_c_control, join_e_*.log | nk_point at 160 bits, its control, the join and its controls (join_d_*: the join before the radius control was widened) |
| join_f_*.log | the join and its controls on full.json, the passing record |
| keep_full_classes.json, keep_full_block.npz | the full run's kept classes and block data (its inverse, 6.5 GB, is not stored) |
| run_final.*, polish_doc.log, centre48_doc.json, doc_1334_*.log | rechecks on the final code: the one-command polish and the probe's controls on it |
| compare_centres.py, compare_point.py and their logs | the two polished centres, and nk_point's old and new ones |
| REPORT.md | the report |
| ag_probe*, d_probe.py, self_*.log, standin_*, run36c.log | the probes behind the join's forecast and the wrapper's self-test |
| forecast.md | forecasts, written before each run |
