import sys, numpy as np
sys.path.insert(0, sys.argv[1]); import nk_second as ns
keep = {}
orig = ns.BlockDD.final
def final(s, R, rnd):
    orig(s, R, rnd)
    C = s.C
    parts = [("R product", rnd)] + [(n, (s.a_abs @ r) * t) for n, (r, t) in zip("X0 X1 Xr T2T1op Zdirect rowmax".split(), s.form)]
    for name, col in parts:
        b = np.concatenate([C.bound(col[cols], p) for reps, cols, p in s.blocks()])
        print(f"  {name:8s} largest column {b.max():.3e}")
    print(f"  |A| column max {s.a_abs.max():.3e}")
ns.BlockDD.final = final
cen = ns.load_centre(sys.argv[2])
ns.Bounds(cen, *[int(x) for x in sys.argv[3].split(",")], 5.0, 130, 1000, kout=4.0, kfar=16.0, dd=True)
