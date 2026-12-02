"""Write review/Axioms1135ze.lean: `#print axioms` for every theorem of DSS/Proposition4Euler.lean. Run from lean/."""
import re

src = open("DSS/Proposition4Euler.lean", encoding="utf-8").read()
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
assert stack in ([], [""]), stack
head = """import DSS

/-!
Axioms of the #1135 theorems for Proposition 4's step (i), Euler's integral and its τ form (FORMAL.md row 8), and
their controls: every theorem of `DSS/Proposition4Euler.lean`. Run from `lean/` after `lake build`:

    lake env lean review/Axioms1135ze.lean
-/
"""
open("review/Axioms1135ze.lean", "w", encoding="utf-8").write(
    head + "\n" + "".join("#print axioms %s\n" % n for n in names))
print(len(names), "theorems and lemmas;", sum(".control_" in n for n in names), "controls")
