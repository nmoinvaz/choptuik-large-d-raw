# row20: P6 route 3, the hand lemmas B2 and B3 (#1135, row 20)

Logs of `lean/DSS/Route3Weights.lean` at choptuik-large-d 930d735c (branch wip/i1135-lean-paper), Mathlib v4.34.1,
Nathan's Mac (arm64), LEAN_NUM_THREADS=2, nice 10.

| file | command (from lean/) | exit |
| --- | --- | --- |
| build1135h.log | lake build DSS | 0 |
| mf1135h.log | lake env lean review/MustFail1135h.lean (42 breaks, 44 errors) | 1 |
| ax1135h.log | lake env lean review/Axioms1135h.lean (46 theorems: propext, Classical.choice, Quot.sound) | 0 |
| ci1135h.log | python3 review/ci_review.py | 0 |
| cn1135h.log | python3 check_numbers.py --selftest (from the repository root) | 0 |

mkmustfail1135h.py and mkaxioms1135h.py wrote the two review files. Every break fails with at least one error, none
with an unknown identifier and none by a heartbeat timeout.
