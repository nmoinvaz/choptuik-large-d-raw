# I361-modes-cut-sprite: the cut of the mode monodromy bounded after the head's resolvent, solutions 1 and 2 at D = infinity

Machine: choptuik-sprite1 (the runs), macmini-m5-pro (`rerun/`)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

The program is `solver/inner_conv/mode_cut.py`, the note `proof/A_all_modes_cut.md`. Float64 numerical evidence.

- `rerun/`: every row of `solver/inner_conv/data/mode_cut.csv` as main has it, one CSV and one log for each head, made
  after three small terms were added to the bound. `rerun/recut5.py` ran them.
- `checks/`: the nine checks and controls with the corrected program (choptuik-sprite4), exit codes in `rc`.
- `runs/`: the first runs, before those terms were added. Use `rerun/` for the numbers.
- `profiles/`: the stored log-norm profiles both read (`mode_cut.py logprofile`, 3 to 5 minutes each). `new_*`: solution
  2 with the proved decay 0.80; `old_D`: the older hypotheses, for `blocks`; `sol1c`, `sol1d`: solution 1 with slack
  1e-10 and 1e-14.
- `controls.sh`, `controls2.sh`, `rerun_blocks.sh`: the commands of the checks; `x/`: trial scripts of the task.
- `REPORT.md`: the task's report. Its numbers are the first runs'.

The centers are in I361-second-nk-mm5 (solution 2) and I361-modes/center (solution 1).
