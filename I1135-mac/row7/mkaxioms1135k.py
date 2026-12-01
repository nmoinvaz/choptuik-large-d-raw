"""Write review/Axioms1135k.lean: `#print axioms` for every theorem of DSS/Proposition3.lean. Run from lean/."""
import re

stack, names = [], []
for line in open("DSS/Proposition3.lean", encoding="utf-8"):
    m = re.match(r"(?:noncomputable )?section(?: (\S+))?\s*$", line)
    if m:
        stack.append(("sec", m.group(1)))
        continue
    m = re.match(r"namespace (\S+)\s*$", line)
    if m:
        stack.append(("ns", m.group(1)))
        continue
    if re.match(r"end(?: \S+)?\s*$", line):
        stack.pop()
        continue
    m = re.match(r"(?:@\[[^\]]*\] )?theorem (\S+)", line)
    if m:
        n = m.group(1)
        names.append(n[len("_root_."):] if n.startswith("_root_.") else
                     ".".join([x for k, x in stack if k == "ns"] + [n]))
assert not stack, stack
head = """import DSS

/-!
Axioms of the #1135 lemmas for row 7 of proof/FORMAL.md (Proposition 3 of the math paper: the fast mode, its
transport equation eq:transport and the solution eq:transportsol along the characteristics) and their controls:
every theorem of `DSS/Proposition3.lean`. Run from `lean/` after `lake build`:

    lake env lean review/Axioms1135k.lean
-/
"""
open("review/Axioms1135k.lean", "w", encoding="utf-8").write(
    head + "\n" + "".join("#print axioms %s\n" % n for n in names))
print(len(names), "theorems;", sum(".control_" in n for n in names), "controls")
