#!/usr/bin/env python3
"""check_plant.py PLAIN PLANT E [--mutate=E]: each of the six residuals of every chain row of PLANT lies E above
PLAIN's, to the print resolution (one unit of the last printed digit of each number, plus 1e-15). The plant is added
to the chain values only, so a delta_qd.csv row must be equal. Exit 0 when all rows pass.
--mutate=E checks against 1.1 E instead: must exit 1."""
import sys

pos = [a for a in sys.argv[1:] if not a.startswith("--")]
E = float(pos[2]) * (1.1 if "--mutate=E" in sys.argv[1:] else 1)


def rows(path):
    return {tuple(x.strip() for x in l.strip().strip("|").split("|")[:2]): [x.strip() for x in l.strip().strip("|").split("|")]
            for l in open(path) if l.startswith("| ") and l.split("|")[1].strip()[:1].isdigit()}


def unit(s):
    mant, ex = s.split("e")
    dec = len(mant.split(".")[1]) if "." in mant else 0
    return 10 ** (int(ex) - dec)


a, b = rows(pos[0]), rows(pos[1])
assert set(a) == set(b)
worst, bad = 0.0, 0
for k in a:
    for i in range(3, 9):
        d = float(b[k][i]) - float(a[k][i]) - (E if k[1] == "chain" else 0.0)
        lim = unit(a[k][i]) + unit(b[k][i]) + 1e-15
        worst = max(worst, abs(d) / lim)
        bad += abs(d) > lim
print(f"{len(a)} rows x 6 residuals: {bad} beyond one printed unit, worst {worst:.2f} of the limit")
sys.exit(0 if bad == 0 else 1)
