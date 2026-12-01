# I1135-mac/row16: Lean review runs for FORMAL.md row 16, part A, the Darboux telescoping of σ₁ (D_entire.md §6)

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; mpmath and sympy from venv-314.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135
Code: `lean/DSS/DarbouxSigma.lean`, branch `wip/i1135-lean-paper` at 23fadd0e.

| file | command (from `lean/` unless noted) | exit |
| --- | --- | --- |
| `check.log` | `python3 check_darboux.py` (mpmath, 50 digits: the sequences rebuilt from `exact_sigma.sequences`' recursion, R_j with mpmath's Γ and ψ; the identities at j ≤ 40 and six ω, the limits at j = 10⁶ and 10⁷, r_m's bounds and monotonicity on 201 values of ω² ≤ 20 and m < 120, log-convexity and the ratio bound for n ≤ 60, summation by parts) | 0 |
| `check_mut_base.log` | `python3 check_darboux.py --mutate=base` (Γ(j + 2) in base_j; must fail) | 1 |
| `check_mut_bsign.log` | `--mutate=bsign` (+b_j in the Darboux step; must fail) | 1 |
| `check_mut_h2.log` | `--mutate=h2` (h₂ = 1/2; must fail) | 1 |
| `check_mut_rest.log` | `--mutate=rest` (r_j without its i = 3 terms; must fail) | 1 |
| `check_mut_phi.log` | `--mutate=phi` (2j + 1/2 in φ; must fail) | 1 |
| `check_mut_limG.log` | `--mutate=limG` (j²G's limit over 8; must fail) | 1 |
| `check_mut_mono.log` | `--mutate=mono` (monotonicity tested to ω² ≤ 40; must fail, first at ω² = 23.6, m = 1) | 1 |
| `check_mut_logconv.log` | `--mutate=logconv` (l = 0 allowed; must fail) | 1 |
| `check_mut_ratio.log` | `--mutate=ratio` (j − q + 1 in the product; must fail) | 1 |
| `check_mut_sbp.log` | `--mutate=sbp` (+ρ_J Q_J; must fail) | 1 |
| `rmono.log` | `python3 rmono.py` (sympy: `r_mono`'s polynomial and its decomposition, remainder 0; the m = 1 root u = 5.8625) | 0 |
| `symFG.log` | `python3 symFG.py` (sympy: F, G of `Route3Cancel.lean` over their five linear factors, the numerators of `symF_x`, `symG_x`) | 0 |
| `symg_pt.log` | `python3 symg_pt.py` (mpmath: G and Q = G/φ at ω = 1, j = 2..4, the values in the MustFail docstrings) | 0 |
| `range_FG.log` | `python3 range_FG.py` (mpmath: \|F∞\| ∓ \|G∞\| from `lim_symF`, `lim_symG` at ω/ω∞ = 0.99, 1, 1.01; at ω∞ 0.0626 to 2.634, which D_entire.md §6.2 quotes as 0.07 to 2.63) | 0 |
| `range_FG_mut.log` | `python3 range_FG.py --mutate=G16` (G's limit over 8; the measured values must leave the range) | 1 |
| `mkaxioms1135q.py` | `python3 scratch1135/r16/mkaxioms1135q.py` (writes `review/Axioms1135q.lean`) | 0 |
| `mkmustfail1135q.py` | `python3 scratch1135/r16/mkmustfail1135q.py 72` (writes `review/MustFail1135q.lean`) | 0 |
| `build.log` | `lake build DSS` | 0 |
| `mf.log` | `lake env lean review/MustFail1135q.lean` (72 errors, as required) | 1 |
| `perbreak.log` | `python3 scratch1135/r16/perbreak.py` (each of 62 breaks has an error; none unknown-name or timeout) | 0 |
| `ax.log` | `lake env lean review/Axioms1135q.lean` (68 declarations, propext, Classical.choice, Quot.sound) | 0 |
| `ci.log` | `python3 review/ci_review.py` | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root) | 0 |

`check_darboux.py` imports `solver/proof/exact_sigma.py` for `_sym_tail`'s F, G and φ, so it runs from
`lean/scratch1135/r16/` of a checkout, or with that path adjusted. It shares with the Lean proof the definitions of the
sequences and of R_j, and `_sym_tail`'s F and G; it shares no proof and no arithmetic.
