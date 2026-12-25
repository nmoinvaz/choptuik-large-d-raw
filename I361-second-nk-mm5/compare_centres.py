"""compare_centres.py A.json B.json [--mutate]: how far two stored centres are apart, coefficient by coefficient.
Exit 1 when the largest difference is over 1e-30; --mutate moves one entry of B by 1e-20 and must exit 1"""
import json, sys

a, b = (json.load(open(f)) for f in sys.argv[1:3])
S, n, big = a["S"], 0, 0
assert b["S"] == S and b["rho"] == a["rho"]
if "--mutate" in sys.argv: b["w"] = str(int(b["w"]) + int(1e-20 * 2.0 ** S))


def walk(x, y):
    global n, big
    if isinstance(x, list):
        assert len(x) == len(y)
        for u, v in zip(x, y): walk(u, v)
    else:
        d = abs(int(x) - int(y)); n += d != 0; big = max(big, d)


for k in ("Yre", "Yim", "cre", "cim", "w"): walk(a[k], b[k])
print(f"entries that differ {n}, largest difference {big / 2.0 ** S:.3e}, omega differs by {abs(int(a['w']) - int(b['w'])) / 2.0 ** S:.3e}")
raise SystemExit(0 if big / 2.0 ** S <= 1e-30 else 1)
