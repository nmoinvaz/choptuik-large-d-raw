# I1203-mm5/D3.3: γ at D 3.3 on the τ-mapped grid, M′ 96 and 128, D_m roots (accepted)

Machine: mm5 (Mac mini M5 Pro, 18 cores, 48 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1203
Settings and predictions, written before the run: `../followon/criteria_followon.md`. Scripts: `../followon/` (`params_D3.3.sh`, `run_*.sh`, `score_D.py`).
Code: origin/main 0ba3e99b, interpreter `~/venv-i1157`. Chain started 2026-12-05 18:24:04 UTC by the clock; the last record (D_out's root) finished 19:30:16 UTC.
Source `lowDhm_D3.3000_M160.npz`, L 0.7, s0 1.832595714594046, chain M′ 128 then 96.

## Result

| M′ | λ (D_m root) | γ = 1/λ | sign changes | smallest D_m pivot ratio | F_out = F_m |
|---|---|---|---|---|---|
| 96 | 3.5623675228777274 | 0.28071219310695567 | 1 | 3.09e-06 | 8.25e-29 |
| 128 | 3.5623675250468136 | 0.2807121929360331 | 1 | 1.16e-08 | 6.11e-30 |

γ(128) − γ(96) = −1.709e-10: the change from M′ 96 to 128 by one method, a resolution change and not a bound.

## Checks (`accept/`, from the records)

- `accept_step3m.py check`: checks 1 to 6 pass for both M′ (`accept/check.txt`).
- Check 5 at M′ 96: D_out passes the gate (smallest ratio 5.08e-06) and its root is searched (`run_root_both_m96.sh`, `step2/root_both_m96.jsonl`):
  |γ_out − γ_m| = 0, because both find_lam searches return the same λ to the search tolerance xtol 1e-11 (λ, so γ to 8e-13). The search started at D_m's root, so
  the two agree to 1e-11 and the bar is 1e-8. At M′ 128 D_out was not evaluated and check 5 is not run.
- Controls, each rerun on these records with rc 1, a FAIL line and no traceback: `d1072`, `secondflip`, `rootout`, `gamma`, `fout`, `dout` (six of six fired).
- Scan A (D_m and D_out at the band's lo, centre, hi): both determinants change sign once, between 3.556 and 3.6643. D_out's pivot ratios 5.1e-6 to 7.4e-6, D_m's
  4.4e-5 to 1.05e-4. Scan B (D_m only, six points from 2.84 to 4.62): smallest ratio 1.05e-5, one sign change over all 17 D_m evaluations.

## Predictions (`accept/score.txt`; `score_D.py --mutate=shiftroot` fails both checks, `accept/score_mutate_shiftroot.txt`)

| prediction (written before the run) | value | measured at M′ 128 | miss |
|---|---|---|---|
| my cubic λ, band 3.4509 to 3.6643 (a scale from held-out misses, not an enclosure) | 3.5560 | 3.562368 | ln miss +0.0018; M′ 96 root inside the band |
| quad, power, offset λ (a spread over fit choices) | 3.5091, 3.6577, 3.4918 | | ln miss +0.0151, −0.0264, +0.0200 |
| #1207 γ ± its spread over fit choices | 0.280712 ± 4.0e-5 | 0.2807121929 | +1.93e-7, 0.005 of the spread |

All three checks of `score_D.py` pass (S5, S7, the #1207 spread).
