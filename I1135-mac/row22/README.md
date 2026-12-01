# row22: the l = 2 operator as the l = 0 operator conjugated by sY (#1135, row 22)

Logs of `lean/DSS/L2Operator.lean` at choptuik-large-d 4a87d6e6 (branch wip/i1135-lean-paper), Mathlib v4.34.1,
Nathan's Mac (arm64), LEAN_NUM_THREADS=2, nice 10.

| file | command (from lean/) | exit |
| --- | --- | --- |
| rows.log | python rows.py: `l2_mode.natural_raw(0, "half", None, ["W", "E^t_t"])`, the rows transcribed into Lean | 0 |
| compile_R.log | lake env lean on the file before it moved into DSS/ (empty: no messages) | 0 |
| build1135i.log | lake build DSS | 0 |
| mf1135i.log | lake env lean review/MustFail1135i.lean (22 breaks, 24 errors) | 1 |
| ax1135i.log | lake env lean review/Axioms1135i.lean (25 theorems: propext, Classical.choice, Quot.sound) | 0 |
| ci1135i.log | python3 review/ci_review.py | 0 |
| cn1135i.log | python3 check_numbers.py --selftest (from the repository root) | 0 |

mkmustfail1135i.py and mkaxioms1135i.py wrote the two review files. Every break fails with at least one error, none
with an unknown identifier and none by a heartbeat timeout. rows.py runs from solver/inner_pert (it imports l2_mode).
