"""compare t2a_jaccheck.py's tangent Jacobian with its forward differences: per column, the selection rows' values and
the largest relative difference; for Delta, also harmonic 7 of the column (the lanes' DFT)

    python3 t2a_jaccmp.py TANGENT.json FD.json
"""
import json
import sys

import mpmath as mp

mp.mp.dps = 40
tg, fd = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
M = len(tg["F"])
print("rows F: tangent run %s, fd run %s" % (max(abs(mp.mpf(v)) for v in tg["F"]), max(abs(mp.mpf(v)) for v in fd["F"])))
for u, col in fd["cols"].items():
    u = int(u)
    a = [mp.mpf(tg["J"][i][u]) for i in range(M)]
    b = [mp.mpf(v) for v in col]
    sc = max(abs(v) for v in b)
    rel = max(abs(x - y) for x, y in zip(a, b)) / sc
    print("column %d: max|fd| %.4e, max|tangent| %.4e, max|tangent - fd| / max|fd| %.3e" % (
        u, float(sc), float(max(abs(v) for v in a)), float(rel)))
    print("   fd      " + " ".join("%+.3e" % float(v) for v in b))
    print("   tangent " + " ".join("%+.3e" % float(v) for v in a))
    if u == 2 * M:
        th = [mp.pi * i / M for i in range(M)]
        for name, v in (("fd", b), ("tangent", a)):
            h = 7
            c = 2 * sum(v[i] * mp.cos(h * th[i]) for i in range(M)) / M
            s_ = 2 * sum(v[i] * mp.sin(h * th[i]) for i in range(M)) / M
            print("   harmonic 7 (%s): %.4e" % (name, float(mp.sqrt(c * c + s_ * s_))))
