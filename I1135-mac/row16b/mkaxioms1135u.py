"""Write review/Axioms1135u.lean: `#print axioms` for every theorem of DSS/DigammaSeries.lean,
DSS/DarbouxSigmaF.lean, DSS/DarbouxSigmaC.lean and DSS/DarbouxSigmaB.lean. Run from lean/."""
import re

FILES = [("DSS/DigammaSeries.lean", "DSS.DigammaSeries"), ("DSS/DarbouxSigmaF.lean", "DSS.DarbouxSigmaF"),
         ("DSS/DarbouxSigmaC.lean", "DSS.DarbouxSigmaC"), ("DSS/DarbouxSigmaB.lean", "DSS.DarbouxSigmaB")]
names = []
for path, ns in FILES:
    src = open(path, encoding="utf-8").read()
    names += [ns + "." + n for n in re.findall(r"\n(?:theorem|lemma) (\S+)", src)]
head = """import DSS

/-!
Axioms of the #1135 theorems for row 16 part B of proof/FORMAL.md (§6 of paper/physics: the digamma series, the
closed form of the F sum, the bound C₂ = 1/40 on the G⁽²⁾ tail and the bound C₃ = 110.3 on the rest) and their
controls: every theorem of `DSS/DigammaSeries.lean`, `DSS/DarbouxSigmaF.lean`, `DSS/DarbouxSigmaC.lean` and
`DSS/DarbouxSigmaB.lean`. Run from `lean/` after `lake build`:

    lake env lean review/Axioms1135u.lean
-/
"""
open("review/Axioms1135u.lean", "w", encoding="utf-8").write(
    head + "\n" + "".join("#print axioms %s\n" % n for n in names))
print(len(names), "theorems and lemmas;", sum(".control_" in n for n in names), "controls")
