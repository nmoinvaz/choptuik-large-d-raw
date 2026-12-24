#!/usr/bin/env python3
"""dk_D2024.py STATE... [--mutate]: exit 1 if a pair differs by more than 1e-9; --mutate crosses D 20 with D 24 and must exit 1.
    STATE order: k29 D20, k21 D20, k29 D24, k21 D24.
    Delta (exact sum of the eight parts), M, kfreeze, nodes, kc, ks, hmob of stored form S states; Delta(k29) - Delta(k21) per D"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326h/hp"))
import numpy as np, mpmath as mp
from octo_corrector import load_o
D = {}
for p in [a for a in sys.argv[1:] if not a.startswith("--")]:
    z8, m = load_o(p)
    with mp.workdps(50):
        d = sum(mp.mpf(float(np.asarray(q)[-1])) for q in z8)
    print(p, "D", m["D_str"], "M", m["M"], "kf", m.get("kfreeze"), "nodes", list(m["nodes"])[:3], "kc", m["kc"], "ks", m["ks"], "mob", m.get("hmob"), "Delta", mp.nstr(d, 22))
    D[p] = d
ks = list(D)
pairs = [(ks[0], ks[1]), (ks[2], ks[3])]
if "--mutate" in sys.argv: pairs = [(ks[0], ks[3]), (ks[2], ks[1])]
bad = 0
for a, b in pairs:
    print("Delta diff", a.split("/")[-2], "-", b.split("/")[-2], mp.nstr(D[a] - D[b], 6))
    bad |= abs(D[a] - D[b]) > 1e-9
sys.exit(int(bad))
