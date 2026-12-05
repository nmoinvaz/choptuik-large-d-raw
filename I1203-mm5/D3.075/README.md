# I1203-mm5/D3.075: γ at D 3.075 on the τ-mapped grid, M′ 96 and 128, D_m roots (accepted)

Machine: mm5 (Mac mini M5 Pro, 18 cores, 48 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1203
Settings and predictions, written before the run: `../followon/criteria_followon.md`. Scripts: `../followon/` (`params_D3.075.sh`, `run_*.sh`, `score_D.py`).
Code: origin/main 0ba3e99b, interpreter `~/venv-i1157`. Chain started 2026-12-05 20:01:32 UTC by the clock; the last record (the M′ 128 root) finished 22:38 UTC.
Source `lowDhm_x0.000313-0.95_D3.0750_M320.npz`, L 0.5, s0 1.9634954084936205, chain M′ 160, 128, 96 (`chain.log`). Each solve ends converged on its own plan
(Δ residual −1.0e-16, +8.4e-17, −2.2e-16 at M′ 160, 128, 96); the F_out of the table is read on the root search's plan.

## Result

| M′ | λ (D_m root) | γ = 1/λ | sign changes | smallest D_m pivot ratio | F_out = F_m |
|---|---|---|---|---|---|
| 96 | 5.4442384413483484 | 0.18368041935950455 | 1 | 1.30e-12 | 9.24e-29 |
| 128 | 5.4442388422343795 | 0.1836804058342136 | 1 | 2.02e-13 | 1.77e-29 |

γ(128) − γ(96) = −1.353e-08 (λ +4.009e-07): the change from M′ 96 to 128 by one method, a resolution change and not a bound.

Resolution change in λ across the grid (M′ 128 minus M′ 96, from the verdict rows; `../followon/grid_csv.py` prints them):

| D | 3.3 | 3.2 | 3.1 | 3.075 | 3.05 |
|---|---|---|---|---|---|
| λ change | +2.17e-09 | +8.28e-08 | −2.19e-08 | +4.009e-07 | +2.46e-07 |

The sequence is not monotone, and its size at D 3.075 is 18 times D 3.1's. The γ change, 1.353e-08, is 74 times below S7's bar (1e-6).
Smallest ratios are the evaluations beside the root (the ratio falls as the search closes in); every ratio is above the bar 1e-20.

## Checks (`accept/`, from the records)

- `accept_step3m.py check`: checks 1 to 6 pass for both M′ (`accept/check.txt`).
- Check 5 at M′ 96: D_out passes the gate and its root is searched (`run_root_both_m96.sh`, `step2/root_both_m96.jsonl`): |γ_out − γ_m| = 0.
  Both `find_lam` searches start at D_m's root and end on the same interval, so the two agree to the search tolerance; the bar is 1e-8. At M′ 128 D_out was not evaluated and check 5 is not run.
- D_out's gate ratio, with its source: scan A (`step2/scanA_m96.jsonl`, D_out) 2.34e-11, 1.35e-11, 7.63e-12 at λ 5.2604, 5.4206, 5.5857; check 5 quotes the smallest, 7.63e-12.
  `pivot_where/` at λ 5.4206 gives 1.3487e-11, the same as scan A's row. D_m: 5.9e-06, 5.5e-06, 5.1e-06 at the same three λ. D_out passes the gate (1e-20) here and failed it at D 3.05 (1.29e-23, `../pilot/`).
- Unlike D 3.1, the gate figure of D_out is D_out's own: its largest pivot (1.55e7) is in its own first column, k 2112, not in the shared block (`pivot_where/README.md`; the as-run script's log
  ends `pivot_where: FAIL` because its `extremes` check expected the D 3.1 outcome; `recheck.txt` has the passing and failing rechecks on the same JSON).
- Controls, each rerun on these records with rc 1, a FAIL line for the intended reason and no traceback: `d1072` (3 sign changes, ratio 3.2e-37), `secondflip` (2 sign changes), `rootout` (root moved by 1: check 3, and γ_out − γ_m 2.85e-02),
  `gamma` (|γ − 1/λ| 1.0e-09), `fout` (F_out 2.0e-27), `dout` (|γ_out − γ_m| 1.0e-07). Six of six fired (`accept/check_mutate_*.txt`).
- Scan A (D_m and D_out at 5.2604, 5.4206, 5.5857): both determinants change sign once, between 5.4206 and 5.5857. Scan B (D_m only, six points): one sign change over all 17 D_m evaluations at M′ 96.

## Predictions (`accept/score.txt`; `score_D.py --mutate=shiftroot` fails S5, `accept/score_mutate_shiftroot.txt`)

| prediction (written before the run) | value | measured at M′ 96 | miss |
|---|---|---|---|
| my cubic λ, band 5.2604 to 5.5857 (a scale from held-out misses, not an enclosure) | 5.4206 | 5.444238 (M′ 128 5.444239) | ln miss +0.0044; M′ 96 root inside the band |
| quad, power, offset λ (a spread over fit choices) | 5.2819, 5.4194, 5.2118 | | ln miss +0.0303, +0.0046, +0.0436 |
| #1207 γ | none posted for D 3.075 | | |
| Ecker et al. γ | none published below D 3.1 (`../ecker/`) | | |

Both checks of `score_D.py` (S5, S7) pass. My cubic's γ is 0.184481 against 0.183680 (ln −0.0044). The measured λ lies above the spread of the four families, [5.2118, 5.4206].
