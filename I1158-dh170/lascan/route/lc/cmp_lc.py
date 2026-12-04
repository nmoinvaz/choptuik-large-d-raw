"""compare two lc_check.py outputs (hex floats): rho, theta and the weights v; number of leaves, differing leaves, largest relative
difference"""
import json, sys
def leaves(p):
    d = json.load(open(p))
    out = {"rho": float.fromhex(d["rho"]), "theta": float.fromhex(d["theta"])}
    out.update({"v/" + k: float.fromhex(x) for k, x in d["v"].items()})
    return out
for a, b in zip(sys.argv[1::2], sys.argv[2::2]):
    x, y = leaves(a), leaves(b)
    diff = [k for k in x if x[k] != y[k]]
    rel = {k: abs(x[k] - y[k]) / max(abs(x[k]), abs(y[k])) for k in diff}
    w = max(rel, key=rel.get) if rel else None
    print(f"{a} vs {b}: {len(x)} leaves ({len(x) - 2} weights), {len(diff)} differ, largest relative difference "
          f"{rel[w] if w else 0.0:.2e}" + (f" at {w}" if w else "") +
          f"; rho {abs(x['rho'] - y['rho']) / x['rho']:.2e}, theta {abs(x['theta'] - y['theta']) / x['theta']:.2e}")
