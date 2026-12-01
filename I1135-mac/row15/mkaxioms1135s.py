"""Write review/Axioms1135s.lean: `#print axioms` for every theorem of DSS/LemmaB6P.lean. Run from
lean/."""
import re

src = open("DSS/LemmaB6P.lean", encoding="utf-8").read()
names = ["DSS.LemmaB6P." + n for n in re.findall(r"\n(?:theorem|lemma) (\S+)", src)]
head = """import DSS

/-!
Axioms of the #1135 theorems for row 15 of proof/FORMAL.md (Lemma B6′ of proof/C_selection.md §12: the phase,
the transport, the Laplace bound and the Gronwall bounds) and their controls: every theorem of
`DSS/LemmaB6P.lean`. Run from `lean/` after `lake build`:

    lake env lean review/Axioms1135s.lean
-/
"""
open("review/Axioms1135s.lean", "w", encoding="utf-8").write(
    head + "\n" + "".join("#print axioms %s\n" % n for n in names))
print(len(names), "theorems and lemmas;", sum(".control_" in n for n in names), "controls")
