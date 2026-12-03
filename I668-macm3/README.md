# I668-macm3: #668 stage 1, the frozen E6 estimator's 35-plant run as CSVs, and the selftest after the rebase onto main

Machine: macm3 (MacBook Air M3, hc name macbook-air-m3), one process at nice 10, t5n's session. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/668

Source: `I668-rpi5/plants.json` (the 35-plant run of 2026-11-18, E6 as frozen at 43481472), read by
`solver/inner_amp/e6_plants_csv.py` on `wip/i668` (choptuik-large-d). No plant was rerun and nothing was estimated.

- `e6_plants.csv`: one row per plant (35): kind, node wf, far-end modulus R, far end P1, estimate, error, spread, noise on the
  two draw sets (547000+i, 668000+i), members counted of 17, and the C1, C3 and C3' verdicts recomputed with the frozen bars
  (0.02, 0.01, 0.01). The script exits 1 if its failure lists differ from the verdict stored in `plants.json`; its control
  `--mutate=c1bar` (C1 bar 0.03) exits 1.
- `e6_members.csv`: one row per plant and member (595): degrees, lp, equations in surplus nu, chi2, chi2/nu, whether the gate
  counted it, its zero and that zero's distance from P1.
- `selftest_E6_rebased_f290ba96.log`: `pade_farend_w.py selftest` after `wip/i668` was rebased onto main b5526afd (f290ba96):
  PASS, S1-S4 and the B-regression, each mutation firing.
- `e6_plants.svg`: E6's error and noise against the far end's modulus R, one marker per plant, from `e6_plants.csv`
  (`solver/inner_amp/plot_e6_plants.py`).
