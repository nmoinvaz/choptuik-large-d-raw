"""usage: cross.py NAME REC0 REC1: secant along the segment between two tuned M = 5 points toward f = 0, where
f = Re(r1 e^{26.6 i deg}); points go into cross/NAME_<k>.json until the phase is 20 to 160 degrees from the f axis."""
import cmath, json, math, os, subprocess, sys

OUT = os.path.expanduser("~/Source/out-1326x3")


def read(path):
    d = json.load(open(path))
    h = d["history"][-1]["r1"]
    return float(d["A"]), float(d["w"]), complex(float(h[0]), float(h[1])) * cmath.exp(1j * math.radians(26.6))


name, r0, r1 = sys.argv[1:]
a, b = (read(r0), r0), (read(r1), r1)
for k in range(8):
    (A0, w0, q0), (A1, w1, q1) = a[0], b[0]
    t = q0.real / (q0.real - q1.real)
    A, w = A0 + t * (A1 - A0), w0 + t * (w1 - w0)
    out = f"{OUT}/cross/{name}_{k}.json"
    start = a[1] if t < 0.5 else b[1]
    subprocess.run([f"{OUT}/bin/tune.sh", out, f"{A:.12f}", f"{w:.12f}", start, "5", "0.15", "--tol=1e-4", "--agree=1e-2"])
    A, w, q = read(out)
    phase = math.degrees(cmath.phase(q))
    print(f"{k}: A {A:.12f} w {w:.12f} f {q.real:+.3e} g {q.imag:+.3e} phase {phase:.1f}", flush=True)
    if 20 < abs(phase) < 160:
        break
    new = ((A, w, q), out)
    # keep the bracket
    if (q.real > 0) == (q0.real > 0):
        a = new
    else:
        b = new
