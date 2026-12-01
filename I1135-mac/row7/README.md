# row7: Proposition 3 of the math paper, the fast mode and its transport (#1135, row 7)

Logs of `lean/DSS/Proposition3.lean` at choptuik-large-d 5a4d4189 (branch wip/i1135-lean-paper; the Lean file is
unchanged since 05ac426d), Mathlib v4.34.1, Nathan's Mac (arm64), LEAN_NUM_THREADS=2, nice 10.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135

| file | command (from lean/) | exit |
| --- | --- | --- |
| gen.log | python gen.py: Q3 and Q4 by sympy (written to Q.lean), and checks that the hand-written lin3, lin4, T30, T31, T40, T41 of the Lean file are the derivative of E3, E4 and its h⁰, h² coefficients | 0 |
| build.log | lake build DSS | 0 |
| mf.log | lake env lean review/MustFail1135k.lean (42 breaks, 51 errors) | 1 |
| ax.log | lake env lean review/Axioms1135k.lean (46 theorems: propext, Classical.choice, Quot.sound) | 0 |
| ci.log | python3 review/ci_review.py | 0 |
| cn.log | python3 check_numbers.py --selftest (from the repository root, after the FORMAL.md edit) | 0 |

mkmustfail1135k.py (argument: the error count for the header) and mkaxioms1135k.py wrote the two review files. Every
break fails with at least one error inside its own proof script, none with an unknown identifier and none by a
heartbeat timeout. gen.py has no control of its own: its identities are proved in Lean (`expand3`, `expand4`), and
the MustFail file breaks each. A first ci_review run failed: the `orders_vanish` break with T1 = 0 dropped failed on
an unknown name; it was replaced by T1 = 1 (choptuik-large-d 5a4d4189), and the rerun above passed.
