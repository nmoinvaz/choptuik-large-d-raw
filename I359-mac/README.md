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

The y1_modes logs (`y1_modes.log`, `_mut_mom.log`, `_mut_y1.log`) check that the root λ = −n of the stationary
solution's exponents is the only one that violates the momentum constraint (PASS; controls FAIL).

## layer_tau/ (item 3: the layer of a non-CSS front at finite n)

`layer_tau.py` (exact E1–E4, τ-periodic, β = 1 + 0.25 sin τ, f = 0.8, comoving l = ln(βx), 15 Fourier points in τ,
box scheme in l, NNLO outer data) and `layer_tau_cmp.py` (pointwise against CSS solutions at κ = κ̃(τ) and fβ(τ)),
run from `solver/supercrit/`:

| file | command | result |
|---|---|---|
| layer_tau.csv, layer_tau.log | `layer_tau.py --pertau --csv=...` | D_y 0.061 at n = 6400 (criterion C2 < 0.06 FAILS), U₆ 0.020 (C3 passes), control fβ 0.26 and 0.35 (fires) |
| layer_tau_25600.csv, layer_tau_25600.log | `layer_tau.py --ns=25600 --csv=...` | D_y 0.029, U₆ 0.0098, control 0.26 |
| layer_tau_nlo.csv, layer_tau_nlo.log | `layer_tau.py --order=1 --csv=...` | NLO outer data: D_y 0.0604 at n = 6400 |
| layer_tau_cmp.csv, layer_tau_cmp_25600.log | `layer_tau_cmp.py <dir> 100,...,25600` | E_y 0.0892, 0.0779, 0.0451, 0.0234, 0.0119; control 0.23–0.31 |
| layer_tau_cmp.log | `layer_tau_cmp.py <dir>` | the same at n ≤ 6400 (its criterion E_y < 0.02 at 6400 FAILS: 0.0234) |
| layer_tau_planted.log | `layer_tau.py --planted --bare-start` | C0: reproduces css_bvp.py to 5e-5 (PASS) |
| layer_tau_planted_corrected_start.log | `layer_tau.py --planted` | with layer.py's start of the layer ODE: 1.8e-3 from css_bvp.py's log (css_bvp's reference layer shifted by Δθ = 0.0083) |
| layer_tau_nlam2400.log, layer_tau_25600_nlam2400.log | `--nlam=2400 --ref=...` | mesh doubling: ≤ 2.8e-4 (PASS) |
| layer_tau_ntau45.log | `--ntau=45 --tau-every=3 --ns=100,400 --ref=...` | ≤ 2e-6 at n = 400; U₆ 2.1e-3 at n = 100 (C1 FAILS there) |
| layer_tau_css_k0.540.log | `layer_tau.py --amp=0 --ntau=1 --f=0.54035374654 --ns=400,...,25600` | CSS at the smallest κ̃: D_y 0.154, 0.125, 0.061, 0.030 |
| layer_tau_mut_static.log | `--mutate=static` | control FAILS (D_y against κ̃ 0.20 at n = 6400) |

## static_front/ (item 2: the layer of nearly static fronts, κ̃ = k√n)

`static_layer.py` (sympy: the reduction, first integral, constraint propagation, k → 0 limit; PASS; `--mutate=sign`
FAILS) and `static_front.py` (the reduced layer through its sonic point, and the exact CSS equations at κ = k√n from
the self-similarity horizon, n = 400–6400; PASS). `static_front_reduced.csv`: Y_s, Y_∞, d_∞, compactness behind the
front, front position per k. `static_front_finite_n.csv`: u_∞/n against d_∞(k), the first layer's value, E2's
residual. Controls: `_mut_const` and `_mut_mom` FAIL; `_mut_reg` (wrong slope at the sonic point) has no effect.

## zhao_map/ and lit/ (items 6 and 7: the literature)

`zhao_map.py` (sympy) maps the stationary solution of SUPERCRITICAL.md §1 to the fixed point of Zhao's D-dimensional
type-k family (arXiv:1503.00666, (2.17), (B.3)) with k = √n κ, checks his field equations (2.6)–(2.9) on it, and finds
his characteristic polynomial (B.1) equal to §1's bracket under λ = κλ_Z/(1 + κ). PASS (exit 0); controls
`--mutate=k` and `--mutate=b` FAIL (exit 1). Part 2 reproduces three discrepancies in the paper (notes/LIT_REVIEW.md,
#359 addendum). `lit/read_log.md`: the URLs, sizes and SHA-256 hashes of the PDFs read, and the quotes used.
