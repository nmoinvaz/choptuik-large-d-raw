"""contraction_check of b8m_lc.py on the stored Lipschitz matrix: rho, theta and the weights v, as json (hex floats).
run from a solver/proof tree:  python3 lc_check.py <out.json> [--la=numpy]"""
import json, os, sys
sys.path.insert(0, os.getcwd())   # the tree under test
out = sys.argv.pop(1)
sys.argv.append("--lipcheck=b8m_lc_lip.json")   # b8m_lc's OPTS are read at import
import b8m_lc as L
from flint import arb
d = json.load(open("b8m_lc_lip.json"))
M, rows = {}, set()
for key, val in d["M"].items():
    r, c = (tuple(x.split("/")) for x in key.split("<-"))
    rows.add(r)
    M.setdefault(c, {})[r] = arb(val) * (1 + arb("1e-12"))
rows = sorted(rows)
rho, theta, v = L.contraction_check(rows, rows, M)
json.dump(dict(rho=rho.hex(), theta=float(theta.upper()).hex(), v={k: x.hex() for k, x in v.items()}), open(out, "w"), indent=1)
print(rho, float(theta.upper()))
