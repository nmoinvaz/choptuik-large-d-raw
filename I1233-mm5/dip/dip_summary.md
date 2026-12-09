# Dip: plant pass items (criteria section 8), as registered

Truth: c0 1.6, peak D 3.75178, peak value 1.755579. A truth is inside when it lies in the min-max over the 24 choices of every seed.

| run | choices | n | c0 range | c0 inside | peak D range | inside | peak value range | inside | LOO rms in sigma, median | at most 2 |
|---|---|---|---|---|---|---|---|---|---|---|
| none | 48 | [3, 4] | 1.45011 to 1.52598 | False | 3.58826 to 3.63833 | False | 1.75589 to 1.75605 | False | 2.95e+12 | False |
| noweights | 48 | [3, 4] | 1.54103 to 1.57761 | False | 3.61248 to 3.61494 | False | 1.75724 to 1.75728 | False | 0.00397 | True |
| scramble | 48 | [3, 4] | -1.32589 to -0.234594 | False | no peak | False | no peak | False | 2.95e+12 | False |

# Dip: the real rows, as registered (spread over the choices: n-1, n, n+1 of the rule, floor, D 3.028 at M 320 or 384, with or without the six M 384 rows)

- rows 50, D 3.02 to 4.5; n chosen by the rule: [3, 4]
- LOO at the rule's n (3), floor 1e-16, M 384: rms 5.98e+12 sigma, absolute rms 0.0287, max 0.0883 (max 4e+13 sigma)
- c0 1.37568 to 1.47338; peak D 3.75106 to 3.7545; peak value 3.4665 to 3.46711
- degree-8 polynomial in sqrt(D - 3) of lowD_formula.py on Ecker's table to D = 4: c0 1.7524, peak D 3.75578, peak value 3.466772

# Post-hoc: fits at fixed n (no pass rule; floor 1e-16, M 384, all rows). The three plant seeds agree to every digit: model error, not noise, sets these.

| n | cond | plant c0 | plant peak D | plant peak value | plant LOO abs rms | real c0 | real peak D | real peak value | real LOO abs rms | real LOO rms in sigma |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 8.6e+02 | 1.45011 | 3.61921 | 1.755893 | 1.70e-02 | 1.37568 | 3.7545 | 3.46689 | 2.87e-02 | 5.98e+12 |
| 4 | 1.0e+04 | 1.49959 | 3.59007 | 1.755931 | 1.14e-02 | 1.43298 | 3.75215 | 3.466497 | 2.20e-02 | 1.11e+13 |
| 5 | 1.6e+05 | 1.64468 | 4.34017 | 1.762067 | 2.61e-03 | 1.61972 | 3.75724 | 3.46686 | 6.90e-03 | 3.52e+12 |
| 6 | 1.4e+06 | 1.65023 | 4.38021 | 1.762993 | 2.58e-03 | 1.70182 | 3.75559 | 3.466766 | 1.77e-03 | 3.45e+11 |
| 7 | 1.7e+07 | 1.60145 | 3.59902 | 1.755794 | 1.17e-03 | 1.71844 | 3.75573 | 3.466772 | 9.08e-04 | 2.00e+09 |
| 8 | 2.1e+08 | 1.58124 | 3.59895 | 1.755795 | 3.87e-04 | 1.72148 | 3.75572 | 3.466772 | 8.40e-04 | 2.52e+09 |

The leverage H_ii of the weighted fit exceeds 1 from n = 9 (cond 2e9): `la`'s covariance is not accurate enough there for the LOO formula, so the LOO rms is inf (max H_ii in dip.json, orders_*).
