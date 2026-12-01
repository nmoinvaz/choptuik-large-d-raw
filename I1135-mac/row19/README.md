# row19: P6 route 3, the O(1/j) cancellations (#1135, row 19)

Logs of `lean/DSS/Route3Cancel.lean` at choptuik-large-d d8b94506 (branch wip/i1135-lean-paper), Mathlib v4.34.1,
Nathan's Mac (arm64), LEAN_NUM_THREADS=2, nice 10.

| file | command (from lean/) | exit |
| --- | --- | --- |
| build1135g.log | lake build DSS | 0 |
| mf1135g.log | lake env lean review/MustFail1135g.lean (33 breaks, 34 errors) | 1 |
| ax1135g.log | lake env lean review/Axioms1135g.lean (35 theorems: propext, Classical.choice, Quot.sound) | 0 |
| ci1135g.log | python3 review/ci_review.py | 0 |
| cn1135g.log | python3 check_numbers.py --selftest (from the repository root) | 0 |

mkmustfail1135g.py and mkaxioms1135g.py wrote the two review files. Every break fails with at least one error and none
with an unknown identifier.
