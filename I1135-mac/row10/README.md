# I1135-mac/row10: Lean review runs for FORMAL.md row 10 (a)-(b), the λ = 2 mode of GAMMA.md §4

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135
Code: `lean/DSS/Lambda2Mode.lean`, branch `wip/i1135-lean-paper` at b5dc7705.

| file | command (from `lean/` unless noted) | exit |
| --- | --- | --- |
| `mkaxioms1135l.py` | `python3 scratch1135/r10/mkaxioms1135l.py` (writes `review/Axioms1135l.lean`) | 0 |
| `mkmustfail1135l.py` | `python3 scratch1135/r10/mkmustfail1135l.py 56` (writes `review/MustFail1135l.lean`) | 0 |
| `build.log` | `lake build DSS` | 0 |
| `mf.log` | `lake env lean review/MustFail1135l.lean` (56 errors, as required) | 1 |
| `perbreak.py` | `python3 scratch1135/r10/perbreak.py` (each of 47 breaks has an error; none unknown-name or timeout) | 0 |
| `ax.log` | `lake env lean review/Axioms1135l.lean` (53 declarations, propext, Classical.choice, Quot.sound) | 0 |
| `ci.log` | `python3 review/ci_review.py` | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root) | 0 |
