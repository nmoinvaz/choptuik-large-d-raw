"""leaf-by-leaf comparison of two JSON files: number of leaves, differing leaves, largest relative difference of floats; the key
'time' is skipped"""
import json, sys

def leaves(x, p=""):
    if isinstance(x, dict):
        for k, v in x.items():
            if k != "time":
                yield from leaves(v, f"{p}/{k}")
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from leaves(v, f"{p}[{i}]")
    else:
        yield p, x

def cmp(a, b):
    la, lb = dict(leaves(json.load(open(a)))), dict(leaves(json.load(open(b))))
    keys = sorted(set(la) | set(lb))
    diff = [k for k in keys if la.get(k) != lb.get(k)]
    worst, wk = 0.0, None
    for k in diff:
        x, y = la.get(k), lb.get(k)
        if isinstance(x, (int, float)) and isinstance(y, (int, float)) and not isinstance(x, bool):
            r = abs(x - y) / max(abs(x), abs(y), 1e-300)
            if r > worst:
                worst, wk = r, k
    return len(keys), len(diff), worst, wk

for a, b in zip(sys.argv[1::2], sys.argv[2::2]):
    n, d, w, k = cmp(a, b)
    print(f"{a} vs {b}: {n} leaves, {d} differ, largest relative difference {w:.2e}" + (f" at {k}" if k else ""))
