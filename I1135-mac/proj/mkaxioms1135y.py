"""Write review/Axioms1135y.lean: `#print axioms` for every theorem of DSS/Proposition1Proj.lean. Run from lean/."""
import re

src = open("DSS/Proposition1Proj.lean", encoding="utf-8").read()
stack, names = [], []
for line in src.split("\n"):
    m = re.match(r"namespace (\S+)$", line)
    if m:
        stack.append(m.group(1))
    elif re.match(r"(noncomputable )?section\b", line):
        stack.append("")
    elif re.match(r"end\b", line):
        stack.pop()
    m = re.match(r"(?:@\[simp\] )?(?:theorem|lemma) (\S+)", line)
    if m:
        names.append(".".join([s for s in stack if s] + [m.group(1)]))
assert not stack, stack
head = """import DSS

/-!
Axioms of the #1135 theorems for def:Mmodel's per-product projection (row 6 of proof/FORMAL.md) and their controls:
every theorem of `DSS/Proposition1Proj.lean`. Run from `lean/` after `lake build`:

    lake env lean review/Axioms1135y.lean
-/
"""
open("review/Axioms1135y.lean", "w", encoding="utf-8").write(
    head + "\n" + "".join("#print axioms %s\n" % n for n in names))
print(len(names), "theorems and lemmas;", sum(".control_" in n for n in names), "controls")
