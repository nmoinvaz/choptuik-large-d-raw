# norms of a centre at one point of its range, and its size by power j and by harmonic
import sys, numpy as np
from fractions import Fraction
sys.path.insert(0, "/Users/nathan/Source/choptuik-361box3/solver/inner_conv")
import nk_box_second as nk
for path in sys.argv[1:]:
    cen, _ = nk.load_centre(path)
    c = nk.shift_to(cen, cen["bmax"], cen["bmax"], 0)
    print(path, "at e =", cen["bmax"], "rho", nk.RHO)
    for name in ("Y", "c", "E", "Z"):
        a = nk.l1(c[name], 1 << nk.S)[0]
        print(f"  {name}: norm {a.sum():.6g}  by power j=0,5,10,20,30,40,50,60,70: " + " ".join(f"{a[j]:.1e}" for j in (0, 5, 10, 20, 30, 40, 50, 60, 70)))
    y = np.hypot(*[c["Y"][i][0].astype(float) / 2.0 ** nk.S for i in (0, 1)]).sum(axis=0)
    y = y[y.size // 2:]
    print("  Y by harmonic mu=1,11,21,31,51,71,91,111: " + " ".join(f"{y[(m - 1) // 2]:.1e}" for m in (1, 11, 21, 31, 51, 71, 91, 111)))
