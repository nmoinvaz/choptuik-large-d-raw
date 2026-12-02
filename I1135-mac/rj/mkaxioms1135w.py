"""Write review/Axioms1135w.lean: `#print axioms` for every theorem of DSS/Route3Interior.lean. Run from lean/."""
import re

FILES = [("DSS/Route3Interior.lean", "DSS.Route3Interior")]
names = []
for path, ns in FILES:
    src = open(path, encoding="utf-8").read()
    names += [ns + "." + n for n in re.findall(r"\n(?:theorem|lemma) (\S+)", src)]
head = """import DSS

/-!
Axioms of the #1135 theorems for route 3's interior r_j (notes/P6_route3.md §10.1, B3 and B5: the triples, the bound
|r_j| ≤ CrTot ν P |p|/j² and the hypothesis `hr` of `tail_minus`, `tail_zero` and `tail_plus`) and their controls: every
theorem of `DSS/Route3Interior.lean`. Run from `lean/` after `lake build`:

    lake env lean review/Axioms1135w.lean
-/
"""
open("review/Axioms1135w.lean", "w", encoding="utf-8").write(
    head + "\n" + "".join("#print axioms %s\n" % n for n in names))
print(len(names), "theorems and lemmas;", sum(".control_" in n for n in names), "controls")
