#!/usr/bin/env python3
"""table0825.py: rows D 8.25 on the 0.035 grid (M, k, Delta, dM, dk, steps, last |F|, minutes) from logs/solve_M*_rs_D8.25c330.log"""
import re, os
from decimal import Decimal as D, getcontext
getcontext().prec = 40
L = os.path.expanduser("~/Source/out-1326d/logs/")
def read(M, k):
    t = open(f"{L}solve_M{M}_k{k}rs_D8.25c330.log").read()
    d = D(re.search(r"converged; Delta ([0-9.]+)", t).group(1))
    F = re.findall(r"\|F\| \S+ -> (\S+),", t); s = re.findall(r"([0-9.]+) s \(J", t)
    return d, F[-1], len(F), sum(map(float, s)) / 60
print("| D | M | k | Delta | dM | dk | steps | last F | minutes |\n|---|---|---|---|---|---|---|---|---|")
for M, ks in ((48, ("21", "29", "37", "none")), (64, ("21", "29", "37", "45", "none"))):
    prev = None
    for k in ks:
        d, F, n, m = read(M, k)
        o = read(48, k)[0] if M == 64 and k in ("21", "29", "37", "none") else None
        print(f"| 8.25 | {M} | {k} | {d} | {'%+.2e' % (d - o) if o is not None else ''} | {'%+.2e' % (d - prev) if prev is not None else ''} | {n} | {F} | {m:.1f} |")
        prev = d
