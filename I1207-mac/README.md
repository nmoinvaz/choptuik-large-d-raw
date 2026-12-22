# I1207-mac: gamma(D) on the cut formula's variable: the predictions of 2026-12-05, their score and the refit

Machine: t5's Mac (macOS, arm64), python 3.14, python-flint (256 bits for the first fit, 640 for the refit).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1207

## 2026-12-05: the predictions

- `gamma_cut.log`, `gamma_cut.json`: `cd hp && python3 gamma_cut_fit.py --json gamma_cut.json` at choptuik-large-d
  3437997b5 (branch wip/i1207-gamma-cut; that commit no longer resolves, main 6151b759 holds the script), data gamma_all.csv at 0ba3e99b (before
  #1203's runs), 64 s.
- Predictions (median of 18 fits, +- half their range, a spread over fit choices): gamma(3.05) 0.163266 +- 4.0e-4,
  gamma(3.1) 0.200477 +- 8.2e-4, gamma(3.2) 0.248606 +- 2.0e-4, gamma(3.3) 0.280712 +- 4.0e-5, gamma(3) 0.07 +- 0.13.
  Posted on #1207 (comment 7441207844) before #1203 reported any gamma on its grid.
- Checks: P1 (plant in class) and P2 (README's rational gamma formula as a plant) recovered within their spreads; P3 (D 3.7
  moved by 20 sigma) fires, max |r|/sigma 5.4.
- A first version imposed gamma(inf) = 1/2 by a point of sigma 1e-40, which made the 256-bit normal matrix singular; the
  constraint now eliminates c_0 exactly.

## 2026-12-22: the score and the refit (hp/gamma_cut_refit.py, branch wip/i1207-gamma-score)

- `repro_0ba3e99b.txt`, `.json`: the 2026-12-05 run repeated with main's script: the output equals
  `gamma_cut.log` and `gamma_cut.json` byte for byte.
- `gamma_largeD.jsonl`: gamma at the eleven D from 250 to 2000 (one record per D: lam, gamma, the determinants of the bracket), the
  input of `gamma_cut_refit.py table`. The refit gives them sigma 1e-20, a floor and not their error.
- `noise_probe.py`, `noise_probe.txt`: the rows' scatter about fits in 1/n, from which the dd and large-D sigma are taken. Run
  before any fit in the cut variable.
- `registered.csv`: hp/data/gamma_cut_refit.csv when the held-out predictions were registered, before the score.
- `final/`: every part and every control at the final script, `exit_codes.txt` first. `final/plants.txt` has each plant's recovered
  values at every target.
- `final/dd_parts_*.txt`: `dd_parts.py check` (exit 0) and its control `--mutate=fit_new` (exit 1), after
  gamma_cut_refit.py was listed among the readers of D.
- `first/`: the same parts as first run. `first/structure_first_rule.txt` is the run whose rule for readable orders was
  wrong (Delta's cut end read at n_s -26.4); `ratio_diag.py`, `ratio_diag.txt` show the cause: two over-long neighbouring fits
  agree on orders whose standard error exceeds 100%. Amendment A1 in the script's docstring is the correction.
- The prediction at D 3.00703125 and 3.00696875 was pushed at 2026-12-22 03:17:41 UTC (046270698), before main past ad96b298 was
  fetched at 03:17:45.
- `first/verify_mutate_cell_five_rows.txt`: the control as first run listed five rows, since under any mutation the plants skipped
  their held-out part. After the fix it lists the one altered row (`final/verify_mutate_cell.txt`).
