"""Write review/Axioms1135p.lean: `#print axioms` for every theorem of DSS/HeatForm.lean. Run from
lean/."""
import re

src = open("DSS/HeatForm.lean", encoding="utf-8").read()
names = ["DSS.HeatForm." + n for n in re.findall(r"\n(?:theorem|lemma) (\S+)", src)]
head = """import DSS

/-!
Axioms of the #1135 theorems for row 9 of proof/FORMAL.md (the heat form of the inner problem, GAMMA.md §3: the
change of variables turns the inner residuals into √2 s, 2s√s and 2s times the heat residuals, and for ω ≠ 0 the two
systems are equivalent) and their controls: every theorem of `DSS/HeatForm.lean`. Run from `lean/` after `lake build`:

    lake env lean review/Axioms1135p.lean
-/
"""
open("review/Axioms1135p.lean", "w", encoding="utf-8").write(
    head + "\n" + "".join("#print axioms %s\n" % n for n in names))
print(len(names), "theorems and lemmas;", sum(".control_" in n for n in names), "controls")
