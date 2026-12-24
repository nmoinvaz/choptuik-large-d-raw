import cmath, glob, json, math
rows = []
for f in sorted(glob.glob("line3/*_c.json")):
    D = [json.load(open(f[:-7] + s + ".json")) for s in ("_a", "_b", "_c")]
    za, zb, zc = (complex(float(d["history"][-1]["r1"][0]), float(d["history"][-1]["r1"][1])) for d in D)
    u = -(zb - za) / abs(zb - za)
    q = zc * u.conjugate()
    print(f"A {float(D[2]['A']):.6f} w {float(D[2]['w']):.9f} theta {math.degrees(cmath.phase(u)):.4f} f {q.real:+.3e} g {q.imag:+.3e} {D[2]['status']}")
