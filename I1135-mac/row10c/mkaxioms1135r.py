"""Write review/Axioms1135r.lean: `#print axioms` for every theorem of DSS/Lambda2Linear.lean. Run from
lean/."""
import re

src = open("DSS/Lambda2Linear.lean", encoding="utf-8").read()
names = ["DSS.Lambda2Linear." + n for n in re.findall(r"\n(?:theorem|lemma) (\S+)", src)]
head = """import DSS

/-!
Axioms of the #1135 theorems for row 10 (c) of proof/FORMAL.md (Proposition 5 (i)–(ii) of the math paper: the
symmetries of the heat system, the ε-derivative of the family t + εη, the linearized inner equations and the λ = 2
mode) and their controls: every theorem of `DSS/Lambda2Linear.lean`. Run from `lean/` after `lake build`:

    lake env lean review/Axioms1135r.lean
-/
"""
open("review/Axioms1135r.lean", "w", encoding="utf-8").write(
    head + "\n" + "".join("#print axioms %s\n" % n for n in names))
print(len(names), "theorems and lemmas;", sum(".control_" in n for n in names), "controls")
