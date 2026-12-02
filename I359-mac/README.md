# I359-mac: the supercritical branch's open items (notes/SUPERCRITICAL.md §9), Mac runs

Machine: Mac (Apple Silicon, macOS), ≤ 2 processes at nice 10. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/359
Code: branch `wip/i359-supercrit` of choptuik-large-d, `solver/supercrit/`. Python 3.14.7, sympy 1.14.0, mpmath 1.3.0,
python-flint 0.9.0 (`/Users/nathan/venv-314`).

## nnlo_fast/ (item 1: the general-β NNLO)

`expand_fast.py` (the scheme of `expand.py` in a sparse Laurent-polynomial representation), run from `nnlo_fast/`:

| file | command | result |
|---|---|---|
| logs/expand_K2_zero_css.{log,pkl,err} | `expand_fast.py 2 --css --timing` | log identical to `solver/supercrit/logs/expand_K2_zero_css.log`; series identical (cmp_series) |
| logs/expand_K2_zero_css_mut_bcoef.{log,pkl} | `expand_fast.py 2 --css --mutate=bcoef` | control: log and series differ |
| logs/expand_K1_zero.{log,pkl,err} | `expand_fast.py 1 --timing` | series identical to `expand_K1_free.pkl` at A₁ = B₁ = 0 |
| logs/expand_K2_zero_fconst.{log,pkl,err} | `expand_fast.py 2 --fconst --timing` | general β(τ), f = const; order-1 lines identical to the timed-out sympy run |
| logs/expand_K2_zero.{log,pkl,err} | `expand_fast.py 2 --timing` | general β(τ), f(τ) |
| logs/expand_fast_cmp.log | the comparisons above and their controls, with exit codes | |
| logs/formal_check_K2_tauf.log, _tau.log, _tauf_mut_drop.log | `formal_check.py <pkl> tauf / tau / tauf --mutate=drop` | exponents ≈ −3 (PASS), ≈ −3 (PASS), ≈ −2 (control FAILS) |
| logs/match_check_K2_tauf.log, _tau.log | `match_check.py <pkl>` | PASS: [z⁻⁴]Y₂/β = 52/(3κ̃⁴), [z⁻⁴]C₂/f = −13/(3κ̃⁴), κ̃ = fβ²/(β+β′) |
| formal_check.csv | `fc_csv.py` on the three formal_check logs | fitted exponents and residual × n³ at n = 1600 |
| expand_fast_runs.csv | parsed from the .err files | terms per order and total seconds per run |

The formal and match checks of the code repository's logs were run from `solver/supercrit/` with relative paths; the
copies here are those logs.

## brady_map/ (item 5: the full map to Brady's family)

`brady_map.py` (sympy), run from `solver/supercrit/`: `brady_map.log` (PASS, exit 0), `brady_map_mut_norm.log` and
`brady_map_mut_ingoing.log` (controls, FAIL, exit 1). Symbolic identities only; no new numbers.

## momentum/ (the momentum constraint on the 1/n series)

`momentum_check.py <pickle> <profile>` on the NLO and NNLO pickles of `solver/supercrit/logs/`, and the control
`--mutate=drop`. `momentum_check.csv` (from `fc_csv.py --momentum`): fitted exponent of the residual of
G_tr = κ_E T_tr over n = 200–1600 and the residual times n^(K+2) at n = 1600.
