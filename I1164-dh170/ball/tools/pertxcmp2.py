import json, re, sys, os
def strip(x):
    if isinstance(x, dict): return {k: strip(v) for k, v in x.items() if "time" not in k and k != "sec"}
    if isinstance(x, list): return [strip(v) for v in x]
    return x
def norm(p):
    if p.endswith(".json"):
        return [json.dumps(strip(json.load(open(p))), sort_keys=True)]
    out = []
    for l in open(p).read().splitlines():
        if l.startswith("{"):
            out.append(json.dumps(strip(json.loads(l)), sort_keys=True))
        else:
            out.append(re.sub(r"\[?\b\d+(\.\d+)? ?s\]?", "", l))
    return out
def diff(a, b):
    A, B = norm(a), norm(b)
    return sum(1 for x, y in zip(A, B) if x != y) + abs(len(A) - len(B))
print("id file   mode   p=10 vs p=0 differing lines")
for id_, f in [("B1", "B1.json"), ("B1", "B1.out"), ("B2", "B2.json"), ("B2", "B2.out"), ("H1", "H1.out")]:
    for mode in ("numpy", "flint"):
        a, b = f"pert/x_{mode}_0/{f}", f"pert/x_{mode}_10/{f}"
        try: print(id_, f, mode, diff(a, b) if os.path.exists(b) else "pending")
        except Exception as e: print(id_, f, mode, "error", e)
a = "pert/x_flint_0/B1.json"; s = os.path.expanduser("~/Source/choptuik-1164/solver/proof/b7_box_point.json")
print("flint B1.json vs stored b7_box_point.json:", diff(a, s))
a = "pert/x_numpy_0/B1.json"
print("numpy B1.json vs stored b7_box_point.json:", diff(a, s))
