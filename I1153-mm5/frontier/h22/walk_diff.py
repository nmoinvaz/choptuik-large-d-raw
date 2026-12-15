# walk_diff.py : finite differences of the converged Delta along the h22 walk, and the error of the cubic through points n-2..n-5 evaluated at n
# (the extrapolation distance of a 2-step build). Point n is W(n-1), D(n) = 3.0109375 - n 3.125e-5. Run from this folder: python3 -I walk_diff.py
import glob, json
from decimal import Decimal as Dm, getcontext
getcontext().prec = 60
V = {}
for m in range(7, 40):
    fs = glob.glob(f"W{m}/*_M320.json")
    if fs and not fs[0].endswith("_fail.json"):
        V[m + 1] = Dm(json.load(open(fs[0]))["Delta_str"])
ns = sorted(V)
print("points", ns)
def lag(src, t):
    s = Dm(0)
    for i in src:
        w = Dm(1)
        for j in src:
            if j != i:
                w *= Dm(t - j) / Dm(i - j)
        s += w * V[i]
    return s
run = [n for n in ns if all((n - 1 - k) in V for k in range(4))]
for lo in range(len(ns)):
    seg = [n for n in ns[lo:lo + 7]]
    if len(seg) == 7 and seg == list(range(seg[0], seg[0] + 7)):
        d = [V[n] for n in seg]
        for name in ("d1", "d2", "d3", "d4"):
            d = [d[i + 1] - d[i] for i in range(len(d) - 1)]
            print(name, " ".join("%.4e" % float(x) for x in d))
        break
print("cubic through n-2..n-5 evaluated at n, minus the converged value (1e-12):")
for n in ns:
    src = [n - 2, n - 3, n - 4, n - 5]
    if all(k in V for k in src):
        print("  n %2d (W%d): %+.3f" % (n, n - 1, float(lag(src, n) - V[n]) * 1e12))
