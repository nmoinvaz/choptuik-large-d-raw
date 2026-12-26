import os, sys, glob, re, numpy as np
os.environ["LADDER_THREADS"] = sys.argv[1]
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FASTDD6"
O = "/home/nathan/Source/out-1326s78/ser"; F = f"{O}/march7"; a = 0.06; Dstop = float(sys.argv[2]); J = int(sys.argv[3]); step = float(sys.argv[4])
def pool():
    fs = glob.glob(f"{F}/m41/h41_J{J}_a{a}_D*.npz") + glob.glob(f"{F}/g41_J{J}_a{a}_D*.npz"); d = {}
    for f in fs: d[float(re.search(r"_D([0-9.]+)\.npz", f).group(1))] = f
    return d
D = min(pool())
while D > Dstop + 1e-9:
    p = pool(); Dn = round(D - step, 4); ds = sorted(p)[:4]; src = [p[x] for x in ds]
    g, _ = N.guess(src, f"{Dn:g}", f"{F}/guessb.npz"); dst = f"{F}/g41_J{J}_a{a}_D{Dn:g}.npz"
    r = N.solve(f"{F}/guessb.npz", dst, f"{Dn:g}", 41, J, 0.0, a)
    if r is None or abs(r[0] - g) > 1e-3 or r[2] > 3600 or r[1] > 1e-9:
        print("MARCHB", Dn, "stop", None if r is None else (r[0] - g, r[1], r[2]), flush=True); break
    print("MARCHB", Dn, f"a {a} J {J} Delta {r[0]:.9f} guess miss {r[0]-g:.1e} res {r[1]:.1e} {r[2]:.0f}s", flush=True); D = Dn
