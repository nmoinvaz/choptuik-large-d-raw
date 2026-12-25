"""boxcmp.py A.json B.json: gap of two box_extract files (same leg and t): max |A - B| over max |B| for y, V0, V5, W05, and the largest relative entry gap of W05."""
import sys, json
from mpmath import mp, mpf, mpc
mp.dps = 50
a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2]))
assert a["leg"] == b["leg"] and a["t"] == b["t"], (a["leg"], b["leg"], a["t"], b["t"])
def z(s):
    r, i = s.split(","); return mpc(mpf(r), mpf(i))
for k in ("y", "V0", "V5", "W05"):
    d = max(abs(z(x) - z(y)) for x, y in zip(a[k], b[k])); m = max(abs(z(y)) for y in b[k])
    print(f"{k:4s} gap/max|{k}| {float(d / m):.3e}   (max |{k}| {float(m):.2e})")
r = max(abs(z(x) - z(y)) / abs(z(y)) for x, y in zip(a["W05"], b["W05"]) if abs(z(y)) > 0)
print(f"W05 largest entrywise relative gap {float(r):.3e}")
