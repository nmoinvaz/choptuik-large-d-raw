import json, os, sys, math
A = os.path.expanduser("~/rawE4/I366-Msecond-sprite/chains/e4"); B = os.path.expanduser("~/out366p/chain_e4")
skip = {"sec", "time", "adj", "jump", "ce_deriv", "h8log", "flow", "flow_record", "label", "b5", "record", "cache"}
worst = {}
def walk(a, b, path, f):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in a:
            if k in skip: continue
            if k in b: walk(a[k], b[k], path + [k], f)
            else: worst.setdefault(f, []).append(("missing", "/".join(map(str, path + [k]))))
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)): walk(x, y, path + [i], f)
    elif isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        rel = abs(a - b) / max(abs(a), abs(b), 1e-300)
        if rel > 1e-12: worst.setdefault(f, []).append((rel, "/".join(map(str, path)), a, b))
    elif a != b and not (isinstance(a, str) and isinstance(b, str) and len(a) > 40):
        worst.setdefault(f, []).append(("diff", "/".join(map(str, path)), str(a)[:40], str(b)[:40]))
for fn in sorted(os.listdir(A)):
    if fn.endswith(".json") and os.path.exists(os.path.join(B, fn)):
        try: walk(json.load(open(os.path.join(A, fn))), json.load(open(os.path.join(B, fn))), [], fn)
        except Exception as e: print(fn, "error", e)
    elif fn.endswith(".json"): print(fn, "not in my chain yet")
n = 0
for f, v in worst.items():
    v2 = sorted(v, key=lambda t: -t[0] if isinstance(t[0], float) else 1)
    print(f, len(v), v2[:3]); n += 1
print("files with differences:", n)
