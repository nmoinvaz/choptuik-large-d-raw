"""Write review/Axioms1135m.lean: `#print axioms` for every theorem and lemma of DSS/LemmaB50.lean. Run from
lean/."""
import re

src = open("DSS/LemmaB50.lean", encoding="utf-8").read()
names = ["DSS.LemmaB50." + n for n in re.findall(r"\n(?:theorem|lemma) (\S+)", src)]
head = """import DSS

/-!
Axioms of the #1135 lemmas for row 12 of proof/FORMAL.md (Lemma B5.0 of proof/C_selection.md §9: the exact
equations in the inner variables are 𝓘 + ν²𝓠₁ + ν⁴𝓠₂, also for the M-harmonic model) and their controls: every
theorem and lemma of `DSS/LemmaB50.lean`. Run from `lean/` after `lake build`:

    lake env lean review/Axioms1135m.lean
-/
"""
open("review/Axioms1135m.lean", "w", encoding="utf-8").write(
    head + "\n" + "".join("#print axioms %s\n" % n for n in names))
print(len(names), "theorems and lemmas;", sum(".control_" in n for n in names), "controls")
