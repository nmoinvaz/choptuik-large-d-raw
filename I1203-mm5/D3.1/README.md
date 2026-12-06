# I1203-mm5/D3.1: γ at D 3.1 on the τ-mapped grid, M′ 96 and 128, D_m roots (accepted)

Machine: mm5 (Mac mini M5 Pro, 18 cores, 48 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1203
Settings and predictions, written before the run: `../followon/criteria_followon.md`. Scripts: `../followon/` (`params_D3.1.sh`, `run_*.sh`, `score_D.py`).
Code: origin/main 0ba3e99b, interpreter `~/venv-i1157`. Chain started 2026-12-05 19:23:56 UTC by the clock; the last record (the M′ 128 root) finished 21:16 UTC.
Source `lowDhm_x0.000313-0.95_D3.1000_M320.npz`, L 0.5, s0 1.9634954084936205, chain M′ 160, 128, 96. The solves end at |F| 3.99e-29 (M′ 128) and 5.05e-29 (M′ 96) on their own plans, both
converged; the F_out of the table is read on the root search's plan.

## Result

| M′ | λ (D_m root) | γ = 1/λ | sign changes | smallest D_m pivot ratio | F_out = F_m |
|---|---|---|---|---|---|
| 96 | 4.988390125187734 | 0.20046547581568028 | 1 | 1.23e-14 | 4.73e-30 |
| 128 | 4.988390103341279 | 0.20046547669361078 | 1 | 1.01e-16 | 3.99e-29 |

γ(128) − γ(96) = +8.779e-10 (λ −2.185e-08): the change from M′ 96 to 128 by one method, a resolution change and not a bound.
The smallest ratios are the evaluations beside the root: the ratio falls as the search closes in (M′ 96: 5.7e-08 far from the root, 1.9e-10 at 6e-10 from it, 1.23e-14 and
1.48e-12 at the two ends of the final 5e-12 interval; M′ 128: 3.2e-12, 1.0e-16, 1.5e-12), and every ratio is above the bar 1e-20. Away from the root D_m's ratios are 3.5e-09 to 3.9e-07.

## Checks (`accept/`, from the records)

- `accept_step3m.py check`: checks 1 to 6 pass for both M′ (`accept/check.txt`).
- Check 5 at M′ 96: D_out passes the gate (ratio 4.50e-08) and its root is searched (`run_root_both_m96.sh`, `step2/root_both_m96.jsonl`): |γ_out − γ_m| = 0. Both `find_lam` searches
  (a three-point grid, then brentq at xtol 1e-11) start at D_m's root and end on the same 5e-12 interval, so the two agree to the search tolerance; the bar is 1e-8.
  The gate figure of D_out is the shared block's, not D_out's own (below). At M′ 128 D_out was not evaluated and check 5 is not run.
- The pivot identity (t5, 20:20 UTC): at D 3.1 D_out's and D_m's smallest and largest pivots are bit-identical in scan A. They sit in columns 0 to 2495, which the two matrices share bit for bit
  (smallest at column 0, largest 3073.55 at column 2112). It is not a shared buffer: `pivot_where/` (raw 9ba510d00); t5 accepted it, check 5 stands. Own-column ratios at λ 4.9608:
  D_out 6.3e-04, D_m 6.2e-02. They are the informative numbers; the 4.5e-08 to 7.9e-08 of scan A is the shared block's for both.
- Controls, each rerun on these records with rc 1, a FAIL line and no traceback: `d1072`, `secondflip`, `rootout`, `gamma`, `fout`, `dout` (six of six fired).
- Scan A (D_m and D_out at the band's lo, centre, hi, 4.8141, 4.9608, 5.1118): both determinants change sign once, between 4.9608 and 5.1118, with the same ratios 7.9e-08, 6.0e-08, 4.5e-08.
  Scan B (D_m only, six points from 3.97 to 6.45): ratios 3.5e-09 to 3.9e-07, one sign change over all 17 D_m evaluations at M′ 96.

## Predictions (`accept/score.txt`; `score_D.py --mutate=shiftroot` fails both checks, `accept/score_mutate_shiftroot.txt`)

| prediction (written before the run) | value | measured at M′ 128 | miss |
|---|---|---|---|
| my cubic λ, band 4.8141 to 5.1118 (a scale from held-out misses, not an enclosure) | 4.9608 | 4.988390 (M′ 96 4.988390) | ln miss +0.0055; M′ 96 root inside the band |
| quad, power, offset λ (a spread over fit choices) | 4.8118, 4.9948, 4.7416 | | ln miss +0.0360, −0.0013, +0.0507 |
| #1207 γ ± its spread over fit choices | 0.200477 ± 8.2e-4 | 0.2004654767 | −1.152e-05, 0.01 of the spread (M′ 96: same to 1e-9) |

Both checks of `score_D.py` (S5, S7) and the #1207 check pass. My cubic's γ is 0.201580 against 0.200465 (ln −0.0055). Against Ecker et al. (512 modes, 0.2005723277066773): −1.069e-04 (5.3e-04 relative), 1e5 times the M′ change of +8.779e-10; it is a line of the record in `../ecker/README.md` and `../grid_gamma.csv`.
