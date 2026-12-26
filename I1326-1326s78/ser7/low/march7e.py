import os, sys, numpy as np
os.environ["LADDER_THREADS"] = "3"
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FAST"
O = "/home/nathan/Source/out-1326s78/ser"; F = f"{O}/march7"
M, J, Dstop = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
def amap(D): return 0.04
a = 0.04; pool = []; pts = []
for D in ["42.05", "41.05", "40.55", "40"]:
    dst = f"{F}/m33_J210_a0.04_D{D}.npz"; z = np.load(dst); d = S.ConvV(M, J, a, 1 / (float(D) - 2)).report(z["x"])["Delta"]; print("MARCH", D, round(d, 9), flush=True); pool.append(dst); pts.append((float(D), d))
D = 40.0; step = 0.5
while D > Dstop + 1e-9:
    Dn = round(max(D - step, Dstop), 4); an = amap(Dn)
    while an != a:
        ak = round(min(an, a + 0.01), 4); new = []
        for p, (d, _) in zip(pool, pts):
            q = f"{F}/m{M}_J{J}_a{ak}_D{d:g}.npz"; r = N.solve(p, q, f"{d:g}", M, J, 0.0, ak) if not os.path.exists(q) else (1,)
            if r is None: print("MARCH a change failed at", d, flush=True); sys.exit(1)
            new.append(q); print("MARCH re-a", ak, d, flush=True)
        pts = [(d, S.ConvV(M, J, ak, 1 / (d - 2)).report(np.load(q)["x"])["Delta"]) for q, (d, _) in zip(new, pts)]; pool = new; a = ak
    g, ds = N.guess(pool, f"{Dn:g}", f"{F}/guess.npz"); dst = f"{F}/m{M}_J{J}_a{a}_D{Dn:g}.npz"
    r = N.solve(f"{F}/guess.npz", dst, f"{Dn:g}", M, J)
    if r is None or abs(r[0] - g) > 1e-3 or r[1] > 1e-9:
        print("MARCH", Dn, "no solve" if r is None else f"miss {r[0]-g:.2e} res {r[1]:.1e} (Delta {r[0]:.9f}, guess {g:.9f})", "step", step, flush=True); step /= 2
        if step < 0.05: print("MARCH stopped", flush=True); break
        continue
    sl = (r[0] - pts[-1][1]) / (Dn - pts[-1][0]); print("MARCH", f"{Dn:g}", f"a {a}", f"Delta {r[0]:.9f}", f"guess miss {r[0]-g:.1e}", f"slope {sl:.5f}", f"res {r[1]:.1e}", f"{r[2]:.0f}s", flush=True)
    pool.append(dst); pts.append((Dn, r[0])); D = Dn
    if r[2] > 1200: print("MARCH stopped: solve over 20 min", flush=True); break
