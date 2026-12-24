"""list3.py GRID OUT: the points still without a value because their harmonics moved too far from the start. One whose nearest valued point is at most
0.6 of the last start's distance is tuned again; for the others, the point halfway to the nearest valued point is added."""
import json, os, sys
sys.path.insert(0, os.path.expanduser("~/wa9/solver/inner_stokes"))
import third_zero as T
g, out = sys.argv[1:3]; key, val, why = T.read_points([g], {}); L = set()
D = lambda p, q: (((p[0] - q[0]) / 0.1) ** 2 + ((p[1] - q[1]) / 0.05) ** 2) ** 0.5
for k in [k for k in key if k not in val]:
    q = min(val, key=lambda z: D(z, k)); s = key[k].get("from"); s = tuple(float(x) for x in s.split(",")) if isinstance(s, str) else None
    if s is None or D(q, k) <= 0.6 * D(s, k) or D(q, k) <= 0.13: L.add(k)
    else:
        h = tuple(round((a + b) / 2, 9) for a, b in zip(q, k)); L.add(h if h not in key else k)
open(out, "w").writelines(f"{a!r},{w!r}\n" for a, w in sorted(L)); print(f"{len(key)} points, {len(val)} valued, {len(key) - len(val)} not; list {len(L)}; reasons", sorted(why.values())[:2])
