"""near_cone.py STATE v...: the series Y(v, theta) near the light cone: size of each harmonic, and of the terms above 0.9 J"""
import sys
import numpy as np
sys.path.insert(0, "/Users/nathan/Source/out-1326s4low/dd/src/solver/inner_conv")
import ladder_n as L

M, J, a, w, Y, Z = L.read(sys.argv[1])
for v in map(float, sys.argv[2:]):
    for name, F in (("Y", Y), ("Z", Z)):
        t = F * v ** np.arange(len(F))[:, None]; s = np.abs(t.sum(0)); tail = np.abs(t[int(0.9 * J):].sum(0)).max()
        k = [i for i in (0, 2, 4, 8, 12, 16, 20, 24, 28) if i < len(s)]
        print(f"v {v} {name}: harmonics " + " ".join(f"{2 * i + 1}:{s[i] / s[0]:.0e}" for i in k) + f"  last tenth of the terms {tail / s[0]:.0e}  largest term {np.abs(t).max() / s[0]:.0e}")
