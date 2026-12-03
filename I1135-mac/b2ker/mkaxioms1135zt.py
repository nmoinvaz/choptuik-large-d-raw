"""Write review/Axioms1135zt.lean: `#print axioms` for every theorem of DSS/FastEigenvaluesMRealKer.lean.
Run from lean/."""
import re

names = []
for path in ("DSS/FastEigenvaluesMRealKer.lean",):
    src = open(path, encoding="utf-8").read()
    stack = []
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
    assert stack == [], stack
head = """import DSS

/-!
Axioms of the #1135 theorems for the kernel and the eigenvectors of Lemma B2(M) on the real fields (FORMAL.md row 11),
and their controls: every theorem of `DSS/FastEigenvaluesMRealKer.lean`. Run from `lean/` after `lake build`:

    lake env lean review/Axioms1135zt.lean
-/
"""
open("review/Axioms1135zt.lean", "w", encoding="utf-8").write(
    head + "\n" + "".join("#print axioms %s\n" % n for n in names))
print(len(names), "theorems and lemmas;", sum(".control_" in n for n in names), "controls")
