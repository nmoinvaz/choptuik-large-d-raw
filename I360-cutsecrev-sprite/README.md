# I360-cutsecrev-sprite: logs of the independent review of nk_cut_second.py (#360, P2 and P3)

Machine: Fly sprite, x86-64 Linux, 8 cores, python-flint 0.9.0, FLINT 3.6.0, numpy 2.5.4.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/360

Branch `wip/i360-cut-second-review`, from 2e8b3c26f. Commands are in proof/A_cut_second_review.md section 7 and in
REPORT.md of the branch's handover. Files:

- `forecast.md`: my derivation of the bounds (task 1) and the forecasts with their scores.
- `run1_table.log`, `fresh_table.csv`: `nk_cut_second.py table --Ms 1,3,5,7,9,11,13 --probe 3` from no stored center.
- `run6_table_15_25.log`, `fresh_table_15_25.csv`: the same for M = 15 to 25.
- `run2_controls.log`: the seven controls of the program at M = 9.
- `run3_columns_M9.log`, `run5_ownM.log`, `run7_columns_M25.log`: own checks (`y0`, `original`, `deriv`, `columns`).
- `run4_faults.log`, `faults/<name>.json`: the 26 faulty copies and what caught them; `effects.jsonl`: Z, Y0, radii of the uncaught.
- `run5_selftest.log`, `final_*.log`: the selftest and the final reruns with exit codes.
