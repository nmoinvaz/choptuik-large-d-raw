# I1203-mm5/D3.0625: γ at D 3.0625 on the τ-mapped grid, M′ 96 and 128, D_m roots (accepted)

Machine: mm5 (Mac mini M5 Pro, 18 cores, 48 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1203
Settings and the interpolation prediction, written before the run: `../followon/criteria_D3.0625.md`, `predict/written.txt` and `predict/predict_interp.txt` (raw 8674cb380). Scripts: `../followon/` (`params_D3.0625.sh`, `run_*.sh`, `score_D.py`, `predict_interp.py`).
Code: origin/main 0ba3e99b, interpreter `~/venv-i1157`. Chain started 2026-12-05 22:34:05 UTC by the clock; the last record (the M′ 128 root) finished 2026-12-06 00:35 UTC.
Source `lowDhm_x0.000313-0.975_D3.0625_M320.npz`, L 0.5, s0 1.9634954084936205, chain M′ 160, 128, 96 (`chain.log`). Each solve ends converged on its own plan
(Δ residual −3.0e-17, −1.5e-16, +1.6e-16 at M′ 160, 128, 96); the F_out of the table is read on the root search's plan.

## Result

| M′ | λ (D_m root) | γ = 1/λ | sign changes | smallest D_m pivot ratio | F_out | F_m |
|---|---|---|---|---|---|---|
| 96 | 5.745762602551328 | 0.1740413012462373 | 1 | 2.73e-14 | 2.37e-30 | 5.34e-30 |
| 128 | 5.745762471755846 | 0.1740413052080815 | 1 | 2.87e-14 | 7.57e-29 | 7.57e-29 |

γ(128) − γ(96) = +3.962e-09 (λ −1.308e-07): the change from M′ 96 to 128 by one method, a resolution change and not a bound.
Each root is the upper end of its sign-change interval, which is 5.0e-12 wide (xtol 1e-11): M′ 96 (5.745762602551328, 5.74576260255633), M′ 128 (5.745762471750844, 5.745762471755846).
So each λ is a root to the search tolerance and no closer.

Resolution change in λ across the grid (M′ 128 minus M′ 96, from the verdict rows; `../ecker/grid_csv.txt` prints them):

| D | 3.3 | 3.2 | 3.1 | 3.075 | 3.0625 | 3.05 |
|---|---|---|---|---|---|---|
| λ change | +2.17e-09 | +8.28e-08 | −2.19e-08 | +4.009e-07 | −1.308e-07 | +2.46e-07 |
| γ change | −1.7e-10 | −5.1e-09 | +8.8e-10 | −1.353e-08 | +3.96e-09 | −6.57e-09 |

From D 3.1 down to 3.05 the sign of the change alternates (−, +, −, +); no cause was looked for. The γ change at D 3.0625, 3.96e-09, is 250 times below S7's bar (1e-6).
Smallest ratios are the evaluations beside the root (the ratio falls as the search closes in); every ratio is above the bar 1e-20.

## Checks (`accept/`, from the records)

- `accept_step3m.py check`: checks 1 to 6 pass for both M′ (`accept/check.txt`). Check 3 (root in its interval) and check 4 (|F| of the outward plan, bar 1e-27: 2.37e-30 at M′ 96, 7.57e-29 at M′ 128) pass.
- Check 5 at M′ 96: D_out passes the gate and its root is searched (`run_root_both_m96.sh`, `step2/root_both_m96.jsonl`): |γ_out − γ_m| = 0.
  Both `find_lam` searches start at D_m's root and end on the same interval, so the two agree to the search tolerance; the bar is 1e-8. At M′ 128 D_out was not evaluated and check 5 is not run.
- D_out's gate ratio (scan A, `step2/scanA_m96.jsonl`): 1.04e-14, 4.51e-15, 1.91e-15 at λ 5.5762, 5.746, 5.921; check 5 quotes the smallest, 1.91e-15. D_m: 5.6e-06, 5.1e-06, 4.7e-06 at the same three λ.
  D_out passes the gate (1e-20) here, as at D 3.075 (7.63e-12) and unlike D 3.05 (1.29e-23, `../pilot/`). Its ratio is about 4000 times lower than at D 3.075; no `pivot_where` run was made for this D.
- Controls, each rerun on these records with rc 1, a FAIL line for the intended reason and no traceback: `d1072`, `secondflip`, `rootout`, `gamma`, `fout`, `dout`. Six of six fired (`accept/check_mutate_*.txt`; `run_accept.sh` prints "controls: ALL AS STATED").
- Scan A (D_m and D_out at 5.5762, 5.746, 5.921): both determinants change sign once, between 5.5762 and 5.746. Scan B (D_m only, six points, λ 4.6 to 7.47): one sign change over all 16 distinct D_m evaluations at M′ 96.
- M′ 128 bracket search: 7 D_m evaluations, [5.7448, 5.7468] from the M′ 96 root ±1e-3 rounded outward; one sign change. Its last four evaluations: λ 5.745762392263342 (−), 5.745762471750844 (−), 5.745762471755846 (+), 5.745762471867931 (+).

## Prediction (`accept/score.txt`; `score_D.py --mutate=shiftroot` fails S5, `accept/score_mutate_shiftroot.txt`; `predict/predict_interp_scored.txt`)

The interpolation prediction was written before the run (raw 8674cb380): three interpolants through the measured M′ 96 roots at D 3.05, 3.075, 3.1, 3.2, 3.3. t5's rule: γ_A within 1e-4 of the M′ 128 γ means the roots are "as smooth as they suggest"; a larger miss is reported in spread units (spread width 8.51e-05).

| interpolant | γ predicted | λ predicted | predicted − measured γ (M′ 128) | relative |
|---|---|---|---|---|
| A cubic ln-ln (the centre) | 0.17403409 | 5.746001 | −7.212e-06 | −4.14e-05 |
| B quadratic ln-ln | 0.17406420 | 5.745007 | +2.289e-05 | +1.32e-04 |
| C cubic lin-lin | 0.17397912 | 5.747816 | −6.218e-05 | −3.57e-04 |

- **A's miss is 7.2e-06 against the 1e-4 bar: the rule is met.** That is 0.085 of the spread width. The measured γ lies inside the range of the three interpolants, [0.17397912, 0.17406420].
- A's held-out misses on the interior roots from the other four (D 3.075, 3.1, 3.2) were −4.8e-05, +5.0e-05, −1.56e-04; its miss here is smaller than all three. B's and C's misses here (2.3e-05, 6.2e-05) are also inside their held-out scale.
- `score_D.py`: S5 (M′ 96 root in the band (5.5762, 5.9210)) passes, S7 passes. The measured λ lies inside the spread of the three interpolants, [5.745007, 5.747816].
- What this says: at one interior D, with five neighbors 0.0125 to 0.2375 away, γ(D) is a smooth curve to about 4e-05 relative. It says nothing about D below 3.05. The miss is one number: no error bar on it.
- The M′ 128 and M′ 96 γ differ by 4e-09, so the scoring does not depend on which is used.
