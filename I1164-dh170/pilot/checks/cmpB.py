import json, sys, statistics as st
from mpmath import mp, mpf
mp.dps = 60


def leaves(d):
    out = []
    def walk(x):
        if isinstance(x, list) and len(x) == 2 and all(isinstance(v, str) for v in x):
            out.append(x)
        elif isinstance(x, list):
            for v in x:
                walk(v)
        elif isinstance(x, dict):
            for v in x.values():
                walk(v)
    for k in ("X", "B"):
        walk(d[k])
    return out


a, b = (json.load(open(p)) for p in sys.argv[1:3])
la, lb = leaves(a), leaves(b)
assert len(la) == len(lb)
diff = [i for i, (x, y) in enumerate(zip(la, lb)) if x != y]
rel = sorted(abs(mpf(x[0]) - mpf(y[0])) / max(abs(mpf(x[0])), mpf("1e-300")) for x, y in zip(la, lb) if x != y and x[0] != "0")
rrad = sorted(abs(mpf(x[1]) - mpf(y[1])) / mpf(x[1]) for x, y in zip(la, lb) if x != y and mpf(x[1]) > 0)
print(f"{len(la)} leaves, {len(diff)} differ;", f"median relative midpoint difference {float(rel[len(rel)//2]):.2e}, max {float(rel[-1]):.2e};" if rel else "",
      f"median relative radius difference {float(rrad[len(rrad)//2]):.2e}" if rrad else "")
