import json, re, sys
def norm(p):
    s = open(p).read()
    out = []
    for l in s.splitlines():
        if l.startswith("{"):
            def strip(x):
                if isinstance(x, dict): return {k: strip(v) for k, v in x.items() if "time" not in k}
                if isinstance(x, list): return [strip(v) for v in x]
                return x
            out.append(json.dumps(strip(json.loads(l)), sort_keys=True))
        else:
            out.append(re.sub(r"\[?\b\d+(\.\d+)? ?s\]?", "", l))
    return out
def diff(a, b):
    A, B = norm(a), norm(b)
    return sum(1 for x, y in zip(A, B) if x != y) + abs(len(A) - len(B))
pairs = {
 "D1 numpy": ("out_oldnp/D.1.out", "pert/x_numpy_10/D1.out"),
 "G1 numpy": ("out_oldnp/G.1.out", "pert/x_numpy_10/G1.out"),
 "D1 flint": ("out_fl2/D.1.out", "pert/x_flint_10/D1.out"),
 "G1 flint": ("out_fl2/G.1.out", "pert/x_flint_10/G1.out"),
}
for k, (a, b) in pairs.items():
    try: print(k, "lines differing plain vs p=10:", diff(a, b))
    except FileNotFoundError as e: print(k, "pending", e.filename)
