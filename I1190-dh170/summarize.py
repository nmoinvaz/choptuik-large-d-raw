#!/usr/bin/env python3
"""summarize.py LABEL=DIR ...: the tables of #1190 from the outputs of run_real.sh in each DIR (ratscan_*.json,
taylor_*.json, reach_D36.json). Every spread is a range over the accepted fits of one run (an estimator range, not a
bound)."""
import json
import os
import re
import sys

states = [a.split("=", 1) for a in sys.argv[1:]]
CUTS = [("D16x", "D >= 16, no up6"), ("D20x", "D >= 20, no up6"), ("D25x", "D >= 25, no up6"), ("D36", "D >= 36")]


def load(d, name):
    p = os.path.join(d, name)
    return json.load(open(p)) if os.path.exists(p) else None


print("### ratscan: front pole over the accepted fits (position, spread; number of fits)\n")
print("| cut | " + " | ".join(l for l, _ in states) + " |")
print("|---|" + "---|" * len(states))
for tag, name in CUTS:
    cells = []
    for _, d in states:
        r = load(d, "ratscan_%s.json" % tag)
        f = r["front"] if r else None
        cells.append("n/a" if not f else ("no accepted fit" if not f["n"] else "%+.5f (%.1e); %d" % (
            f["pos"], f["pos_spread"], f["n"])))
    print("| %s | %s |" % (name, " | ".join(cells)))

print("\n### reach, D >= 36: accepted fits, and the lowest accepted L at each M\n")
print("| M | " + " | ".join(l for l, _ in states) + " |")
print("|---|" + "---|" * len(states))
fits = {}
for l, d in states:
    r = load(d, "reach_D36.json")
    fits[l] = [tuple(int(x) for x in re.findall(r"\d+", s)) for s in r["fits"]] if r and "fits" in r else None
for M in range(2, 7):
    cells = []
    for l, _ in states:
        v = fits[l]
        if v is None:
            cells.append("n/a")
            continue
        Ls = sorted(L for L, m in v if m == M)
        cells.append(", ".join("[%d/%d]" % (L, M) for L in Ls) if Ls else "none")
    print("| %d | %s |" % (M, " | ".join(cells)))
print("| fits | %s |" % " | ".join("n/a" if fits[l] is None else str(len(fits[l])) for l, _ in states))

print("\n### taylor: coefficients over the accepted fits (median; range); number of fits\n")
print("| cut | coefficient | " + " | ".join(l for l, _ in states) + " |")
print("|---|---|" + "---|" * len(states))
for tag, name in CUTS:
    for k in (0, 3):
        cells = []
        for _, d in states:
            t = load(d, "taylor_%s.json" % tag)
            if not t:
                cells.append("n/a")
                continue
            row = t["rows"][k]
            cells.append("%s (%.1e); %d" % (row["a"][:20], row["range"], len(t["fits"])))
        print("| %s | a%d | %s |" % (name, k, " | ".join(cells)))
