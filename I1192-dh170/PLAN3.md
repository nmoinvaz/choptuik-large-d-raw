# I1192 plan 3: the step envelope's downstream effect (written 08:0x UTC 5 Dec, before the comparison runs)

t5's decision (hc, after the crossing nodes): the dd rows' err from D 35.353229 to 40.020065 becomes a step envelope
(7e-15 extrapolated, 6e-15, 4e-15, 3e-15, then 2e-15), no Delta shifted. Measure what it does downstream before anything merges.

## What reads err

- hp/dd_fits_mp.py and hp/dinf_budget.py read data/delta_dd.csv's Delta_hi and Delta_lo only; hp/planted_dinf.py and
  planted_dinf_w67.py draw noise along dinf_budget's row list and read no err (grep for err and weight: no match).
  Expected: Delta_inf centre, range and bar unchanged to the last printed digit.
- hp/track_c.py reads data/delta_all.csv and fits the 1/n series to the rows up to D 245.64; its input hash (series_input) moved
  in the first update_delta run, so it reads err (or a column that moves with it). Expected: the series rows move; by how much is
  what this plan measures.

## Runs and bars (written now)

1. dinf_budget.py on a clean copy of origin/main 817c6fa4 (base-main-1192) and on the branch worktree, same machine, nice 10.
   Pass: the two logs are identical line for line, apart from the seconds in parentheses. Control that it can fail: the same run on a
   copy of the branch's hp/ whose data/delta_dd.csv has one row's Delta_lo moved by 1e-9 (D 30.05), which must change a line.
2. check_numbers.py on the branch (rows rebuilt by update_delta.py on raw-pinned-d50000): any FAIL is reported with its line.
   check_numbers.py --selftest: exit 0, every mutation rejected.
3. update_delta.py: exit 0; the rows that changed in delta_dd.csv, delta_all.csv and delta_err_terms.csv are exactly the 48 dd rows
   of D 35.353229 to 40.020064 (6 + 16 + 13 + 13), and only in err, err_kind and the terms columns; no Delta moves.
4. data/delta_series.csv (track C): old against new, value and E of the limit row (D inf) and of the rows at D 250 and 300.
   The series' E is an estimator range (fit spread), not an enclosure; a move of its centre is reported against its own E.
5. err_classes.py check: no problem beyond the 12 inherited C3 citations of ladder_record.py (fixed on wip/i1098-d50000, not here).
