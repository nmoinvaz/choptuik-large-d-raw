# I1135-mac/row13: Lean review runs for FORMAL.md row 13, Lemma B5.1 (1)–(2) of proof/C_selection.md §10.1

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135
Code: `lean/DSS/LemmaB51.lean`, branch `wip/i1135-lean-paper` at 6e7f0f5e.

| file | command (from `lean/` unless noted) | exit |
| --- | --- | --- |
| `check_b51.log` | `python3 check_b51.py` (mpmath, 40 digits: Φ′ integrated around x = 1 above and below, and the series and bounds of nw at 2000 random complex n, u) | 0 |
| `check_b51sign.log` | `python3 check_b51.py --mutate=sign` (expects w ∓ iπ/2; must fail) | 1 |
| `check_b51coef.log` | `python3 check_b51.py --mutate=coef` (doubles the 1/(4nu²) term; must fail) | 1 |
| `mkaxioms1135n.py` | `python3 scratch1135/r13/mkaxioms1135n.py` (writes `review/Axioms1135n.lean`) | 0 |
| `mkmustfail1135n.py` | `python3 scratch1135/r13/mkmustfail1135n.py 37` (writes `review/MustFail1135n.lean`) | 0 |
| `build.log` | `lake build DSS` | 0 |
| `mf.log` | `lake env lean review/MustFail1135n.lean` (37 errors, as required) | 1 |
| `perbreak.log` | `python3 scratch1135/r13/perbreak.py` (each of 32 breaks has an error; none unknown-name or timeout) | 0 |
| `ax.log` | `lake env lean review/Axioms1135n.lean` (35 declarations, propext, Classical.choice, Quot.sound) | 0 |
| `ci.log` | `python3 review/ci_review.py` | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root) | 0 |
