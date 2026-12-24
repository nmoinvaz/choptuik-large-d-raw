#!/usr/bin/env python3
"""rtable.py: rows D, M, k, Delta, dM, dk, minutes from logs/solve_* and logs/lift_M*_k13_D* (its Delta, steps, |F|)"""
import re, os, sys, glob, datetime
from decimal import Decimal as D
L = os.path.expanduser("~/Source/out-1326d/logs/")
def read(path):
    t = open(path).read()
    m = re.search(r"converged; Delta ([0-9.]+)", t)
    F = re.findall(r"\|F\| \S+ -> (\S+),", t); s = re.findall(r"([0-9.]+) s \(J", t)
    return (D(m.group(1)) if m and "NOT converged" not in t else None), (F[-1] if F else "?"), len(F), sum(float(x) for x in s) / 60
rows = {}
for p in glob.glob(L + "solve_M*_D*.log") + glob.glob(L + "lift_M*_k13_D*.log"):
    b = os.path.basename(p)
    m = re.match(r"(?:solve|lift)_M(\d+)_k(\w+?)_D([0-9.]+?)(c\d+)?(_direct)?\.log$", b) or re.match(r"solve_M(\d+)_k(\w+?)_D([0-9.]+?)(c\d+)?(_direct)\.log$", b)
    if not m or "seed" in b: continue
    M, k, Dv = int(m.group(1)), m.group(2), m.group(3) + (" kc" + m.group(4)[1:] if m.group(4) else "")
    if m.group(5): continue
    d, F, n, mins = read(p)
    if d is not None: rows[(Dv, M, k)] = (d, F, n, mins)
NOTUSED = {("8.5", 64, "25"), ("8.5", 64, "27"), ("8", 48, "21"), ("8", 48, "29")}  # kc 330 truncated (kc_check.py), t5 23:40
order = ["13", "21", "25", "27", "29", "33", "37", "45", "none"]
print("| D | M | k | Delta | dM | dk | steps | |F| | minutes |\n|---|---|---|---|---|---|---|---|---|")
for Dv in sorted({r[0] for r in rows}, key=lambda s: (float(s.split()[0]), s)):
    for M in sorted({r[1] for r in rows if r[0] == Dv}):
        prev = None
        for k in order:
            r = rows.get((Dv, M, k))
            if not r: continue
            d = r[0]
            dk = f"{float(d - prev):+.2e}" if prev is not None else ""
            lowerM = [m2 for m2 in sorted({x[1] for x in rows if x[0] == Dv}) if m2 < M]
            dm = ""
            if lowerM and (Dv, lowerM[-1], k) in rows: dm = f"{float(d - rows[(Dv, lowerM[-1], k)][0]):+.2e}"
            print(f"| {Dv} | {M} | {k} | {str(d)[:21]} | {dm} | {dk} | {r[2]} | {r[1]} | {r[3]:.0f} |" + (" NOT USED (kc 330 truncated)" if (Dv, M, k) in NOTUSED else ""))
            prev = d
