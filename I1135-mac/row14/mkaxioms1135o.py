"""Write review/Axioms1135o.lean: `#print axioms` for every theorem and lemma of DSS/LemmaB8.lean. Run from
lean/."""
import re

src = open("DSS/LemmaB8.lean", encoding="utf-8").read()
names = ["DSS.LemmaB8." + n for n in re.findall(r"\n(?:theorem|lemma) (\S+)", src)]
head = """import DSS

/-!
Axioms of the #1135 lemmas for row 14 of proof/FORMAL.md (Lemmas B8.1–B8.2 of proof/C_selection.md §11: Re Φ is
non-decreasing along the progressive paths P_x, the anti-Stokes curve and the Stokes line x > 1 on Σ⁺) and their
controls: every theorem and lemma of `DSS/LemmaB8.lean`. Run from `lean/` after `lake build`:

    lake env lean review/Axioms1135o.lean
-/
"""
open("review/Axioms1135o.lean", "w", encoding="utf-8").write(
    head + "\n" + "".join("#print axioms %s\n" % n for n in names))
print(len(names), "theorems and lemmas;", sum(".control_" in n for n in names), "controls")
