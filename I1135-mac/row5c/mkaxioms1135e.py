"""Write review/Axioms1135e.lean: `#print axioms` for every theorem of DSS/Proposition2Selection.lean. Run from lean/."""
import re

stack, names = [], []
for line in open("DSS/Proposition2Selection.lean", encoding="utf-8"):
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
Axioms of the #1135 lemmas for row 5 of proof/FORMAL.md (Proposition 2 of the math paper: the selection at x = 0
by Abel's identity for row 3's equation, with the basis x loc₁(x²), x loc₂(x²)) and their controls: every theorem of
`DSS/Proposition2Selection.lean`. Run from `lean/` after `lake build`:

    lake env lean review/Axioms1135e.lean
-/
"""
open("review/Axioms1135e.lean", "w", encoding="utf-8").write(
    head + "\n" + "".join("#print axioms %s\n" % n for n in names))
print(len(names), "theorems;", sum(n.endswith("_control") for n in names), "controls")
