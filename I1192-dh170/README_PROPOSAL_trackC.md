# Proposal for t5: the 12 README-side values that move with the check envelope (#1192), written 2026-12-05 08:35 UTC

Not applied. The patch is `trackC_proposal.patch` (git diff against branch wip/i1192 eab6b69c, 4 files, 22 lines). I do not edit the
README. t5 applies it when the table is accepted.

Cause: the 48 dd rows between D 35.353229 and D 40.020065 carry the check envelope (7e-15 to 2e-15) in place of the constant 2e-15. Track C
(`hp/track_c.py real`) weights its rows by err, so its series fits move. The Delta values move in the 12th digit or not at all.

## The 7 distinct values (hp/data/delta_series.csv, input hash 3b4e8955ff717319 on main, 1dfd8f202ae8b466 on the branch)

| quantity | old Delta | new Delta | old E | new E | old text | new text |
|---|---|---|---|---|---|---|
| D 250 | 1.68495520594909 | 1.68495520594999 | 8.46e-11 | 8.54e-11 | 1.684955205949 ± 8.46×10⁻¹¹ | 1.684955205950 ± 8.54×10⁻¹¹ |
| D 300 | 1.67817101541395 | 1.67817101541483 | 1.42e-10 | 1.35e-10 | 1.678171015414 ± 1.42×10⁻¹⁰ | 1.678171015415 ± 1.35×10⁻¹⁰ |
| D 400 | 1.66965806410506 | 1.66965806410549 | 2.91e-10 | 2.58e-10 | 1.669658064105 ± 2.91×10⁻¹⁰ | 1.669658064105 ± 2.58×10⁻¹⁰ |
| limit | 1.64389374524677 | 1.64389374525816 | 3.05e-9 | 2.26e-9 | 1.6438937452 ± 3.05×10⁻⁹ | 1.6438937453 ± 2.26×10⁻⁹ |

Each E is a spread over fit choices, calibrated on planted functions (README's own sentence after the quote). It is not a bound.

## Where

| file | lines | what |
|---|---|---|
| README.md | 551-553 | the D = 250-400 bullet: three values and the limit |
| notes/LARGE_D_WALL.md | 625-628 | the table: rows 250, 300, 400, ∞ |
| notes/LARGE_D_WALL.md | 1535-1537 | the same bullet as the README |
| notes/QUADRATIC_FORMULA.md | 260 | the "track C" row: limit and E |
| notes/DD_PARTS.md | 83, 104 | historical, left as written |

## The 12 checks that fail on the branch before this patch (check_numbers.py, 2491 of 2503)

Seven in `proposed_readme` (check_numbers.py:3317-3324): the three values and three E's of D 250/300/400 as text, and the limit with its
E. Five in `series_rows` (:3340-3364): Delta and E at 250, Delta 300 and E 300, E 400, limit Delta and E. The patch edits both the text and
the checks' expected values, so the quote and the check change together. With the patch, `check_numbers.py`: see the result section
below. Main stays 2503 of 2503 (it has the old values and the old tables).

## Do the new values still agree with the other estimate of the limit?

The ladder Delta_inf is 1.6438937454 ± 3.0e-9 (logs/dinf_budget_branch_envelope.log; identical to main's log, since it reads no err). The
new series limit is 1.64389374526 ± 2.26e-9 (old 1.64389374525 ± 3.05e-9). They differ by 1.4e-10 (the ladder is quoted to 10 digits),
about 0.06 of the new E and 0.05 of the ladder's. Both ± are spreads over fit choices. The new series limit's E is the smaller; I did
not check which table rows the two estimates share, so this is not an independent check, and I did not rerun full solves at D 250, 300, 400.

## Not in the patch

`data/float64_audit.csv` (rebuilt from check_numbers.py by solver/proof/float64_audit_table.py, last in 6abfc6c5) lists the 12 checks'
quoted values at the old digits (rows of `proposed_readme` and `series_rows`). Nothing in check_numbers.py reads it, and I did not rebuild it:
it is a stale audit record after the patch until t5 rebuilds it.
