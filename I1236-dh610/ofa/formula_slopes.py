import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import mpmath as mp
import complexd_delta as c
mp.mp.dps = 40
for D0, M, f in ((5, 40, "real_deriv_D5_M40.json"), (5, 32, "real_deriv_D5_M32.json"), (4, 32, "real_deriv_D4_M32.json")):
    import json
    sol = mp.mpf(json.load(open(f))["deriv"])
    d = {n: mp.diff(lambda x: mp.re(g(x)), D0) for n, g in (("f57", c.f57), ("rat", c.rat), ("ref57", c.ref57))}
    print(f"D {D0} M {M}: real solver slope minus formula slope: " + ", ".join(f"{n} {float(sol - v):+.2e}" for n, v in d.items()))
