# criteria_fits_amendment1.md: #1203 step 4, amendment 1 to criteria_fits.md

Written 2026-12-06 00:41 UTC (clock), before any fit ran on the real table and before any planted truth ran.

## What happened

After D 3.0625's roots were accepted I wrote the table (`fit_gamma.py table`, `fits/table_gamma.csv`, 9 points, inputs' sha256 in its last three rows, `fits/table.txt`),
ran `selftest` and its two mutations (as stated), and launched `planted` and its two controls at 00:39:49 UTC (`fits/run_planted.sh`, `fits/launch.txt`).
All three died in about 4 s, rc 1, in `read_table`, before any fit: `ValueError: could not convert string to float: '#sha256'`. The table `table` writes ends with three `#sha256` rows,
and `planted` and `real` read the table with a reader that did not skip them. No gamma was fitted and no planted draw was made.
Cause on my side: the smoke tests of `planted` and `real` (made-up data, disclosed in criteria_fits.md) used a table written by hand, without those rows, so the path `table` to `planted` to `real` was never run end to end.

## The change

`read_table` in `fits/fit_gamma.py` now skips rows whose first field starts with `#`, and exits 1 unless the eps are the nine of the criteria (section 1) to 1e-12.
Nothing else changed: not the laws, variants, windows, tau, bars, seeds, planted truths, verdict rule or controls. The diff is the five lines of `read_table`.

| | sha256 |
|---|---|
| `fit_gamma.py` of criteria_fits.md | 6be0d075f66b0fd30388a4a3c5b07dcd9bff01536400c6bb435dc659b4838266 |
| `fit_gamma.py` of this amendment (every run from here on) | dcf71169019fba5de2e69b29d0571aa6f7225340c3cac416c2fd8ca6d93a9e15 |

## Control (must fire)

A table with the eps 0.075 row removed: `planted` and `real` both exit 1 with "read_table ...: eps [...] are not the nine of the criteria" (`fits/table_short_control_planted.txt`, `fits/table_short_control_real.txt`).
Rerun with the amended code: `selftest` rc 0, `selftest --mutate=tau0` rc 1, `--mutate=noneg` rc 1; the table written again is identical to `table_gamma.csv` (cmp).
`table --mutate=gamma` (rc 1, "gamma != 1/lam to 1e-15", `fits/table_mutate_gamma.txt`) was run with the code of criteria_fits.md and does not touch `read_table`.

## What was seen before this file

The table's nine values print in `fits/table.txt` and the CSV. No fit of them has run, and no planted truth has run. No real value has reached fit code: the planted run reads its anchors after `read_table`, which failed first.
The order of step 4 is unchanged: planted truths and their controls, then the real fit and its control.
