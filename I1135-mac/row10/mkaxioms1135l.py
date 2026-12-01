"""Write review/Axioms1135l.lean: `#print axioms` for every theorem and lemma of DSS/Lambda2Mode.lean. Run from
lean/."""
import re

src = open("DSS/Lambda2Mode.lean", encoding="utf-8").read()
names = ["DSS.Lambda2Mode." + n for n in re.findall(r"\n(?:theorem|lemma) (\S+)", src)]
head = """import DSS

/-!
Axioms of the #1135 lemmas for row 10 of proof/FORMAL.md (the λ = 2 mode of GAMMA.md §4, parts (a) and (b): the
s-shift's coefficients a_k, h_m and the gauge condition P + ωP′ = −2F²) and their controls: every theorem and lemma
of `DSS/Lambda2Mode.lean`. Run from `lean/` after `lake build`:

    lake env lean review/Axioms1135l.lean
-/
"""
open("review/Axioms1135l.lean", "w", encoding="utf-8").write(
    head + "\n" + "".join("#print axioms %s\n" % n for n in names))
print(len(names), "theorems and lemmas;", sum(".control_" in n for n in names), "controls")
