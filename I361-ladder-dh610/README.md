# I361-ladder-dh610: raw output of the convergent-series ladders for solutions 3, 4 and 5 (task 361s3)

Machine dh610-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361 (also #1326).
Code: branch `wip/i361-conv-ladder`, tip 916bc9b1b, in choptuik-large-d (`solver/inner_conv/conv_ladder.py`, `conv_walk.py`,
`conv_seed.py`, `conv_start.py`). Run 2026-12-24 12:55 to 21:15 UTC.

`REPORT.md` is the report and verdict. `raw3.csv`, `raw4.csv`, `raw5a-c.csv` are the ladder rows that the repository's
`data/conv_ladder_raw.csv` merges; `ladder/`, `states3/`, `states4/`, `states5/`, `states5c/` and the `seed*.npz` hold the
states, `chain*.sh` and `*.log` the runs and their logs, `rows/` the center rows read from the full solver's states.
All numbers are *numerical evidence*.
