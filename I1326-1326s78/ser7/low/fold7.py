import os, sys, csv, numpy as np
os.environ["LADDER_THREADS"] = "1"
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FAST"
O = "/home/nathan/Source/out-1326s78/ser"; R = f"{O}/n7ref"; F = f"{O}/fold7"; os.makedirs(F, exist_ok=True)
Ds0 = ["63", "59", "55", "50"]; Dn = ["49.9", "49.7", "49.6", "49.55"]
def run(M, a):
    J = 170; tag = f"M{M}_a{a}"; st = {}
    for D in Ds0:
        src = f"{R}/n7_D{D}.npz"
        for aa in [x for x in (0.036, 0.043, 0.05) if x <= a + 1e-9] if a > 0.03 else []:
            dst = f"{F}/{tag}_D{D}_a{aa}_M17.npz"; r = N.solve(src, dst, D, 17, 130, a=aa)
            if not r: print("FOLDRES", tag, "a chain failed", D, aa, flush=True); return
            src = dst
        dst = f"{F}/{tag}_D{D}.npz"; r = N.solve(src, dst, D, M, J, a=a if a > 0.03 else None)
        if not r: print("FOLDRES", tag, "lift failed", D, flush=True); return
        st[D] = (dst, r[0])
    pool = [v[0] for v in st.values()]; pts = [(50.0, st["50"][1])]
    for D in Dn:
        g, _ = N.guess(pool, D, f"{F}/{tag}_guess.npz"); dst = f"{F}/{tag}_D{D}.npz"; r = N.solve(f"{F}/{tag}_guess.npz", dst, D, M, J)
        print("FOLDRES", tag, "D", D, "guess", round(g, 6), "solved", r and round(r[0], 9), flush=True)
        if not r: break
        pool.append(dst); pts.append((float(D), r[0]))
    pts = sorted(pts); sl = [((d0 + d1) / 2, ((x1 - x0) / (d1 - d0)) ** -2) for (d0, x0), (d1, x1) in zip(pts, pts[1:])]
    if len(sl) >= 3:
        k = np.polyfit([s[0] for s in sl], [s[1] for s in sl], 1); print("FOLDRES", tag, "slope^-2 zero at D", round(-k[1] / k[0], 4), "from", [(round(a_, 3), round(b, 1)) for a_, b in sl], flush=True)
    with open(f"{F}/fold.csv", "a") as f:
        for d, x in pts: f.write(f"{M},{J},{a},{d},{x:.12f}\n")
for M, a in [(25, 0.03), (33, 0.03), (25, 0.05), (33, 0.05)]: run(M, a)
