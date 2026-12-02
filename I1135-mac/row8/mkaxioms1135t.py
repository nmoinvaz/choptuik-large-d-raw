"""Write review/Axioms1135t.lean: `#print axioms` for every theorem of DSS/Proposition4.lean. Run from
lean/."""
import re

src = open("DSS/Proposition4.lean", encoding="utf-8").read()
names = ["DSS.Proposition4." + n for n in re.findall(r"\n(?:theorem|lemma) (\S+)", src)]
head = """import DSS

/-!
Axioms of the #1135 theorems for row 8 of proof/FORMAL.md (Proposition 4 of paper/math: the singularities and the
branch of H, the constants K_ℓ, the ℓ = −1 weight, the Gamma ratio, Lemma product and the x-interval) and their
controls: every theorem of `DSS/Proposition4.lean`. Run from `lean/` after `lake build`:

    lake env lean review/Axioms1135t.lean
-/
"""
open("review/Axioms1135t.lean", "w", encoding="utf-8").write(
    head + "\n" + "".join("#print axioms %s\n" % n for n in names))
print(len(names), "theorems and lemmas;", sum(".control_" in n for n in names), "controls")
