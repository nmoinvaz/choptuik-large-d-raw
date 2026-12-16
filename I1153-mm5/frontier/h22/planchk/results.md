# planchk results (06:33 UTC 2026-12-16): the stored-plan check failed, the own-plan runs were not made

Command (t5 m393 item 2; factor 10 from m394), venv-1294, `cd ~/Source/choptuik-i1294/hp` (55e8acb2e), P = 6, `--sigma 7 --tilt --match valley --plan stored --check_only`. rii.py logs each run's |F| and writes no jsonl (--check_only returns before the row); the numbers are in `<Wn>_stored.log` and `commands.txt`.

| State | Walk record's final \|F\| (venv of its solve) | \|F\| on the stored plan, this check | Ratio | Factor-10 check |
|---|---|---|---|---|
| W40 (D 3.00965625) | 8.859e-28 (venv-1274) | 6.636e-26 | 74.9 | FAIL |
| W41 (D 3.009625) | 4.908e-27 (venv-1294) | 8.786e-25 | 179.0 | FAIL |
| W42 (D 3.00959375) | 7.811e-28 (venv-1294) | 3.227e-25 | 413.1 | FAIL |

For comparison, the bench's W37 state (record 9.176e-28, venv-1274) gave 3.264e-27 on venv-1294: ratio 3.56. The three ratios here grow with the point (W37 3.6, W40 75, W41 179, W42 413), and W41/W42 were solved on venv-1294, the kernel that evaluates them here, so the kernel change does not explain the ratios. The values are 1e-26 to 1e-24, 12 to 14 orders below the 1e-12 of a wrong chart.

run_planchk.sh stopped after the three stored runs, as ordered ("stop and report"). The three `--plan own` runs (about 15 s each) were not made. Own-plan step counts from the walk records (not printed by rii.py): W40 2382, W41 2385, W42 2473, against 2431 stored.
