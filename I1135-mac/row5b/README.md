# row5b: the connection formula of Proposition 2 (#1135, row 5)

Logs of `lean/DSS/Proposition2Connection.lean` at choptuik-large-d 75303a8e (branch wip/i1135-lean-paper), Mathlib
v4.34.1, Nathan's Mac (arm64), LEAN_NUM_THREADS=2, nice 10.

| file | command (from lean/) | exit |
| --- | --- | --- |
| build1135d.log | lake build DSS | 0 |
| mf1135d.log | lake env lean review/MustFail1135d.lean (26 breaks, 34 errors) | 1 |
| ax1135d.log | lake env lean review/Axioms1135d.lean (29 theorems: propext, Classical.choice, Quot.sound) | 0 |
| ci1135d.log | python3 review/ci_review.py | 0 |
| cn1135d.log | python3 check_numbers.py --selftest (from the repository root) | 0 |

mkmustfail1135d.py and mkaxioms1135d.py wrote the two review files.
