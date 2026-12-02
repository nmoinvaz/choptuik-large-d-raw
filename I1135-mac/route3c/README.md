# I1135-mac/route3c: route 3's hC component 0 (§10.2's sup, family ν of μ = ν) in Lean (row 21), pilot timing, independent check and review logs

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python 3.14.7 from venv-314 with
mpmath 1.3.0, sympy 1.14.0 and numpy 2.5.4.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135 (scope post: issuecomment-7349513391)

Code: `lean/DSS/Route3Sup.lean` at e8ee842d; `lean/review/Axioms1135zj.lean`, `lean/review/MustFail1135zj.lean`,
proof/FORMAL.md and lean/README.md at 144fd0ac; all of choptuik-large-d, branch wip/i1135-lean-paper (on main
e6318998).

| file | command (from lean/ unless noted) | exit |
| --- | --- | --- |
| `t1.log`, `t1b.log` | `lake env lean scratch1135/route3c/T1.lean`: pilot step (1), C·Q = p(P_R + iP_I) in one step (4, then 3 errors: an ambiguous term, simp and ring left the reduction mod I² + 1 open) | 1 |
| `t2.log` | `lake env lean scratch1135/route3c/T2.lean`: step (1) in two steps, the identity with I a free atom (`Pab`) and its reduction (`Pab_red`) | 0 |
| `t3.log` | `T3.lean`: steps (2) and (3), the 25 × 25 cover (625 boxes) in one `decide +kernel` (34.4 s user, 52 s wall) | 0 |
| `t3c.log` | `T3c.lean`: the 13 × 13 cover evaluates to false (10.7 s user) | 0 |
| `t3b.log`, `t3b_stopped.txt` | `T3b.lean`: the 48 × 48 cover (2304 boxes) in one `decide +kernel`; stopped by hand at 16:18:10 UTC, unfinished, after 22:00 wall and 10:06 CPU (`t3b.log` is empty) | stopped |
| `t4.log` | `T4.lean`: 12 of the 48 rows of the 48 × 48 cover, one `decide +kernel` each (31.6 s user, 59.8 s wall) | 0 |
| `t5.log` | `T5.lean`: all 48 rows of the 48 × 48 cover (126.3 s user, 3:02 wall) | 0 |
| `c1.log` | `lake env lean DSS/Route3Sup.lean`, first compile (3 errors, fixed in the proof with no statement changed) | 1 |
| `c2.log` | `lake env lean DSS/Route3Sup.lean` (68 s user, 1:39 wall) | 0 |
| `build1.log` | `lake build DSS` with `Route3Sup.lean` (74 s user, 2:10 wall) | 0 |
| `check.log` | `python3 check_c.py` (from this folder): parts (1)–(4) of its docstring (52 s) | 0 |
| `check_defs.log` | `python3 check_c.py --mutate=defs` (ψ term doubled in the transcription; (1) must fail) | 1 |
| `check_ident.log` | `python3 check_c.py --mutate=ident` (P_R's coefficient 60 → 61; (1) must fail) | 1 |
| `check_S.log` | `python3 check_c.py --mutate=S` (1 in place of 1.1028; (2) must fail) | 1 |
| `check_K105.log` | `python3 check_c.py --mutate=K105` (1.05 in place of 1.1028 in the mirror; (3) must fail) | 1 |
| `check_wit.log` | `python3 check_c.py --mutate=wit` (each mutated statement judged by its true statement's test; (4) must fail, all 31) | 1 |
| `axioms.log` | `lake env lean review/Axioms1135zj.lean` (33 theorems, propext, Classical.choice, Quot.sound) | 0 |
| `mustfail.log` | `lake env lean review/MustFail1135zj.lean` (35 errors, as required) | 1 |
| `perbreak.log` | `python3 scratch1135/rj/perbreak.py zj scratch1135/route3c/mustfail.log` (each of 31 breaks has an error; none has only name errors or a timeout) | 0 |
| `mustfail_drop.log` | `mustfail.log` without the error line of the break `wrong_C_zero_nu_le` | |
| `perbreak_mut_drop.log` | `perbreak.py zj scratch1135/route3c/mustfail_drop.log` (that break has no error; must fail) | 1 |
| `build_ci.log` | `lake build DSS` at 144fd0ac, before `ci_review.py` | 0 |
| `ci.log` | `python3 review/ci_review.py` at 144fd0ac (79 review files PASS, 156 controls caught; `ci.time`: 1092 s) | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root; 2262 of 2262 checks pass and reject a shifted value) | 0 |

`check_c.py` runs no Lean. Part 1 computes C_ν at 84 points (ν from 3 to 101, j from 2ν to 10⁷, p = 1 and −2) at 40
digits three ways: from `route3_bound.families('0')` (`route3_cancel.tail()`, sympy), from a transcription of the
Lean definitions (near, far, single, Cg with the inputs M3), and as p(P_R + iP_I)/Q with the P_R, P_I it parses from
the Lean file; and it compares ‖C‖²·4j⁴∏F with p²ν²(n_R² + n_I²), with famNu's lists parsed from the Lean file.
Part 2 takes the sup of j²|C_ν|/(|p|ν) from `tail()`'s rational function alone: every integer j in [2ν, 4000], 200
values of j up to 10⁹ and j = ∞, for ν = 3..400, and a 401 × 601 grid of the region s ∈ [0, 1/3], u ∈ [0, 1/2].
Part 3 mirrors the Lean box check in exact fractions. Part 4 checks that each statement of MustFail1135zj is false at
the point its docstring names, and that the true statement holds there or its hypotheses fail.

Shared with the Lean proof: the transcription of the definitions, the polynomials P_R, P_I, n_R, n_I and F_c (parsed
from the Lean file), and in part 3 the design of the box evaluator (corner bounds per monomial). Not shared: `tail()`
and `route3_bound.py` (part 1's reference, part 2's sup), the proofs of the identities and of the evaluator's
soundness, and Lean's `ring`, `norm_num` and kernel arithmetic.

Results (numerical evidence). Part 1: largest relative differences to `tail()` of 2.47×10⁻³⁵ (transcription) and
6.84×10⁻⁴¹ (p(P_R + iP_I)/Q), and 9.29×10⁻⁴¹ for the norm identity (bound 10⁻³⁰). Part 2: the largest
j²|C_ν|/(|p|ν) is 1.0067538, at ν = 3 as j → ∞ (s = 1/3, u = 0), both over ν = 3..400 and on the grid; at ν = 3,
j = 10⁴ it is 1.006100732; ω = 3.82213589362. Part 3: the 25 × 25 cover passes, the 13 × 13 cover fails, the 48 rows
of the 48 × 48 cover pass. Part 4: 31 of 31. The mutations give part 1 at 1.66×10⁶ relative (`defs`, with part 4 at
25 of 31), part 1 at 6.12×10⁻⁴ (`ident`, part 4 at 28 of 31), part 2 above the bound 1 (`S`), the 25 × 25 cover
failing (`K105`, part 4 at 30 of 31) and part 4 at 0 of 31 (`wit`).

Pilot timing. The scope post's stop rule: "the pilot ends as 'why not' if (1)–(3) are not done in 6 h, if the kernel
check of the 2304 boxes takes more than 10 min, or if the Lean enclosure misses 1.1028 at 4× the boxes". Steps (1)–(3)
were done in about 1.5 h (the scope post at 14:59 UTC to `t5.log` at 16:25 UTC), and the enclosure reaches 1.1028 at 625
boxes, a quarter of the 2304 planned. The time clause fired as written: one `decide +kernel` over the 2304 boxes ran
past 10 min (T3b, 10:06 CPU when stopped). The same 2304 boxes as 48 row theorems take 126 s CPU (T5): the kernel's
time for one decide grows much faster than its number of boxes (625 boxes in 34 s, 2304 unfinished at 606 s CPU).
`Route3Sup.lean` uses the 25 × 25 cover in one decide.

Scripts: `pilot_c.py` (the scope post's emulation of the box check in exact fractions), `ident_c.py` (C·2ν²∏g = pÑ
against `route3_bound.py`'s N, sympy), `gen_c.py` and `gen_c2.py` (the identity and its reduction mod I² + 1;
`gen_c.json`, `gen_c2.json`), `gen_lean.py` and `gen_lean2.py` (the Lean text; `gen_lean.out`, `gen_lean2.out`),
`mirror_c.py` (the pilot's mirror of the Lean box check), `mkaxioms1135zj.py` and `mkmustfail1135zj.py` (the two
review files: `python3 scratch1135/route3c/mkmustfail1135zj.py 35` from lean/), `edit_docs.py` (the FORMAL.md and
lean/README.md text: `python3 lean/scratch1135/route3c/edit_docs.py 35` from the worktree root).

Failures on the way: T1 tried the identity and its reduction mod I² + 1 in one step (4, then 3 errors); T2 splits it
in two. The first compile of `Route3Sup.lean` had a rewrite that found no match, an argument of the wrong type and a
linarith that failed; all were fixed in the proof, and no statement changed. `lake build -j 2` is refused (lake has
no `-j` option). `check_c.py`'s part 4 first stopped on an IndexError (a monomial missing from a witness), fixed before
the logged runs. T3b was stopped by hand under the stop rule. The first draft of the FORMAL.md text said part 2 scans
every j; it now names the values of j scanned.
