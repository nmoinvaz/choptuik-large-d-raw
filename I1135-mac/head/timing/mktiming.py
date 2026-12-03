"""One Lean file per kernel check of DSS/Route3HeadChecks.lean (`chk_<family>_<ν>`), with the statement copied from
the module, and an import-only baseline. Run from lean/: python3 scratch1135/head/timing/mktiming.py. Writes
t_<family>_<ν>.lean, base.lean and cases.txt (family, ν, file) beside this script."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
HDR = "import DSS.Route3HeadKernel\n\nopen DSS.Route3.HeadK\n\n"
src = open("DSS/Route3HeadChecks.lean", encoding="utf-8").read()
pat = re.compile(r"^theorem chk_(minus|zero|plus)_(\d+) : (chk \d+ \(-?\d+\) \d+ \d+ = true) := by decide \+kernel$",
                 re.M)
cases = pat.findall(src)
assert len(cases) == 31, len(cases)
with open(os.path.join(HERE, "cases.txt"), "w") as out:
    for fam, nu, stmt in cases:
        name = "t_%s_%s.lean" % (fam, nu)
        open(os.path.join(HERE, name), "w").write(HDR + "example : %s := by decide +kernel\n" % stmt)
        out.write("%s %s %s\n" % (fam, nu, name))
open(os.path.join(HERE, "base.lean"), "w").write(HDR + "example : 1 + 1 = 2 := rfl\n")
print(len(cases), "cases")
