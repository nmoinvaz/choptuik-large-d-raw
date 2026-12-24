import json, cmath, math, glob
import os
for f in sorted(glob.glob("line/*_c.json")):
    base = f[:-len("_c.json")]
    if not os.path.exists(base + "_b.json"):
        continue
    D = [json.load(open(base + s + ".json")) for s in ("_a", "_b", "_c")]
    za, zb, zc = (complex(float(d["history"][-1]["r1"][0]), float(d["history"][-1]["r1"][1])) for d in D)
    th = -(zb - za) / abs(zb - za)
    q = zc * th.conjugate()
    print(f"A {float(D[2]['A']):.6f} w {float(D[2]['w']):.9f} theta {math.degrees(cmath.phase(th)):.4f} f {q.real:+.3e} g {q.imag:+.3e} {D[2]['status']}")
