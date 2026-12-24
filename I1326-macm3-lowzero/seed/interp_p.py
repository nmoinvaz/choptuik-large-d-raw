import json, sys
a, b = (json.load(open(f"line3/A{x}_c.json")) for x in sys.argv[1:])
def g(d):
    n = json.load(open(d))
    return n
import cmath
def gval(x):
    D = [json.load(open(f"line3/A{x}_{s}.json")) for s in ("a", "b", "c")]
    za, zb, zc = (complex(float(d["history"][-1]["r1"][0]), float(d["history"][-1]["r1"][1])) for d in D)
    u = -(zb - za) / abs(zb - za)
    return (zc * u.conjugate()).imag
ga, gb = gval(sys.argv[1]), gval(sys.argv[2])
t = ga / (ga - gb)
pa, pb = a["p_tuned"], b["p_tuned"]
print(",".join(f"{float(x) + t * (float(y) - float(x)):.15f}" for x, y in zip(pa, pb)))
