# row23: the l = 2 forcing identity F2 + F0 = L0[(0, Phi_s)] (#1135, row 23)

Logs of `lean/DSS/L2Forcing.lean` at choptuik-large-d 571d9f7b (branch wip/i1135-lean-paper; the Lean file is
unchanged since 24fd7920), Mathlib v4.34.1, Nathan's Mac (arm64), LEAN_NUM_THREADS=2, nice 10.

| file | command (from lean/) | exit |
| --- | --- | --- |
| jets.log | python jets.py ../solver/inner_pert/data/l2_c2_forcing.json: the on-shell s-derivatives in t-jets by a reduction written for this row (not l2_mode's), the source of the jet formulas in the Lean file | 0 |
| transcribe.log | python transcribe.py DSS/L2Forcing.lean ../solver/inner_pert/data/l2_c2_forcing.json: F2W, F2E, F0W, F0E, GW and GE of the Lean file against the JSON's l2, l0 and G, by sympy | 0 |
| transcribe_mutate3.log | the same with --mutate=3 (the exponent of P1^2 in F2W doubled): the control | 1 |
| compile_F.log | lake env lean on the file before it moved into DSS/ (empty: no messages) | 0 |
| build.log | lake build DSS | 0 |
| mf.log | lake env lean review/MustFail1135j.lean (57 breaks, 59 errors) | 1 |
| ax.log | lake env lean review/Axioms1135j.lean (61 theorems: propext, Classical.choice, Quot.sound) | 0 |
| ci.log | python3 review/ci_review.py | 0 |
| cn.log | python3 check_numbers.py --selftest (from the repository root, after the FORMAL.md edit) | 0 |

mkmustfail1135j.py and mkaxioms1135j.py wrote the two review files. Every break fails with at least one error inside
its own proof script (`wave` at three steps), none with an unknown identifier and none by a heartbeat timeout. jets.py
has no control of its own: its formulas are proved in Lean (`phi_s`, ..., `Y_s`), and the MustFail file breaks each.
