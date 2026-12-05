# I1176-dh170: proposed text for the series quotes

Machine dh170. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1176. Branch `wip/i1176-kf21b`.

The 56 qd rows now carry their kf 21 values (73.1 stays one-step), and `track_c.py real` fits 1405 rows
instead of 1403. The series moves (D 250: -3.9e-12, D 300: -5.6e-12, D 400: -1.7e-11; limit -8.4e-11). Source of every
number below: `hp/data/delta_series.csv` at the branch head, printed by `python3 hp/track_c.py real`
(`series_attribution/track_c_real.log`; HEAD's own output is `track_c_real_old.log`). Each ± is a spread over fit
choices (the hull `h` of the 19 used fits plus their scatter `s`), not a bound.

`proposed_quotes.patch` holds all the edits below. It applies with `git apply` on the branch head and leaves
`python3 check_numbers.py` at 2488 of 2488 and `--selftest` at exit 0 (checked on a scratch copy at 05:34 UTC).
On the branch itself the quotes stay as they are, so `check_numbers.py` fails on the lines in the first two rows
and nothing else.

## README.md and notes (quoted numbers)

| file:line | old | new | source |
|---|---|---|---|
| README.md:551 | 1.684955205953 | 1.684955205949 | delta_series.csv D 250, Delta |
| README.md:552 | ± 9.7×10⁻¹¹ at D = 250, 1.678171015420 ± 1.51×10⁻¹⁰ at 300 and 1.669658064122 ± 2.55×10⁻¹⁰ at 400 | ± 8.46×10⁻¹¹ at D = 250, 1.678171015414 ± 1.42×10⁻¹⁰ at 300 and 1.669658064105 ± 2.91×10⁻¹⁰ at 400 | D 250 / 300 / 400, Delta and E |
| README.md:553 | 1.6438937453 ± 1.92×10⁻⁹ | 1.6438937452 ± 3.05×10⁻⁹ | delta_series.csv D inf |
| notes/LARGE_D_WALL.md:625-628 | the table 1.684955205953 / 1.678171015420 / 1.669658064122 / 1.6438937453 with 9.7×10⁻¹¹ / 1.51×10⁻¹⁰ / 2.55×10⁻¹⁰ / 1.9×10⁻⁹ | 1.684955205949 / 1.678171015414 / 1.669658064105 / 1.6438937452 with 8.46×10⁻¹¹ / 1.42×10⁻¹⁰ / 2.91×10⁻¹⁰ / 3.05×10⁻⁹ | same |
| notes/LARGE_D_WALL.md:1535-1537 | copy of README.md:551-553 | the new text of README.md:551-553 | same |
| notes/QUADRATIC_FORMULA.md:260 | 1.6438937453 ± 1.9×10⁻⁹ | 1.6438937452 ± 3.05×10⁻⁹ | D inf |
| hp/parts_quoted.py:88-92 | looks for 1.684955205953 and 9.7e-11 | 1.684955205949 and 8.46e-11 | its selftest reads README.md:551-552 |

`check_numbers.py` already has the new constants on the branch (lines 3288-3337), so it fails on README.md:551-553
and notes/LARGE_D_WALL.md:625-628 and 1535-1537 until the table is edited.

## Stale on main, not checked by `check_numbers.py`

notes/LARGE_D_WALL.md:617-618 quotes `χ²/dof 0.24–2.7`, `2.8σ`, `rms 0.44σ` and `9.7×10⁻¹¹`. Main's own
`track_c.py real` prints 0.15-3.04, 2.85σ, rms 0.46σ and 9.97e-11 (`track_c_real_old.log`), so the lines were stale
before this branch. The branch prints 0.14-3.42, 2.74σ, rms 0.44σ and 9.59e-11. Proposed:

| old | new |
|---|---|
| (χ²/dof 0.24–2.7) ... at most 2.8σ (rms 0.44σ, at most 9.7×10⁻¹¹) | (χ²/dof 0.14–3.4) ... at most 2.7σ (rms 0.44σ, at most 9.6×10⁻¹¹) |

The central fit's name differs: main prints `1/(D-2) K20 D10`, the branch `1/D K14 D20`. Neither line names it.

## Other numbers that move and are quoted nowhere in a checked line

| quantity | HEAD | branch |
|---|---|---|
| D 245.64 Delta | 1.68567635088704 ± 9.28e-11 | 1.68567635088409 ± 8.09e-11 |
| D 255 Delta | 1.68415825932906 ± 1.03e-10 | 1.68415825932472 ± 8.95e-11 |
| D 259.5 Delta | 1.68346700863835 ± 1.07e-10 | 1.68346700863388 ± 9.43e-11 |
| limit scatter s | 1.12e-9 | 3.27e-11 |
| slope Delta_1 range | 10.374512 .. 10.375305 | 10.375275 .. 10.375286 |
| #313 track C minus chain_fit at D 215 | +5.91e-13 | +1.16e-12 |
