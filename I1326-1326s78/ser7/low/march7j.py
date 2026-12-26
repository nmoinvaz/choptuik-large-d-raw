import os, sys, numpy as np
os.environ["LADDER_THREADS"] = "3"
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FASTDD"
O = "/home/nathan/Source/out-1326s78/ser"; F = f"{O}/march7"
M, Dstop = int(sys.argv[1]), float(sys.argv[2])
import math
def Jfun(D): return 250 + 18 * (34 - D) if D >= 22 else 466 * (19 / (D - 3)) ** 1.71 * (1.45 if D < 19.5 else 1.0)
def amap(D):
    k = int((34 - D) // 2 + 1e-9) if D < 34 else 0; bottom = 34 - 2 * (k + 1)
    return round(0.046 + 0.002 * k, 4), int(math.ceil(Jfun(bottom) / 10) * 10)
a, J = 0.06, 1020; pool = []; pts = []
for D in ["20", "19.5", "19", "18.5"]:
    dst = f"{F}/m41/h41_J1020_a0.06_D{D}.npz"; z = np.load(dst); d = S.ConvV(41, 1020, a, 1 / (float(D) - 2)).report(z["x"])["Delta"]; pool.append(dst); pts.append((float(D), d))
def convert(an, Jn):
    global pool, pts, a, J
    if Jn > 1.2 * J:
        convert(an, int(math.ceil(math.sqrt(J * Jn) / 10) * 10)); a2 = a

    pool, pts = pool[-4:], pts[-4:]; new = []
    for p, (d, _) in zip(pool, pts):
        q = f"{F}/g{M}_J{Jn}_a{an}_D{d:g}.npz"; r = N.solve(p, q, f"{d:g}", M, Jn, 0.0, an) if not os.path.exists(q) else (1,)
        if r is None or (len(r) > 1 and r[1] > 1e-9): print("MARCH a/J change failed at", d, an, Jn, r and r[:2], flush=True); sys.exit(1)
        new.append(q); print("MARCH re-aJ", an, Jn, d, flush=True)
    pts = [(d, S.ConvV(M, Jn, an, 1 / (d - 2)).report(np.load(q)["x"])["Delta"]) for q, (d, _) in zip(new, pts)]; pool = new; a, J = an, Jn
D = 18.5; step = 0.25
while D > Dstop + 1e-9:
    Dn = round(max(D - step, Dstop), 4); an, Jn = amap(Dn)
    if (an, Jn) != (a, J): convert(an, Jn)
    g, ds = N.guess(pool, f"{Dn:g}", f"{F}/guess.npz"); dst = f"{F}/g{M}_J{J}_a{a}_D{Dn:g}.npz"
    r = N.solve(f"{F}/guess.npz", dst, f"{Dn:g}", M, J)
    if r is None or abs(r[0] - g) > 1e-3 or r[1] > 1e-9:
        print("MARCH", Dn, "no solve" if r is None else f"miss {r[0]-g:.2e} res {r[1]:.1e} (Delta {r[0]:.9f}, guess {g:.9f})", "step", step, flush=True); step /= 2
        if step < 0.05: print("MARCH stopped", flush=True); break
        continue
    sl = (r[0] - pts[-1][1]) / (Dn - pts[-1][0]); print("MARCH", f"{Dn:g}", f"a {a} J {J}", f"Delta {r[0]:.9f}", f"guess miss {r[0]-g:.1e}", f"slope {sl:.5f}", f"res {r[1]:.1e}", f"{r[2]:.0f}s", flush=True)
    pool.append(dst); pts.append((Dn, r[0])); D = Dn
    if r[2] > 3600 or J > 3000: print("MARCH stopped: solve over 1 h or J over 3000", flush=True); break
