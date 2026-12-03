"""Compare a regenerated pilot B (exact [mid, rad] format) with the stored one (arb short form).

usage: compare_pilot_B.py STORED REGENERATED
The stored short form rounds midpoints into the radii, so a ball of it is up to 2.3 times wider than the computed one
(7a36683a). Every regenerated ball must overlap its stored ball, and the keys must agree apart from `lohner_order`.
"""
import json
import sys

from flint import arb, ctx

ctx.prec = 300


def ball(p):
    return arb(arb(p[0]), arb(p[1])) if isinstance(p, list) else arb(p)


def cball(z):
    return [ball(z[0]), ball(z[1])]


a, b = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
print("keys only in stored:", sorted(set(a) - set(b)), " only in regenerated:", sorted(set(b) - set(a)))
for k in ("M", "xi1", "xia", "steps"):
    print(f"{k}: stored {a[k]} regenerated {b[k]} equal {a[k] == b[k]}")
print("lohner_order: stored", a.get("lohner_order"), "regenerated", b.get("lohner_order"))
pairs = [(cball(x), cball(y)) for x, y in zip(a["X"], b["X"])]
for ra, rb in zip(a["B"], b["B"]):
    pairs += [(cball(x), cball(y)) for x, y in zip(ra, rb)]
n = ov = ct = 0
rr = dm = 0.0
for s, r in pairs:
    for u, v in zip(s, r):
        n += 1
        ov += bool(u.overlaps(v))
        ct += bool(u.contains(v))
        if v.rad() > 0:
            rr = max(rr, float(u.rad() / v.rad()))
        if u.rad() > 0:
            dm = max(dm, float(abs(u.mid() - v.mid()) / u.rad()))
print(f"{n} balls (real and imaginary parts of X and B): overlap {ov}, regenerated inside stored {ct}")
print(f"max stored radius / regenerated radius {rr:.3f}; max |mid difference| / stored radius {dm:.3e}")
ok = ov == n and all(a[k] == b[k] for k in ("M", "xi1", "xia", "steps"))
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
