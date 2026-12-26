import os, sys, numpy as np
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FASTDD"
O = "/home/nathan/Source/out-1326s78/ser"; T = f"{O}/atest2"; os.makedirs(T, exist_ok=True)
D, src, a0, Jfull = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]); J = int(round(Jfull * 0.6 / 10) * 10)
z = np.load(src); ref = S.ConvV(33, Jfull, a0, float(z["e"])).report(z["x"])["Delta"]
print("AT ref", D, a0, Jfull, f"{ref:.12f}", "J test", J, flush=True)
cur, a = src, a0
for k in range(0, 11):
    a = round(a0 + 0.002 * k, 4) if k else a0
    dst = f"{T}/J{J}_a{a}_D{D}.npz"; r = N.solve(cur, dst, D, 33, J, 0.0, a)
    if r is None: print("AT", a, "no solve", flush=True); break
    print("AT", f"a {a} J {J} Delta {r[0]:.12f} miss {r[0]-ref:+.2e} res {r[1]:.1e} {r[2]:.0f}s", flush=True); cur = dst
