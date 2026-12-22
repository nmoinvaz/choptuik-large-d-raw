"""How far beta/sqrt(e) and |F_1| still move with M, from pairs.txt: only differences are printed, so that no value of
an unscored row is read before the forms are registered.   python3 mcheck.py CHECKOUT RAW"""
import os, sys
import numpy as np
co, raw = sys.argv[1:3]
sys.path.insert(0, os.path.join(co, "solver"))
import lowD_spectrum as S
g = {}
for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), (sys.argv[3] if len(sys.argv) > 3 else "pairs.txt"))):
    name, m, p = l.split()
    d = np.load(os.path.join(raw, p))
    D, M, De, f, fl = S.dd_fields(os.path.join(raw, p))
    F = np.sqrt(D - 2) * f[0][1]
    g.setdefault(name, []).append((m, D, De, F[1], S.decay(F, fl, 21, 63)[0] / np.sqrt(D - 3), S.decay(F, fl, 21, 63)[0]))
for n, v in g.items():
    ref = v[-1]
    print(f"{n:8s} D {ref[1]:<11} beta {ref[5]:.5f} " + "  ".join(
        f"{r[0]}-{ref[0]}: dy {r[4] - ref[4]:+.2e} dF1/F1 {r[3] / ref[3] - 1:+.2e} dDelta {r[2] - ref[2]:+.2e}" for r in v[:-1]))
if "W102old" in g:
    a, b = g["W102old"][-1], g["W102new"][-1]
    print(f"W102 old - new nodes at M' 384: dy {a[4] - b[4]:+.2e} dF1/F1 {a[3] / b[3] - 1:+.2e};  at M' 320: dy {g['W102old'][1][4] - g['W102new'][1][4]:+.2e}")
