"""Write review/Axioms1135q.lean: `#print axioms` for every theorem of DSS/DarbouxSigma.lean. Run from
lean/."""
import re

src = open("DSS/DarbouxSigma.lean", encoding="utf-8").read()
names = ["DSS.DarbouxSigma." + n for n in re.findall(r"\n(?:theorem|lemma) (\S+)", src)]
head = """import DSS

/-!
Axioms of the #1135 theorems for row 16 of proof/FORMAL.md (the Darboux telescoping of σ₁, D_entire.md §6: the exact
split of the increment into F, ρG and the left-out sum, the j² limits of F and G, the bounds and monotonicity of r_m,
log-convexity of t_l and summation by parts) and their controls: every theorem of `DSS/DarbouxSigma.lean`. Run from
`lean/` after `lake build`:

    lake env lean review/Axioms1135q.lean
-/
"""
open("review/Axioms1135q.lean", "w", encoding="utf-8").write(
    head + "\n" + "".join("#print axioms %s\n" % n for n in names))
print(len(names), "theorems and lemmas;", sum(".control_" in n for n in names), "controls")
