import os, sys, numpy as np
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
sys.path.insert(0, '/home/nathan/Source/out-1326s78/ser'); import steplog
S.EXE = "/home/nathan/Source/out-1326s78/bin/FASTDD"
T = "/home/nathan/Source/out-1326s78/ser/chk"
D, J, a, MF, MT = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
s49 = f"{T}/M{MF}_J{J}_a{a}_D{D}.npz"; z = np.load(s49); d49 = S.ConvV(MF, J, a, float(z["e"])).report(z["x"])["Delta"]
r = N.solve(s49, f"{T}/M{MT}_J{J}_a{a}_D{D}.npz", D, MT, J, 0.0, a)
if r is None: print("MT", D, "no solve", flush=True); sys.exit(1)
print("MNEXT", D, MF, MT, f"{d49:.12f} {r[0]:.12f} step {abs(r[0]-d49):.2e} res {r[1]:.1e} {r[2]:.0f}s", flush=True)
open(f"/home/nathan/Source/out-1326s78/ser/mnext_rows.csv", "a").write(f"7,{D},low,{r[0]:.12f},{MT},{J},{a},{abs(r[0]-d49):.1e},,{r[2]:.0f}\n")
