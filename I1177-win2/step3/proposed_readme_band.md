# I1177-win2: proposed README text for the band's rows (not applied; branch `wip/i1177-band-rows`)

Everything the README quotes here is in `notes/LADDER_BAND.md` and checked by `check_numbers.py` (the count in README 93 by the item "full solves with an error sum"; the rest by
`check_numbers.py --full`, item `ladder_fit_band`). I did not edit the README.

## 1. The count (README 93, the Values table)

The one edit the default `check_numbers.py` needs (`readme_rows_final.diff`; with it 2507 of 2507 pass, without it one item fails):

    - points below D = 4 to 3.044; 26 full solves, D = 250–5×10⁴
    + points below D = 4 to 3.044; 32 full solves, D = 250–5×10⁴

(26 + the two of #1177's rerun, D 259.0 and 259.903, + the pilot's three, D 255.055, 258.068 and 259.8994, + the held-out check at D 253.068.)

## 2. The kinds of computation (README 509–530): the chain bullet and a new bullet

After "(err_kind "weak pivot"), an envelope of that departure, an estimate, not a bound ([notes/LARGE_D_WALL.md](notes/LARGE_D_WALL.md), "The chain past the comparison frontier")." add:

    Between D 253.07 and 259.9 the 138 rows with that err are replaced, in the table, by the ladder fit's value (the next but one bullet) or, at
    D 253.068, 255.055, 258.068 and 259.8994, by a full solve; the chain's rows are kept in `hp/data/delta_replaced.csv`.

and after the bullet on the full solves, before the one on the 1/n series:

    - the ladder fit's value at 134 D of the chain's weak rows, D 253.21 to 259.899 (kind ladder_fit): the central of 12 analytic fits to the 22 full solves of D 250 to 2×10⁴ at that D
      (`hp/i1087/predict.py`). The error column is E of the fit, 7×10⁻²⁰ to 1.4×10⁻¹⁹ (err_kind "ladder fit"): the candidates' half range, times a factor 1.00
      calibrated on planted truths. It is an estimator, conditional on Δ analytic in 1/D between D 250 and 263. The nine full solves from D 253.068 to 267
      differ from it by 1.2 to 2.0×10⁻²², at most 0.5% of E ([notes/LADDER_BAND.md](notes/LADDER_BAND.md)). The one at the band's low end, D 253.068, was held out: its value
      and the bar |direct − fit| ≤ E were written before the run, and it came 1.21×10⁻²² from the fit, 0.09% of E.

## 3. The weak-pivot paragraph (README 748 to 751), one sentence after "the weak pivot's rises to 1.5 at the fold"

    The full system has no fold there (a full solve at D 259.903, 3×10⁻⁴ below D*, is smooth: [findings](findings.csv) F458), and the rows of D 253.07 to 259.9 are now the ladder fit's value or a full solve's.

## 4. The lines that stay true, listed so that nobody reads them as stale

README 17, 748, 1009 ("to D = 259.899", "rises to 1.5 at the fold") describe the chain and its envelope: they are checked against `delta_replaced.csv` and `delta_all.csv` together (`chain_reach`, `plot_solver_limits`), as the chain's own rows.

## 5. Not changed, for your decision

- `data/float64_audit.csv` counts the rows of each check of `CHECKS`: `ladder_fit_band` runs with `--full` and outside `CHECKS` so that the table is not out of date; moving it into `CHECKS` needs its entry in
  `data/float64_audit_inventory.json` (kind S, producers `hp/i1087/predict.py`, `hp/i1087/ladder_band.py`, `hp/export_delta_all.py`) and the rebuilt table (#1175), which I cannot make without the audit runs.
- About 20 scripts read the `chain_fit` rows of `delta_all.csv` (`hp/plot_big_picture.py`, `plot_conditioning.py`, `plot_echo_harmonics.py`, `chain_front.py`, `frontier_audit.py`, `lam_frontier.py`, `release_steps.py`, ...): they no longer
  see the 138 rows of D 253.07 to 259.9. Those checked by `check_numbers.py` and `plot_solver_limits.py` read `delta_replaced.csv` as well; the others are unaudited, and their figures are unchanged until they are regenerated.
- `make_all_values.py` (line 46) sums the Delta parts as `mpf(p)` of their csv strings, not of the exact doubles, so a `value` of `all_values.csv` is good to about 1e-16 only (seen at D 253.068: 1.68446246953138144682 against the table's 1.68446246953138140346). Not changed here; the table's Delta column is exact.
