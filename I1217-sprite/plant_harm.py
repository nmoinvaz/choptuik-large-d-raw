"""P-harm: planted check of lib1217.harmonics (rule in REPORT.md E0). Exit 0 when the plant is recovered and both mutations fail it."""
import sys
import numpy as np
sys.path.insert(0, "/home/sprite/out1217")
import lib1217 as L

def run(M, mutate=""):
    th = np.pi * np.arange(M) / M
    p1 = np.cos(3 * th) + 0.5 * np.sin(7 * th)
    c0 = 0.3 + 0.25 * np.cos(2 * th) + 0.1 * np.sin(4 * th)
    want = {("p1", 3, "cos"): 1.0, ("p1", 7, "sin"): 0.5, ("c0", 0, "cos"): 0.3, ("c0", 2, "cos"): 0.25, ("c0", 4, "sin"): 0.1}
    got = {}
    for name, v, par in (("p1", p1, "odd"), ("c0", c0, "even")):
        for (k, cs), w in L.significant(L.harmonics(v, par, mutate), 1e-12).items():
            got[(name, k, cs)] = w
    keys = set(want) | set(got)
    err = max(abs(want.get(k, 0.0) - got.get(k, 0.0)) for k in keys)
    return err, sorted(k for k in keys if abs(want.get(k, 0.0) - got.get(k, 0.0)) > 1e-12)

ok = True
for M in (320, 384, 96):
    err, bad = run(M)
    print(f"plant M={M}: max entry error {err:.2e}; entries off: {bad}")
    ok &= err <= 1e-12
for mut in ("kj", "parity"):
    err, bad = run(320, mut)
    fires = err > 1e-12
    print(f"mutation {mut}: max entry error {err:.2e}, fails the plant: {fires}")
    ok &= fires
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
