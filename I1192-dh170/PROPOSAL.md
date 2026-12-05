# I1192 proposal: a step envelope for the err of the frozen dd rows (written 08:1x UTC 5 Dec; implemented on wip/i1192 on main 43e6751f, not merged)

t5's decision (hc, after the crossing nodes): the err of the frozen rows from D 35.353229 to 40.020065 is a step envelope over the
node intervals. No Delta moves. The code is `err_envelope_code.diff` in this folder (the same diff is wip/i1192's first commit).

## What was measured

c13(D) = Delta(kfreeze 13) - Delta(no cut), each a converged quad-double polish (B0: |F| <= 1e-50) from the stored state, by
`hp/freezing_cut_dd.py` over `hp/qd_window.py --mode full`. Table: `hp/data/freezing_cut_dd.csv` (copy: raw `rec_*.jsonl`).

| D | c13 | stored row's offset c13 - shift13 | old err | new err |
|---|---|---|---|---|
| 10.0 (unfrozen row) | -5.3056e-10 | 0 by construction | 1e-16 | 1e-16 |
| 25.0797 (unfrozen row) | -4.3879e-14 | 0 by construction | 1e-16 | 1e-16 |
| 36.0732 | -5.3092e-15 | -5.3092e-15 | 2e-15 | 6e-15 |
| 38.0204 | -3.0905e-15 | -3.0905e-15 | 2e-15 | 4e-15 |
| 39.0019 | -2.2607e-15 | -2.2607e-15 | 2e-15 | 3e-15 |
| 40.0201 | -1.5571e-15 | -1.5571e-15 | 2e-15 | 2e-15 |
| 47.0082 | +7.4061e-16 | +7.4060e-16 | 2e-15 | 2e-15 |
| 55.0351 | +1.2100e-15 | +1.2094e-15 | 2e-15 | 2e-15 |
| 60.3063 | +1.1845e-15 | +1.1879e-15 | 2e-15 | 2e-15 |

The old constant 2e-15 does not cover D 36.0732, 38.0204 and 39.0019 (`freezing_cut_dd.py --cover`).

## The new err, by D

| D range | err | err_kind | rows |
|---|---|---|---|
| [35.353229, 36.073229) | 7e-15 | check envelope extrapolated | 6 |
| [36.073229, 38.020417) | 6e-15 | check envelope | 16 |
| [38.020417, 39.001863) | 4e-15 | check envelope | 13 |
| [39.001863, 40.020065) | 3e-15 | check envelope | 13 |
| 40.020065 and up | 2e-15 | check | unchanged |

48 rows change, in err and err_kind only (delta_dd.csv, delta_all.csv, delta_err_terms.csv; no Delta, no part). Each step covers the
larger |c13| at its ends, rounded up to one figure. The first step lies below the lowest node and uses the extrapolation
-6.5e-15 at D 35.353 (t5's figure; the two-node rate 0.3108 per D from D 36.0732 and D 40.0201 gives -6.64e-15, PLAN2.md's 6.6e-15: a discrepancy of 0.14e-15, both round up to 7e-15): a guess from two points. The envelope assumes the cut is monotone between
nodes (written in the err_kind's basis text, `hp/data/err_kinds.csv`).

## What each error bar is

- c13 at a node: the difference of two converged polishes. Not an enclosure and not a fit spread. Its reproducibility: re-polish
  9.8e-28 (kf 13) and 4.5e-27 (kf 21), route 13-15-17-21 against 13-17-21 3.7e-27 at D 40.
- The step's value: an estimator ("calibrated envelope"): the larger of two measured |c13| at the interval's ends, rounded up. Between
  the nodes it is an assumption (monotone), not a measurement. No stored dd state lies between the integer-D files, so no node can be
  added there.
- D 35.353229 to 36.073229: an extrapolation.

## Downstream (measured on dh170, base main 817c6fa4)

| reader | result |
|---|---|
| `dinf_budget.py` (the 48 fits) | log identical line for line to main's apart from seconds; Delta_inf 1.6438937478 - 2.405e-9 = 1.6438937454 +- 3.0e-09 (the +- is the spread of the 48 fits) unchanged |
| why | dd_fits_mp.py, dinf_budget.py and planted_dinf*.py read Delta_hi and Delta_lo of delta_dd.csv only (grep: no err); the planted correction file is untouched |
| control | one Delta_lo moved to 1e-9 in a scratch copy: Quoted line 1.6438904340 (differs by 3.3e-6, 104 differing lines); to 1e-7 the run crashes (clean() leaves no rows, min of an empty list) |
| `track_c.py` (the 1/n series, data/delta_series.csv) | reads err as sigma: all 170 rows change (input hash 3b4e8955ff717319 -> 1dfd8f202ae8b466); see below |
| `check_numbers.py` | main 43e6751f 2503 of 2503; branch 2491 of 2503 (all 12 failures are track C's series, quoted in two places); branch + the Track C patch 2503 of 2503 |
| `check_numbers.py --selftest` | 2503 of 2503 reject a shifted value; 15 of 15 input mutations rejected |

Track C's series (computed against quoted, README and notes unchanged):

| quantity | quoted (main) | new | unit |
|---|---|---|---|
| series Delta at D 250 | 1.684955205949 | 1.6849552059500 | 1e-12 |
| its E at D 250 | 8.46e-11 | 8.54e-11 | |
| series Delta at D 300 | 1.678171015414 | 1.6781710154148 | 1e-12 |
| its E at D 300 | 1.42e-10 | 1.35e-10 | |
| its E at D 400 | 2.91e-10 | 2.58e-10 | |
| the series' limit | 1.643893745247 | 1.643893745258 (+1.1e-11) | quoted at 1e-10: 1.6438937452 -> ...3 |
| the limit's E | 3.05e-09 | 2.26e-09 | |

E is the series' own error estimate (an estimator range). The limit moves by 1.1e-11, 0.4% of its E. 12 rows of kind series in delta_all.csv
(D 260 to 390) carry the new Delta and err (largest Delta change 9.1e-13).
The README and notes quote the old values; I changed no quoted text.

The 12 README-side values and where they sit are in `README_PROPOSAL_trackC.md` and `trackC_proposal.patch` (applied in a scratch worktree:
check_numbers 2503 of 2503, `--selftest` 15 of 15 input mutations rejected). I changed no quoted text on the branch.

One check change, in its own commit and flagged: `check_numbers.py:824` selected the dd rows by `err_kind in ("check", "unconverged")`, an exact
match, which dropped the 48 "check envelope" rows: "continuation rows" counted 1151 against the quoted 1199 on the branch (dd_unconverged 9 of 10).
`startswith(("check", "unconverged"))` counts 1199. On main it changes no check: main's table has no envelope kind and both selectors count 1199.

## Other readers of err

Run on both trees; the full list with old and new is `READERS.md`. Moved: the 48 rows' err (also in sing_data, sing_noise's printed table err,
plot_error_methods' two rows, error_sizes' two markers, big_picture's 48 markers) and the 12 series quotes. Not moved: formula_refit,
frontier_audit held, plot_errors (footer hash only), error_methods, dinf_budget, sing_core.sigma_eff (0 of 1432 differ). Not run: the sing_* fits
(sigma_eff does not read the table err), jump.py and form_s.py (hours of octo-double solves; they read only the series row at the target D).

## What does not hold

`freezing_cut_dd.py --checks` ends with 6 fail (`logs/checks_variants.log`, 7 before the scope marking).

| # | check | plan text, written before the runs (PLAN.md) | verdict |
|---|---|---|---|
| 1 | B2 at D 10: c13 -5.3056e-10, c17 -2.1011e-12, c21 -5.3231e-15 | B2: "order: \|c13\| > \|c17\| > \|c21\| at each node whose chain ends, and \|c21\| <= 1e-22. ... A node where c21 > 1e-22 stays in the table with the c21 as its error." | fails: the order holds, \|c21\| <= 1e-22 does not. The node stays in `freezing_cut_dd.csv` with its c21. It is an unfrozen row ("at D 10 and 25 they sit on the no-cut system, offset 0", PLAN.md after the prediction table), so no err of the envelope rests on it |
| 2 | B2 at D 25: c13 -4.3879e-14, c17 -3.298e-17, c21 +1.248e-20 | the same | fails, same reading |
| 3 | B3, kf 13, S = 1e-18 | B3: "Recovered iff B0 and \|Delta(planted polish) - Delta(polished state)\| <= 1e-24. Required for the table: S = 1e-18 recovered at kf 13 and at kf 21. A size not recovered is reported with its \|F\|; no looser bar." | fails: \|F\| 9.4e-17, diff 5.0e-19, 2 steps. Cause and the two variants: PLAN4.md. The bar is unchanged |
| 4 | B5 at D 25: read -2.6405e-10, measured -4.3879e-14, deviation +6016.6 | B5: "the piecewise-linear c13(D) through the nodes without D 25, without D 40, without D 55, read at the left-out node. Bar: \|read - measured\| <= 0.2 c13(measured)." | fails. D 25 is an unfrozen row, but the plan names it |
| 5 | B5 at D 40: read -2.1391e-14, measured -1.5571e-15, deviation +12.74 | the same | fails |
| 6 | B5 at D 55: read +4.7210e-16, measured +1.2100e-15, deviation -0.610 | the same | fails on the plan's five nodes; in the all-nodes reading it passes (-0.167), which is reported and not counted |

B5's consequence in the plan: "Above 0.3 c13 the table is the nodes only and between them the err carries the spread. The spread is an
estimator range over the leave-one-out reads, not an enclosure." All three deviations exceed 0.3, so the table is the nodes; the step envelope is
that table. The leave-one-out reads over the nodes inside the frozen range (all-nodes reading, |read - measured| from the log) against the step at that D:

| D | \|read - measured\| | step err |
|---|---|---|
| 36.0732 | 3.92e-15 | 6e-15 |
| 38.0204 | 1.92e-16 | 4e-15 |
| 39.0019 | 7.7e-17 | 3e-15 |
| 40.0201 | 3.22e-16 | 2e-15 |
| 47.0082 | 1.01e-15 | 2e-15 |
| 55.0351 | 2.02e-16 | 2e-15 |

B5 at D 36.07 (+0.738, FAIL), D 38.02 (+0.062), D 39.00 (+0.034) and D 47.01 (-1.364, FAIL) is out of scope: B5 names D 25, D 40 and D 55 only, and
PLAN2.md added D 36.07, 38.02, 39.00 and 47.01 after B5's bar was written. `--checks` prints them "out of scope" with that quote and does not count
them. The earlier 7 fails counted D 36.07 and D 47.01 and not D 55. The piecewise-linear read itself is not the err's rule: the envelope is a step.

Prediction bands (not counted): missed at D 10, 25, 38.02 and 40.02; met at D 36.07, 39.00, 47.01, 55.04, 60.31.

B3 at kf 13, the five sizes (PLAN4.md): 5e-15, 1e-15, 1e-17, 1e-21 recovered (diff 1.8e-27, 1.8e-27, 5.4e-29, 9.5e-28); 1e-18 not (5.0e-19). The cause
is a line-search acceptance artifact at the near-null direction of the kf 13 Jacobian (sigma about 1.6e-14, a Delta-free junk direction), not a floor in
Delta. The Delta resolution of a converged polish is about 1e-27 at D 40, which bounds c13 (1.56e-15 at D 40) to about 1e-12 relative.
Real polishes do not show it (lam 1 at step 1 everywhere; dz_new/dz at most 6.7e-8 at D >= 25).

Open: c15 not measured; no dd state in D 61.03 to 67.77; D 35.353 is an extrapolation; the no-cut system's own re-polish floor is not measured.

## Controls

| check | result |
|---|---|
| `freezing_cut_dd.py --cover` | exit 0; every node covered by its row's step |
| `--mutate=envelope` (the 6e-15 step set to 5e-15) | exit 1, "NOT covered at D 36.0732" |
| `--selftest` | exit 0 (ok14, ok15 added: row count, step edges, step covers) |
| `--verify` | exit 0, 9 rows OK (`logs/verify_variants.log`) |
| `--mutate=plant` | exit 1, 8 "NOT recovered", "checks: 7 fail" (`logs/mutate_plant_variants.log`) |
| `--checks` | exit 1, 6 fail (`logs/checks_variants.log`); `--selftest` after the plant table change exit 0 (`logs/selftest_variants.log`) |
| `update_delta.py` | tables rebuilt, mutation controls run; the only FAILs are `err_classes.py` check, controls and `--table=data/gamma_all.csv`, all from the 12 inherited `ladder_record.py` C3 citations (fixed on wip/i1098-d50000, 535db782; main's own controls log shows `constant MISSES C9` from them). With that fix applied temporarily (reverted before the commit): check exit 0 with 0 problems, controls exit 0 (`constant` trips C10,C5,C9), gamma table exit 0 |

## Commits on wip/i1192 (on main 43e6751f after t5's merge of #1098; update_delta.py rerun on a fresh pinned tree: no table row differs from the commits, 0 FAIL)

1. `hp: give the frozen dd rows a step envelope for the freezing cut` (err_rules.py, export_delta_all.py, err_kinds.csv, the four tables)
2. `hp: add freezing_cut_dd.py, the freezing cut of the dd rows by node` (the script and hp/data/freezing_cut_dd.csv)
3. `check_numbers: count the check envelope kinds in dd_unconverged` (flagged: check_numbers.py code)
4. `hp: read the check envelope err kinds in sing_data and plot_big_picture` (the two readers' kind filters; flagged)
5. `hp: mark the checks outside PLAN.md's scope in freezing_cut_dd --checks`
6. `hp: list the 1e-17 and 5e-15 plants of freezing_cut_dd at kf 13`
