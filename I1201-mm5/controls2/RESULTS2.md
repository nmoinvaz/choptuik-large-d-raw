# I1201-mm5/controls2: results (criteria: CRITERIA.md, raw commit b96bf562f, written before any run)

Code: branch `wip/i1201-controls`, `solver/lowd_law/` (`part2.py --mutate sigpow:a:s`, `make_control_tables.py`, `run_control.sh`,
`run_noerr_scan.sh`, `controls2_report.py`). Table: `tables/delta_table_added.csv`. Full tables: `report.md`.

## 1. What `--mutate noerr` does, and whether the verdict should flip

`noerr` sets every sigma to 1e-6 in the weighted fits and nothing else. Each LOO score is a sum of squares of weighted leave-one-out
residuals, so a common scale s on every sigma multiplies every LOO by s^-2. The rule compares two LOO scores by a ratio (finite <= 0.5 power).
A uniform sigma therefore cannot change the verdict: it is invariant by construction, and the control is **the wrong control, not a failing one**.
What it does change is the unweighted fit: all rows count alike.

Numbers (model C rows, `A/`):
- A1, invariance: the ratio at sigma 1e-6 against 1e-3 differs by 2.7e-5 (window 0.05), 4.8e-6, 7.2e-7, 3.9e-7, 2.7e-10 (0.7). **The registered
  bar of 1e-6 is missed at windows 0.05 to 0.1.** Cause: the scale cancels exactly, but the nonlinear families' theta search (float64 Brent, flat chi2 minimum)
  stops at a theta that differs by 1e-8 (P: LOO differs 2.7e-5; Q: 1.1e-4); F and L, linear, agree to 1.2e-7 and 1.9e-8. The ratio is 2.6e-4 against the rule's 0.5.
  A1's mutant (sigma proportional to eps) changes the ratio by 0.2 to 14: the check can fail.
- A2, weightings: 7 weightings x 5 windows = 35 cells (R, C, S, uniform 1e-6 and 1e-3, sigma proportional to eps and to 1/eps) all read **finite**.
  The finite/power ratio ranges 1e-7 to 1.3e-2 (the largest, 0.0129, is model C at window 0.05; uniform: 2.6e-4 there).
- A3, noise level: with the real sigmas only window 0.05 has the finite class at LOO <= 2n (R 1.27 n, C 0.81 n, S 0.20 n); window 0.1 is at 3.4 n (C), 2.8 n (S).
  Windows 0.2 to 0.7 have LOO/n of 1e4 to 1e7: both families misfit there and the cell word is a ratio of two misfits. (For arbitrary uniform sigma the "n" bar is
  meaningless, as the scale is arbitrary; the registered A2 test applied to those rows passes trivially.)
- Reading: the data prefer finite under every weighting tried; the ratio is the rule's quantity and the weight scale does not enter it. Not a statement about the
  noise: the report's sigmas set which windows fit at all.

## 2. Verdict-flip controls (same code, 3 seeds each; truth = the pipeline's best fit of each window, model C; noise sigma_C)

| control | seed | verdict word | cells finite / power / undecided | pass (registered B1) |
|---|---|---|---|---|
| truth P | 1 | power | 3 / 10 / 2 | PASS |
| truth P | 2 | undecided | 3 / 10 / 2 | FAIL |
| truth P | 3 | undecided | 3 / 10 / 2 | FAIL |
| truth finite | 1, 2, 3 | finite | 15 / 0 / 0 | PASS (3 of 3) |
| the real rows | | finite | 15 / 0 / 0 | |

- **B1 fails for P: 1 of 3 seeds reads "power"; 2 read "undecided"; none reads "finite".** The finite mirror reads "finite" on 3 of 3 with 15 of 15 cells, the real rows' pattern.
- Why the P control is "undecided": 10 of 15 cells read power (the bar), but the identification bar fails in window 0.2, where the control's P truth (K 5, theta 0.0607)
  is identified as power in 9 to 33 % of the plants (bar 90 %). The finite class's Q family (Delta0 + eps^q sum) contains the power law's shape when Delta0 is
  near 0 and q = theta, so at small theta Q ties with P: window 0.2, seeds 1 to 3, LOO P / Q = 2.84 / 2.75, 5.09 / 19.5, 1.33 / 3.85. The rule cannot separate P from Q there.
  The real rows' planted P at window 0.2 is 100 %, but its plant is a poor fit (LOO 1.7e11) of different K and theta (6, 0.0512), not the control's.
- B3, as registered, reads: "if B1 fails for P, the rule cannot return 'power' on data of these rows ... and 'finite' does not stand as a discriminating verdict". The premise
  is too strong: the rule did return "power" (1 of 3) and never returned "finite" on power-law data (0 of 3 words; at most 3 of 15 cells, all at window 0.05 or 0.1). The registered bar B1 is failed.
- Not registered, post hoc, said as such: in the one window where the real fits reach the noise level (0.05, model C) the real rows' best LOO / n is finite 0.81, power 62.4.
  The controls: truth P gives power 0.16, 3.2, 8.5 (finite class 1.1, 3.3, 3.5); truth finite gives finite class 0.065, 0.23, 0.90 (power 46, 83, 79). The real rows sit in the finite controls' range.
  At window 0.1: real finite 3.4, power 2.9e7; truth P: power 47, 8.2, 0.24; truth finite: 1.9, 0.29, 118 (finite), 2.9e7 (power).

## 3. Does "finite" stand

- By the registered criteria: **the verdict-flip control for power fails (1 of 3 reads power, 2 undecided)**; the finite mirror passes (3 of 3). So the word "finite" is not
  validated by a control of the path that must flip it. The README should not carry it as validated.
- What the controls do show (numerical evidence): no power-law control reads "finite" (0 of 3 words; 3 of 15 cells at most, against 15 of 15 for the real rows), and the real rows'
  cell pattern and window-0.05 LOO/n are those of the finite controls. The failure is the identification bar in window 0.2 (P versus Q at small theta), a limit of the rule, and its
  direction is toward "undecided", not "finite".
- Not tested: a power-law truth whose theta is not at the pipeline's fit (0.02 to 0.09 here); truths of K other than the fit's; noise other than sigma_C; seeds beyond 3.
