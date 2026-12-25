"""compare_point.py OLD.json NEW.json: how far two of nk_point.py's stored centres are apart, in omega and in the l1 norm
of Y over all the stored parts, both at their own rho (which must agree)"""
import hashlib, json, sys
from flint import acb, arb, ctx

ctx.prec = 250
a, b = (json.load(open(f)) for f in sys.argv[1:3])
assert a["rho"] == b["rho"]


def Y(o):
    return {(v[0], v[1]): acb(arb(v[2]) + (v[4] if len(v) > 4 else 0), arb(v[3]) + (v[5] if len(v) > 4 else 0)) for v in o["Y"]}


A, B = Y(a), Y(b)
dY = sum((abs(B.get(k, acb(0)) - A.get(k, acb(0))) for k in set(A) | set(B)), arb(0))
dw = arb(b["omega"]) - arb(a["omega"])
for f in sys.argv[1:3]: print(f"sha256 {hashlib.sha256(open(f, 'rb').read()).hexdigest()}  {f}")
print(f"omega new - old = {float(dw.mid()):.3e}  l1 |Y new - Y old| <= {float(dY.abs_upper()):.3e}")
