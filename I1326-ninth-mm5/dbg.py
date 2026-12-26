import sys, glob, re, numpy as np
import ladder_low as W
walk = sys.argv[1]; files = {}
for p in glob.glob(f"{walk}/s5_D*_M*_J*.txt"):
    m = re.search(r"_D([0-9.]+|inf)_M\d+_J\d+_a([0-9.]+)\.txt$", p)
    if m: files.setdefault(float(m[2]), {})[W.x_of(m[1])] = p
for a, d in files.items():
    print("a", a, len(d))
    for x in sorted(d):
        s = W.load(d[x]); print(f"  x {x:.5f} |Y| {np.abs(s['Y']).max():.2e} |Y tail| {np.abs(s['Y'][100:]).max():.2e} omega {s['w']:.6f} A {abs(s['Y'][0,0]):.5f}")
