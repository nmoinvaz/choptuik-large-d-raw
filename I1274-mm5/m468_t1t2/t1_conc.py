#!/usr/bin/env python3
# m468 T1 supplementary (written after report_t1.out was read, not registered): how many entries carry the d6 power of each block,
# and rho(1..8) of the five entries with the most power, same normalization as t1.py (per-centre block amplitude). No rule is applied.
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import t1
lines = {"z66": t1.load_line(t1.V66, "f"), "z65r": t1.load_line(t1.V65, "g")}
for st, bl in lines.items():
    for n in t1.FIXED:
        S = t1.d6_matrix(bl[n])
        E = np.sqrt((S ** 2).sum(axis=0)); Sn = S / E
        pw = (Sn ** 2).sum(axis=1); pw = pw / pw.sum()
        top = np.argsort(-pw)[:5]
        pr = 1.0 / (pw ** 2).sum()
        print(f"{st} {n}: participation ratio {pr:.0f} of {len(pw)} entries; top-5 power share {pw[top].sum():.2f}; top entry index {int(top[0])}")
        for i in top[:3]:
            s = Sn[i]; d = (s ** 2).sum() / len(s)
            r = [float((s[:-k] * s[k:]).sum() / (len(s) - k) / d) for k in range(1, 9)]
            print(f"    entry {int(i):3d} power {pw[i]:.3f} rho(1..8) " + " ".join(f"{x:+.2f}" for x in r))
