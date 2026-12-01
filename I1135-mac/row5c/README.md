# row5c: the selection at x = 0 of Proposition 2 (#1135, row 5)

Logs of `lean/DSS/Proposition2Selection.lean` at choptuik-large-d d5596d21 (branch wip/i1135-lean-paper), Mathlib
v4.34.1, Nathan's Mac (arm64), LEAN_NUM_THREADS=2, nice 10.

| file | command (from lean/) | exit |
| --- | --- | --- |
| build1135e.log | lake build DSS | 0 |
| mf1135e.log | lake env lean review/MustFail1135e.lean (28 breaks, 37 errors) | 1 |
| ax1135e.log | lake env lean review/Axioms1135e.lean (30 theorems: propext, Classical.choice, Quot.sound) | 0 |
| ci1135e.log | python3 review/ci_review.py | 0 |
| cn1135e.log | python3 check_numbers.py --selftest (from the repository root) | 0 |

mkmustfail1135e.py and mkaxioms1135e.py wrote the two review files. A first version broke `multiple_of_wr` by
replacing its hypothesis f ≢ 0 with True; its proof then failed with two unknown-identifier errors, which ci_review
rejects, so that break now states f(x₀) = 0 ∨ f'(x₀) = 0 instead.
