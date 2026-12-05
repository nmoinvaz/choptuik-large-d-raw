# I1203-mm5/D3.2: γ at D 3.2 on the τ-mapped grid, M′ 96 and 128, D_m roots (accepted)

Machine: mm5 (Mac mini M5 Pro, 18 cores, 48 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1203
Settings and predictions, written before the run: `../followon/criteria_followon.md`. Scripts: `../followon/` (`params_D3.2.sh`, `run_*.sh`, `score_D.py`).
Code: origin/main 0ba3e99b, interpreter `~/venv-i1157`. Chain started 2026-12-05 18:52:40 UTC by the clock; the last record (the M′ 128 root) finished 20:07 UTC.
Source `lowDhm_x0.000625-0.9_D3.2000_M192.npz`, L 0.7, s0 1.832595714594046, chain M′ 128 then 96 (the solves end at |F| 3.19e-29 at M′ 128 and 3.38e-29 at M′ 96 on their own plans, both converged; the F_out of the table is read on the root search's plan).

## Result

| M′ | λ (D_m root) | γ = 1/λ | sign changes | smallest D_m pivot ratio | F_out = F_m |
|---|---|---|---|---|---|
| 96 | 4.022449797876819 | 0.24860471857916858 | 1 | 1.03e-06 | 1.54e-29 |
| 128 | 4.022449880650636 | 0.24860471346339033 | 1 | 4.66e-10 | 6.88e-29 |

γ(128) − γ(96) = −5.116e-09: the change from M′ 96 to 128 by one method, a resolution change and not a bound.
The two smallest ratios are the evaluations on the root: M′ 96 at λ = the root itself (1.03e-06; the next evaluation, 5e-12 above it, has 1.46e-05) and the last
evaluation of the M′ 128 search (4.66e-10). At every other evaluation of both searches and of scans A and B, D_m's ratio is 9.4e-06 to 3.0e-05.

## Checks (`accept/`, from the records)

- `accept_step3m.py check`: checks 1 to 6 pass for both M′ (`accept/check.txt`).
- Check 5 at M′ 96: D_out passes the gate (scan A ratios 1.97e-07 to 3.77e-07) and its root is searched (`run_root_both_m96.sh`, `step2/root_both_m96.jsonl`):
  |γ_out − γ_m| = 0. Both searches (`find_lam`: a three-point grid, then brentq at xtol 1e-11) end on the same 5e-12 interval, so the two agree to the search
  tolerance, λ and γ to about 1e-11, and the bar is 1e-8. The search started at D_m's root. At M′ 128 D_out was not evaluated and check 5 is not run.
- Controls, each rerun on these records with rc 1, a FAIL line and no traceback: `d1072`, `secondflip`, `rootout`, `gamma`, `fout`, `dout` (six of six fired).
- Scan A (D_m and D_out at the band's lo, centre, hi): both determinants change sign once, between 4.0061 and 4.1281. D_out's pivot ratios 1.97e-7 to 3.77e-7,
  D_m's 9.9e-6 to 2.6e-5. Scan B (D_m only, six points from 3.20 to 5.21): ratios 1.3e-5 to 3.0e-5, one sign change over all 17 D_m evaluations.

## Predictions (`accept/score.txt`; `score_D.py --mutate=shiftroot` fails both checks, `accept/score_mutate_shiftroot.txt`)

| prediction (written before the run) | value | measured | miss |
|---|---|---|---|
| my cubic λ, band 3.8877 to 4.1281 (a scale from held-out misses, not an enclosure) | 4.0061 | 4.022450 (M′ 96, M′ 128) | ln miss +0.0041; M′ 96 root inside the band |
| quad, power, offset λ (a spread over fit choices) | 3.9136, 4.1034, 3.8760 | | ln miss +0.0274, −0.0199, +0.0371 |
| #1207 γ ± its spread over fit choices | 0.248606 ± 2.0e-4 | 0.2486047135 (M′ 128) | −1.287e-6, 0.01 of the spread (M′ 96: −1.281e-6) |

All three checks of `score_D.py` pass (S5, S7, the #1207 spread). My cubic's miss in γ is 0.249619 against 0.248605 (ln −0.0041).
