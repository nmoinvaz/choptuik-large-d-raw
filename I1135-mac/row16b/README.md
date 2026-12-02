# I1135-mac/row16b: Lean review runs for FORMAL.md row 16, part B, the remainder bounds and the F sum of σ₁ (D_entire.md §6.3–6.4)

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; mpmath, sympy and python-flint
from venv-314.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135
Code: `lean/DSS/DigammaSeries.lean`, `DarbouxSigmaF.lean`, `DarbouxSigmaC.lean`, `DarbouxSigmaB.lean`; review files
`lean/review/MustFail1135u.lean`, `MustFail1135v.lean`, `Axioms1135u.lean`; branch `wip/i1135-lean-paper` at 8b9546d8 (code 98e95b25 to d70c1134, review files aff62152).

| file | command (from `lean/` unless noted) | exit |
| --- | --- | --- |
| `check.log` | `python3 check_row16b.py` (from `lean/scratch1135/r16b/`, see below; mpmath and exact sympy: the rest against `rest_le`'s B(1/j)/j³ on seven ω, C₃ at ω∞, the F sum against `hasSum_F`'s closed form, `G2r_eq`'s rows against exact_sigma's two passes, the finite identity behind `sbp2_tail`, C₂ ≤ 1/40 on 41 ω in [3.78, 3.87]) | 0 |
| `check_mut_bx.log` | `check_row16b.py --mutate=bx` (B/50; must fail) | 1 |
| `check_mut_fpole.log` | `--mutate=fpole` (poles at c/2 + iω/2; must fail) | 1 |
| `check_mut_row.log` | `--mutate=row` (one N2x coefficient + 1; must fail) | 1 |
| `check_mut_sbp2.log` | `--mutate=sbp2` (+ρ_{J+1} Q1_{J+1}; must fail) | 1 |
| `check_mut_c2.log` | `--mutate=c2` (C₂ = 1/50; must fail) | 1 |
| `runmut.sh` | runs the five mutations above, in `lean/scratch1135/r16b/` | |
| `witnesses.log` | `python3 witnesses.py` (mpmath: the points at which the MustFail statements are false, as their docstrings quote) | 0 |
| `resid.log` | `python3 resid.py` (sympy: the five residues of F, which sum to 0) | 0 |
| `bhi.log` | `python3 bhi.py` (exact fractions: `BHi` at x = 1/800 is 110.2554 ≤ 110.3, at 1/1600 109.797, at 1/400 111.18 > 110.3) | 0 |
| `fw.log` | `python3 fw.py` (exact fractions: B(1/J), its factor-wise sup and B(0) at J = 800, 1600, 200, 10) | 0 |
| `bsup.log` | `python3 bsup.py` (mpmath: B sampled on [0, 1/J] at ω∞, 1001 points; its maximum is at x = 1/J) | 0 |
| `c3es.log` | `python3 c3es.py` (from `solver/proof/`; python-flint at 256 bits: `exact_sigma.remainder_sup` at ω∞ for J = 200, 800, 1600, the interval evaluation that D_entire.md §6.3 quotes as C₃ = 110.3; it gives 110.317 at J = 800) | 0 |
| `g2u.log` | `python3 g2u.py` (from `solver/proof/`; sympy and python-flint: G, φ, Q, Q1 and G⁽²⁾ of exact_sigma's `_sym_tail` in u = iω, the rows N2x, D₂'s factored form, exact_sigma's own `sup_in_x` at J = 200, 800, 1600; writes `n2rows.json`) | 0 |
| `n2rows.json` | the rows of N2x (coefficients of x^k, ascending in u), read by `gen_c.py` and `c2bound.py` | |
| `c2bound.log` | `python3 c2bound.py` (sympy and exact fractions: the identities of `G2r_eq`'s proof, and the Lean constant of `G2_le` on ω ∈ [3.822, 3.823], [3.78, 3.87] and [3.7, 3.9]) | 0 |
| `gen_c.py` | `python3 gen_c.py n2rows.json OUT` (writes `DarbouxSigmaC.lean`'s row lemmas from the rows) | 0 |
| `mkmustfail1135u.py` | `python3 scratch1135/r16b/mkmustfail1135u.py 64 41` (writes `review/MustFail1135u.lean`, 62 breaks, and `MustFail1135v.lean`, 37 breaks) | 0 |
| `mkaxioms1135u.py` | `python3 scratch1135/r16b/mkaxioms1135u.py` (writes `review/Axioms1135u.lean`) | 0 |
| `build.log` | `lake build DSS` | 0 |
| `mfu.log` | `lake env lean review/MustFail1135u.lean` (64 errors, as required) | 1 |
| `mfv.log` | `lake env lean review/MustFail1135v.lean` (41 errors, as required) | 1 |
| `perbreaku.log` | `python3 scratch1135/r16b/perbreak.py u` (each of 62 breaks has an error; none unknown-name or timeout) | 0 |
| `perbreakv.log` | `python3 scratch1135/r16b/perbreak.py v` (each of 37 breaks has an error; none unknown-name or timeout) | 0 |
| `mfv_drop.log` | `mfv.log` without its first error line (control input) | |
| `perbreak_mut_drop.log` | `perbreak.py v scratch1135/r16b/mfv_drop.log` (`wrong_t_zero` has no error; must fail) | 1 |
| `mf_onefile.log` | `lake env lean` on the earlier single MustFail file of 99 breaks: Lean stops at 100 errors (`maxErrors`) | 1 |
| `perbreak_mut_maxerrors.log` | `perbreak.py u scratch1135/r16b/mf.log` on `mf_onefile.log` (must fail on the stop) | 1 |
| `ax.log` | `lake env lean review/Axioms1135u.lean` (112 declarations, propext, Classical.choice, Quot.sound) | 0 |
| `ci.log` | `python3 review/ci_review.py` (all review files and their controls; 38 min wall, `ci.time`) | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root) | 0 |

`check_row16b.py` imports `solver/proof/exact_sigma.py` for `_sym_tail`'s F, G and φ, `sum_rhoG` and `sup_in_x`, so it
runs from `lean/scratch1135/r16b/` of a checkout, or with that path adjusted. It shares with the Lean proof the
definitions of the sequences, of F and G, and the transcribed bound B and rows N2x; it shares no proof and no
arithmetic. Its F sum is mpmath's `nsum`, not the digamma closed form, and its G⁽²⁾ comes from exact_sigma's two passes,
not from `G2r_eq`.

The rows of `DarbouxSigmaC.lean` are derived, not typed: `g2u.py` computes N2x from exact_sigma's `_sym_tail` and writes
`n2rows.json` (to an absolute scratchpad path; adjust it), `gen_c.py` writes the row lemmas from that file, and
`c2bound.py` checks the identities of `G2r_eq`'s proof on it. A rerun of `g2u.py` gave a file identical to the one
`gen_c.py` read (`cmp`).

Lean stops at 100 errors (`maxErrors`, a command-line option; `set_option maxErrors` in the file has no effect), so the
99 breaks are split over two files with 64 and 41 errors. `review/ci_review.py` counts the errors against each file's
header and would not see the stop by itself; `perbreak.py` asserts that the log has no `maxErrors` line.
