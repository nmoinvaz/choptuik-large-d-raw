# I361-361d200: the second certificate on [21/5000, 1/198], D from 200 to 240.1

surface-laptop-4 (Windows 11, x86-64), 2026-12-25 and 26. https://github.com/nmoinvaz/choptuik-large-d/issues/361

Method and results: `proof/A_all_box_second.md`, section 16.  The program is
`solver/inner_conv/nk_box_second_wide.py` of the main repository.

- `centre_hi.json.gz`: the center over [21/5000, 1/198] (`nk_box_second.py centre`).
- `box3/`: the records of the three new intervals.
- `rerun/`: three earlier intervals made again, and the mutation controls.
- `failed/`: the record of the first wide interval, which does not close (A_B of degree 3, `--pa=3`).
- `logs/`: every run.
- `scripts/`: what drove the runs on this machine.  `low.py` and `lane.py` run job lists at below-normal priority with one
  BLAS thread.  `gate.py` runs one interval in two jobs, so that the process never holds the big integer products, and
  lets one job at a time into its two heavy phases, to stay under 6 GB.  No bound changes: a reader reproduces a record
  with `nk_box_second_wide.py interval` alone.  The other scripts are diagnostics.
