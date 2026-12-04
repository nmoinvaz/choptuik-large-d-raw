import json, sys
def strip(x):
    if isinstance(x, dict): return {k: strip(v) for k, v in x.items() if not any(t in k.lower() for t in ("time","sec","wall","elapsed"))}
    if isinstance(x, list): return [strip(v) for v in x]
    return x
a, b = (strip(json.load(open(p))) for p in sys.argv[1:3])
n = d = 0; mx = 0.0; worst = None
def walk(x, y, p=""):
    global n, d, mx, worst
    if isinstance(x, dict):
        for k in x: walk(x[k], y[k], p + "/" + k)
    elif isinstance(x, list):
        for i, (u, v) in enumerate(zip(x, y)): walk(u, v, p + f"[{i}]")
    else:
        n += 1
        if x != y:
            d += 1
            try:
                r = abs(float(x) - float(y)) / max(abs(float(x)), 1e-300)
            except Exception:
                r = float("nan")
            if r == r and r > mx: mx, worst = r, p
walk(a, b)
print(f"{sys.argv[3] if len(sys.argv)>3 else sys.argv[2]}: {n} leaves, {d} differ, max relative {mx:.2e} at {worst}")
