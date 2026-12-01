# I1135-mac/row12: Lean review runs for FORMAL.md row 12, Lemma B5.0 of proof/C_selection.md §9

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135
Code: `lean/DSS/LemmaB50.lean`, branch `wip/i1135-lean-paper` at c178a76c.

| file | command (from `lean/` unless noted) | exit |
| --- | --- | --- |
| `inner_corrections.log` | `python3 solver/proof/inner_corrections.py` (repository root; its 𝓘, 𝓠₁, 𝓠₂ equal the Lean ones) | 0 |
| `mkaxioms1135m.py` | `python3 scratch1135/r12/mkaxioms1135m.py` (writes `review/Axioms1135m.lean`) | 0 |
| `mkmustfail1135m.py` | `python3 scratch1135/r12/mkmustfail1135m.py 15` (writes `review/MustFail1135m.lean`) | 0 |
| `build.log` | `lake build DSS` | 0 |
| `mf.log` | `lake env lean review/MustFail1135m.lean` (15 errors, as required) | 1 |
| `perbreak.log` | `python3 scratch1135/r12/perbreak.py` (each of 14 breaks has an error; none unknown-name or timeout) | 0 |
| `ax.log` | `lake env lean review/Axioms1135m.lean` (20 declarations, propext, Classical.choice, Quot.sound) | 0 |
| `ci.log` | `python3 review/ci_review.py` | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root) | 0 |
