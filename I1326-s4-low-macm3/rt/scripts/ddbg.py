import sys, numpy as np
src = sys.argv[1]; path = sys.argv[2]
sys.argv = ["ddcheck.py", src, path, "--steps=0"]
code = open("ddcheck.py").read().split("mp_g, mp_out, mp_x = run(False)")[0]
exec(code)
import json
d = np.load(path, allow_pickle=True); meta = json.loads(str(d["meta"]))
print("nodes", meta["nodes"], "M", meta["M"], "kc", meta["kc"], "ks", meta["ks"], [k for k in d.files])
a, b = partial(path, False), partial(path, True)
for n in ("Delta", "om", "n", "n1", "th", "De", "Do"):
    x, y = getattr(a, n), getattr(b, n)
    if n in ("Delta", "om", "n", "n1"):
        x, y = np.array([x], dtype=object), y.reshape(1)
    print(n, "%.1e" % diff(y, x))

import time
def cen(g):
    A, M = g.A, g.M
    z = sum((A.arr(d[p]) for p in ("zl",) if p in d.files), A.arr(d["zh"]))
    return g.centre(z[:M], z[M:2 * M], g.nodes[0], meta["kc"])
ca, cb = cen(a), cen(b)
big = max(float(np.abs(exact(ca.f[i][k])).max()) for i in range(4) for k in range(401))
for i, name in enumerate("pmac"):
    row = []
    for k in (0, 1, 2, 5, 10, 20, 50, 100, 200, 400):
        x, y = exact(ca.f[i][k]), exact(cb.f[i][k])
        row.append("k%d %.0e/%.0e" % (k, float(np.abs(y - x).max()), float(np.abs(x).max())))
    print(name, " ".join(row))
