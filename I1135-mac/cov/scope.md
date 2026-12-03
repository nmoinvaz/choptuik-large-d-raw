**Scope: ci_review.py coverage check, every theorem reviewed** (t5k, queued after row 15; estimate 4 h)

Today `ci_review.py` judges each review file on its own, and nothing ties the files to the library. A survey at 9ade7b31 used Lean's own list of the DSS theorems: every theorem with a source range, without the generated (`mk.inj`, `eq_def`, ...), internal and structure-field ones. Its results:

| | theorems |
| --- | --- |
| in the library (82 modules) | 2679 |
| controls by name (`control_*`, `*_control`, `*_control_*`) | 245, plus `DarbouxH.control_of`, a true lemma with a break |
| printed by no Axioms file | 40: Krawczyk 12, NonVacuous 13, KrawczykN 6, M3exc1/2 and their Wide 6, InnerConstant 1, Proposition1's `Seqs.ext` and `ext_iff` (made by `@[ext]`) 2 |
| other than controls, broken by no MustFail file under the `wrong_<name>` rule | 417 |

About 20 of the 417 are broken under other names: MustFail.lean 3, MustFail1130 5, MustFail1133 9, and `Fast_with`, `Fast_dPhi_mul`, `RealProducts_invA` and `RealProducts_jac` in k and zg. By module group, the 417 are:

| group | not broken by the rule |
| --- | --- |
| Proposition1 (row 6 breaks "13 of the lemmas") | 199 |
| forms A/S, band 1, momentum constraint, Möbius form (#1130, #1133; 14 broken under other names) | 65 |
| Route3Tail and Head (MustFail1135b breaks "33 of the lemmas") and Route3HeadChecks' 31 kernel checks (left out by zv–zz) | 61 |
| the Krawczyk certificates and their modules (#1077 broke three verdicts) | 54 |
| FastEigenvaluesMReal ("33 of the file's 68"; 2 under other names) | 34 |
| Proposition2 (MustFail1135c breaks "52 of the lemmas") and Proposition3 (2 under other names) | 4 |

The gaps that remain after the map are in rows that FORMAL.md says break a subset, or in the #1077 certificates. All 27 FORMAL.md claims that a set of files breaks all of its theorems other than the controls match the measured count. Those are the 26 of the form "restates all N theorems" (k's 42 once its two underscore names are mapped), and zv–zz's 120 of 157 with six controls and 31 kernel checks left out. So no claim is false; the gaps are by design.

Plan:
1. `review/Theorems.lean` (must compile) prints Lean's list of the library's theorems, with the filters above.
2. `review/coverage.txt` lists:
   - the breaks under other names, with their targets;
   - the names that say control but are not controls, and the reverse;
   - each theorem not yet printed or broken, with its reason (the row that broke a subset).
3. `ci_review.py` takes the printed names from the Axioms outputs it already runs. It takes the break targets from the MustFail sources, with comments stripped and namespaces tracked. It fails on any of these:
   - a theorem neither covered nor listed;
   - a break whose target is not a theorem;
   - a list line that names no theorem;
   - a listed theorem that is now covered, so the list can only shrink.

   Six new controls must each be caught: a printed name dropped, a break dropped, a planted theorem, a planted break with no target, and planted list lines for a missing theorem and for a covered theorem.
4. The 38 missing prints go into a new `review/Axioms1135cov.lean`.
5. An independent check runs each MustFail file through Lean with an appended `#eval`. It lists the break names that Lean declared, and compares them with the parser's. It shares with the parser the files and the `wrong_` naming rule. Each mapped break's statement is diffed against its target's.
6. Then `ci_review.py` (exit 0, controls caught), `check_numbers.py --selftest`, lean/README.md's ci_review line, and raw output in I1135-mac/cov/.

Not in scope: writing the roughly 400 missing breaks. They are the recommended follow-up, by row and largest first (Proposition1, 199). Proposition 3's uniformity in n follows this item.
