import json, cmath, math, glob, sys
for f in sorted(glob.glob("line/*.json")):
    d = json.load(open(f))
    h = d["history"][-1]
    z = complex(float(h["r1"][0]), float(h["r1"][1]))
    print(f.split("/")[1], d["A"], d["w"][:12], d["status"], f"|r1| {abs(z):.3e}", f"re26 {(z*cmath.exp(1j*math.radians(26.45))).real:+.3e}", f"im26 {(z*cmath.exp(1j*math.radians(26.45))).imag:+.3e}")
