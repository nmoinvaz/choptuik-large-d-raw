"""cmp_node.py NEW.json STORED.json: the node file of a rerun against the stored one, key by key (timing keys apart)."""
import json, sys
from mpmath import mp, mpf, mpc
mp.dps = 40
a, b = (json.load(open(p)) for p in sys.argv[1:3])
TIME = {"seconds", "timing", "procs", "order_times"}
print("keys only in new:", sorted(set(a) - set(b)), "only in stored:", sorted(set(b) - set(a)))
for k in sorted(set(a) & set(b) - TIME):
    print(f"{k:12s}", "equal" if a[k] == b[k] else "DIFFERS")
ss, sb = a["sigma_str"], b["sigma_str"]
n = sum(1 for x, y in zip(ss, sb) if x == y)
print(f"sigma_str: {n} of {len(sb)} orders equal as strings")
worst = 0
for i, (x, y) in enumerate(zip(ss, sb)):
    zx, zy = mpc(mpf(x[0]), mpf(x[1])), mpc(mpf(y[0]), mpf(y[1]))
    if zy != 0:
        d = abs(zx - zy) / abs(zy)
        worst = max(worst, d)
        if d != 0: print(f"  order {i}: |new - stored| / |stored| = {mp.nstr(d, 3)}")
print("worst relative difference of sigma:", mp.nstr(worst, 3))
ea, eb = a["sigma_err"], b["sigma_err"]
print("sigma_err equal:", ea == eb, "last new", ea[-3:], "last stored", eb[-3:])
for k in ("seconds", "procs"): print(k, "new", a[k], "stored", b[k])
print("timing new", a["timing"], "stored", b["timing"])
