# row11: Lemma B2(M), the fast eigenvalues of the order-n part (#1135, row 11)

Logs of `lean/DSS/FastEigenvalues.lean` at choptuik-large-d 365e2443 (branch wip/i1135-lean-paper), Mathlib
v4.34.1, Nathan's Mac (arm64), LEAN_NUM_THREADS=2, nice 10.

| file | command (from lean/) | exit |
| --- | --- | --- |
| build1135f.log | lake build DSS | 0 |
| mf1135f.log | lake env lean review/MustFail1135f.lean (12 breaks, 16 errors) | 1 |
| ax1135f.log | lake env lean review/Axioms1135f.lean (14 theorems: propext, Classical.choice, Quot.sound) | 0 |
| ci1135f.log | python3 review/ci_review.py | 0 |
| cn1135f.log | python3 check_numbers.py --selftest (from the repository root) | 0 |

mkmustfail1135f.py and mkaxioms1135f.py wrote the two review files. Every break fails with at least one error and none
with an unknown identifier. The build log predates a change to the module's doc comment only; the build after it
also passed.
