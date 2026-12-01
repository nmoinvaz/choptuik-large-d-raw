"""Write review/Axioms1135n.lean: `#print axioms` for every theorem and lemma of DSS/LemmaB51.lean. Run from
lean/."""
import re

src = open("DSS/LemmaB51.lean", encoding="utf-8").read()
names = ["DSS.LemmaB51." + n for n in re.findall(r"\n(?:theorem|lemma) (\S+)", src)]
head = """import DSS

/-!
Axioms of the #1135 lemmas for row 13 of proof/FORMAL.md (Lemma B5.1 (1)–(2) of proof/C_selection.md §10.1: the
phase Φ continued into the upper (lower) quadrant is w + iπ/2 (w − iπ/2), and nw = 1/(2u) + 1/(4nu²) + …) and their
controls: every theorem and lemma of `DSS/LemmaB51.lean`. Run from `lean/` after `lake build`:

    lake env lean review/Axioms1135n.lean
-/
"""
open("review/Axioms1135n.lean", "w", encoding="utf-8").write(
    head + "\n" + "".join("#print axioms %s\n" % n for n in names))
print(len(names), "theorems and lemmas;", sum(".control_" in n for n in names), "controls")
