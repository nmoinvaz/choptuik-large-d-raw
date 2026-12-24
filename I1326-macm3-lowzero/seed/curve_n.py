import json, cmath, math
import numpy as np
import sys
NPT = int(sys.argv[1])
V = {}
for f in ("new5/seed_grid.jsonl", "new5/grid.jsonl"):
    for l in open(f):
        r = json.loads(l)
        if r["r1"]:
            V[round(float(r["A"]), 6), round(float(r["w"]), 6)] = complex(float(r["r1"][0]), float(r["r1"][1]))
for A in sorted({a for a, w in V}):
    ws = sorted(w for a, w in V if a == A)
    near = sorted(ws, key=lambda w: abs(w - 0.515))[:NPT]
    if len(near) < NPT: continue
    x = np.array(near) - 0.515
    z = np.array([V[A, w] for w in near])
    c = np.linalg.solve(np.vander(x, NPT), z)
    th = cmath.phase(-c[-2])
    u = cmath.exp(-1j * th)
    roots = [t.real for t in np.roots((c * u).real) if abs(t.imag) < 1e-12 and abs(t) < 0.03]
    for t in roots:
        g = (np.polyval(c, t) * u).imag
        print(f"A {A:.6f}  w* {0.515 + t:.6f}  theta {math.degrees(th):.3f}  g {g:+.2e}  from w {[round(w,4) for w in sorted(near)]}")
