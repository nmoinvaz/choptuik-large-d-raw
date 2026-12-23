# I364-labrev-sprite: second implementation of the M = 3 label flow of Lemma J1 (review of #364)

Machine: Fly sprite (x86-64 Linux, 8 cores), headless run for t5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364
Code: `solver/proof/j1_labelflow_M3_rev.py` on branch `wip/i364-labelrev` (python-flint 0.9.0, FLINT 3.6.0); note: proof/J1_flow_M3_review.md.
The author's records are in `../I364-labelflow-sprite/` (`lf_M3_u<u*>[_box<b>].json`, `tube_x1.json`) and in
`solver/proof/b5_labelflow_path_u0.00919681.json` (M = 1). `run_final.sh` (with `run_sens.sh`, `run_mut.sh`) makes every file below but the
checks; `exit_codes_run.txt` and `exit_codes_checks.txt` have the exit code of each run. `prelim/` holds the runs of earlier versions of the code (same method, a cruder
tube term and a frame with the balls of V and Lambda): their numbers agree with the final ones and are not quoted.

- `derivation_before_reading.md`: the derivation of Part 1, written before the script or section 1 and 6 of the note was read.
- `rev_M3_u<u*>.json|log`: the flows from z1 = 5.042898757493765e-4 at u* = 0.0045, 0.0072, 0.00855 (`--compare` the author's json).
- `rev_M3_u0.00855_box<b>.json|log`: the real box x +- b of the four parameters, `--tubefac` 1e5 (b = 1e-9) and 1e7 (1e-7) times the centre's tube.
- `rev_M3_u0.00855_z1_1e-4.json|log`: the flow from z1 = 1e-4; `rev_p4.json|log`: `p4 --a=<z1 = 5.04e-4 flow> --b=<z1 = 1e-4 flow>`.
- `rev_eps_M3.json|log`: lemma L's Groenwall bound (`eps --z1=5.042898757493765e-4,1e-4`); `rev_rho_tube_M3.json|log`: `rho --M=3`.
- `rev_M1_control.json|log`: `--M=1 --ustar=0.00919681 --z1=0.0005 --rp=0.141 --control=b5_labelflow_path_u0.00919681.json`.
- `mut_<none|dropP|stiff|gen>.log`: the short path u* = 0.0072, z1 = 4.524881427043898e-3 against `../I364-labelflow-sprite/tube_x1.json`.
- `check_M3.log`, `check_M1.log`, `check_M3_mut_model.log`, `exit_codes_checks.txt`: `check`, its mutation, and the p4 mutation.
- `sens/`: the short path at the centre, over the boxes and at 16 points of the boxes; `sens/sens_<b>.log`: `sens` (the points lie in the box balls).
  `sens_long/` (`run_sens_long.sh`): the long path (panels of 4) at x + 1e-7 e_k, against `rev_M3_u0.00855_box1e-7.json` and `tail/`.
- `sigma/` (`run_sigma.sh`): the point runs with pieces of 0.01 in U for U > 1000, the source of the fine-piece Sigma of the note.
- `tail/`: u* = 0.00855 with panels of 4 and `--dump_tail=1800`: Theta's centre norm against its enclosure norm on the pieces past U = 1800.
- `tube_box_short.log`: the short path over +-1e-9 with the tube lemma S proves over the box (`--tube=box`): refused, exit 1.
- `forecast.md`: forecasts of the runs and their scores.
- `table.log`: `table --raw=. --auth=../I364-labelflow-sprite` (the tables of the note).
