# cmp_json.py OLD.json NEW.json [--top N]: leaf-by-leaf comparison of two JSON files (numbers compared as float64 bits)
import json, sys, math
def leaves(x, p=""):
    if isinstance(x, dict):
        for k, v in x.items(): yield from leaves(v, p + "/" + str(k))
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from leaves(v, p + f"[{i}]")
    else:
        yield p, x
def load(fn):
    t = open(fn).read()
    return dict(leaves(json.loads(t, parse_constant=lambda s: s)))
a, b = load(sys.argv[1]), load(sys.argv[2])
top = int(sys.argv[sys.argv.index("--top") + 1]) if "--top" in sys.argv else 30
numeric = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
ka, kb = set(a), set(b)
print(f"leaves: old {len(a)}, new {len(b)}; only in old {len(ka - kb)}, only in new {len(kb - ka)}")
na = sum(numeric(v) for v in a.values()); nb = sum(numeric(v) for v in b.values())
print(f"numeric leaves: old {na}, new {nb}")
rows = []
for k in sorted(ka & kb):
    x, y = a[k], b[k]
    if x == y: continue
    if numeric(x) and numeric(y):
        d = abs(x - y); r = d / max(abs(x), abs(y), 1e-300)
        rows.append((r, k, x, y))
    else:
        rows.append((float("inf"), k, x, y))
print(f"leaves that differ: {len(rows)} (numeric {sum(1 for r in rows if math.isfinite(r[0]))}, non-numeric {sum(1 for r in rows if not math.isfinite(r[0]))})")
rows.sort(key=lambda r: -r[0])
for r, k, x, y in rows[:top]:
    print(f"{r:.3e}  {k}  {x!r} -> {y!r}")
