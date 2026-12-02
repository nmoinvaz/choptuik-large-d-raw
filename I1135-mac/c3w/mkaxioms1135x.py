"""Write review/Axioms1135x.lean: `#print axioms` for every theorem of DSS/DarbouxSigmaBw.lean. Run from lean/."""
import re

src = open("DSS/DarbouxSigmaBw.lean", encoding="utf-8").read()
names = ["DSS.DarbouxSigmaBw." + n for n in re.findall(r"\n(?:theorem|lemma) (\S+)", src)]
head = """import DSS

/-!
Axioms of the #1135 theorems for C₃ at the ω of §6.5's table (row 16 part B of proof/FORMAL.md, proof/D_entire.md
§6.3 and §6.5: C₃ = 105.45, 109.80 and 114.32 at 0.99, 1 and 1.01 ω∞ for J = 1600, 113.07 at ω∞ for J = 200) and
their controls: every theorem of `DSS/DarbouxSigmaBw.lean`. Run from `lean/` after `lake build`:

    lake env lean review/Axioms1135x.lean
-/
"""
open("review/Axioms1135x.lean", "w", encoding="utf-8").write(
    head + "\n" + "".join("#print axioms %s\n" % n for n in names))
print(len(names), "theorems and lemmas;", sum(".control_" in n for n in names), "controls")
