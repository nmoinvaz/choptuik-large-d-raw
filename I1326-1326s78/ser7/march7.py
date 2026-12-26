import os, sys, numpy as np
os.environ["LADDER_THREADS"] = "2"
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FAST"
O = "/home/nathan/Source/out-1326s78/ser"; F = f"{O}/march7"; os.makedirs(F, exist_ok=True)
M, J, Dstop = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); a = 0.03
pool = []; pts = []
for D in ["55", "50", "49.7", "49.55"]:
    src = f"{O}/fold7/M{M}_a0.03_D{D}.npz"; dst = f"{F}/m{M}_J{J}_D{D}.npz"
    if not os.path.exists(src): src = f"{O}/n7ref/n7_D{D}.npz"
    r = N.solve(src, dst, D, M, J); print("MARCH", D, round(r[0], 9), flush=True); pool.append(dst); pts.append((float(D), r[0]))
D = 49.55; step = 0.5
while D > Dstop + 1e-9:
    Dn = round(max(D - step, Dstop), 4); g, ds = N.guess(pool, f"{Dn:g}", f"{F}/guess.npz"); dst = f"{F}/m{M}_J{J}_D{Dn:g}.npz"
    r = N.solve(f"{F}/guess.npz", dst, f"{Dn:g}", M, J)
    if r is None or abs(r[0] - g) > 1e-3:
        print("MARCH", Dn, "no solve" if r is None else f"miss {r[0]-g:.2e} (Delta {r[0]:.9f}, guess {g:.9f})", "step", step, flush=True); step /= 2
        if step < 0.05: print("MARCH stopped", flush=True); break
        continue
    sl = (r[0] - pts[-1][1]) / (Dn - pts[-1][0]); print("MARCH", f"{Dn:g}", f"Delta {r[0]:.9f}", f"guess miss {r[0]-g:.1e}", f"slope {sl:.5f}", f"res {r[1]:.1e}", f"{r[2]:.0f}s", flush=True)
    pool.append(dst); pts.append((Dn, r[0])); D = Dn
    if r[2] > 1200: print("MARCH stopped: solve over 20 min", flush=True); break
