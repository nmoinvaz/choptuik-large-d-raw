import os, sys
os.environ["LADDER_THREADS"] = "1"
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FAST"
F = "/home/nathan/Source/out-1326s78/ser/march7"
for D in ["45.05", "42.05", "40"]:
    b = f"{F}/m49_J270_a0.03_D{D}.npz"; r = N.solve(b, f"{F}/m49_J300_a0.03_D{D}.npz", D, 49, 300, 1e-4)
    if r is None: print("JSER", D, "no solve", flush=True); continue
    z = N.np.load(b); d0 = N.S.ConvV(49, 270, float(z["a"]), float(z["e"])).report(z["x"])["Delta"]
    print("JSER", D, f"M49 J270 {d0:.12f} J300 {r[0]:.12f} step {abs(r[0]-d0):.2e} res {r[1]:.1e} sec {r[2]:.0f}", flush=True)
