# I356-dh610: real-axis scan of the D = infinity perturbation map S(lambda) at M = 3 and 5 (#356, GAMMA.md 6.1)

Machine: dh610 (dh610-fedora, i7-12700), 4 processes at nice 10, OMP and OpenBLAS threads 1, 2026-12-02 23:42 to 2026-12-03 00:51 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/356. Code under test: `solver/inner_pert/first_order_hier.py`
`sch_lam` of choptuik-large-d at d029e318 (wip/old-tasks-3, on main 1d2e1a2a), venv-i1050 (python-flint 0.9.0, FLINT 3.6.0, numpy 2.5.4).
The background is the stored zero of `data/first_order_hier_M{3,5}_xi0.2.json` (xi1 0.2, rtol 1e-12).

Result: exactly two zero candidates at each M on lambda = 0.05 to 11.95 (steps of 0.1, 120 points per M), both sign changes of
det S, no point with rho < 1e-3, no pole. Refined by secant on det S:

| M | zero near 1 | rho there | zero near 2 | rho there | stored lambda* |
|---|---|---|---|---|---|
| 3 | 1.000000001 | 5.3e-11 | 2.006804459 | 3.8e-11 | 2.0068044594 |
| 5 | 0.999983818 | 5.3e-7 | 1.999668245 | 8.9e-8 | 1.999668509 (lam1 line) |

At M = 5 the zero near 1 is 1.6e-5 off the exact mode: the noise floor of M = 5's deflated jets (the checks log has rho 1.1e-6 at lambda = 1).

| file | holds |
|---|---|
| `lam_scan.py` | the driver: pilot, eval, refine, controls, report (docstring) |
| `plot_lam_scan.py`, `lam_scan.svg` | the graph |
| `scan.jsonl`, `lam_scan.csv` | the 240 evaluations (S, singular values, det, |r_H|, seconds), and the CSV of them |
| `refine.jsonl` | the four refined zeros |
| `logs/` | pilot, controls, workers, refinement, report |

Pilot (`logs/pilot_*.log`): the first criterion, 1e-6 on the singular values the checks logs print at lambda = 0.5 and 1, passed at M = 3
(5e-11 and 1.6e-9) and failed at M = 5 (1.2e-6 and 4.7e-7; `pilot_tol1e-6.log`, exit 1). The M = 5 evaluation is bit-identical on dh610 across runs
and at 1 and 4 threads (`repeat_check_t1.log`, `_t4.log`), so the gap is from the machine that wrote the logs, and it is not isolated.
M = 5 was then tiered at 1e-5 (`pilot_tol1e-5.log`, exit 0), a change made after the failure, not before. Its mutation, xi1 = 0.25, fails at all
four values (`pilot_mutate_xi1.log`, exit 1).

Controls on the stored evaluations (before the real candidates were read, except that the control prints the base count, 2 at each M):
- The planted factor written in GAMMA.md 6.1, (lambda - p) on row 1 of S with p = 3.10, 3.20, 7.77, **failed**: 8 and 9 candidates, not 5
  (`controls_poly_factor.log`, `controls_poly_factor_rerun.log`, exit 1). All three planted zeros were found as sign changes; the extra
  candidates are rho < 1e-3 flags at lambda = 0.05 to 1.15, where the product of the three factors scales row 1 by 26 to 74 and rho is not
  invariant under row scaling.
- The bounded factor (lambda - p)/(1 + |lambda - p|), which vanishes only at p, was fixed after that failure, with the same pass rule (exactly three new
  candidates, one in each planted interval): **pass** at both M, five candidates (`controls.log`, exit 0).
- The mutation `--coarse` (every fifth point, rho test off) merges the pair at 3.10 and 3.20 and finds one new candidate: exit 1 as required
  (`controls_coarse.log`; `controls_coarse_poly_factor.log` is the same with the first factor).

`logs/failed_first_refine/`: the first refinement died when writing its record (a numpy bool in the JSON); rerun after the fix, same inputs.
