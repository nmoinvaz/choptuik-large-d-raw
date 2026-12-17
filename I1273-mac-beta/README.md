# I1273-mac-beta: which law beta(D) follows toward D = 3, criteria registered before the fits, planted and real scores

Machine: mac (Apple M5 MacBook Air, the coordinator's). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1273
Code: choptuik-large-d branch `lowd/i1273-beta-forms` at 931f58db (on main 24822206) (`solver/lowD_beta_forms.py`,
`solver/plot_lowD_beta_forms.py`), venv-314 (Python 3.14.7, numpy 2.5.4, python-flint 0.9.0). Rows:
`hp/data/f1_beta_lowD.csv` of main at 5320ed8d.

- `criteria.md`: the six forms, weights, noise unit, scores, pick rule, how the two readings combine, and the planted
  tests. Pushed at 844d3afc before any form was fitted to a real row; amended at 3dfd662f (A1-A3) after planted runs
  of one and two data sets per plant, still before any real fit.
- `planted.log`: `lowD_beta_forms.py planted`, exit 0. Every plant is picked in 20 of 20 clean data sets in both
  readings, and in 18-20 of 20 with per-region noise (het). B1 (3e-7 at D 3.0155) changes nothing. B2 (6.2e-5 at
  D 3.0155, doubling every 0.002 toward D = 3) gives no pick in all 20 on all rows, and in R_hi the planted form in
  1-10 of 20 and otherwise no pick or a tie; never a wrong single pick.
- `ctl_swap.log`, `ctl_design.log`, `ctl_sigma.log`: the three controls, each exit 1.
- `real.log`: `lowD_beta_forms.py fit`, exit 0. No pick in either reading: every form has Q > 2 and Z < -2. Best:
  PW1 (Q 2.18, H 5.06 on D >= 3.0135). Also the reading m384 (rows of M >= 384 only) and the post-hoc form S1B
  (beta = b0 + c sqrt(e)(1 + a sqrt(e))), both outside the registered rule.
- `planted_m384.log`, `planted_posthoc.log`: the same planted test on the m384 reading, and with S1B among the forms.
  Both exit 1: on m384, planted PW gives PW1 alone in 2 of 20 (1 allowed), and planted S1B is picked in 17 of 20.
