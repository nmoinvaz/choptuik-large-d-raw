import os, sys, numpy as np
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FASTDD"
T = "/home/nathan/Source/out-1326s78/ser/chk"
D, J, a = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
s49 = f"{T}/M49_J{J}_a{a}_D{D}.npz"; z = np.load(s49); d49 = S.ConvV(49, J, a, float(z["e"])).report(z["x"])["Delta"]
r = N.solve(s49, f"{T}/M57_J{J}_a{a}_D{D}.npz", D, 57, J, 0.0, a)
if r is None: print("M57", D, "no solve", flush=True); sys.exit(1)
print("M57", D, f"M49 {d49:.12f} M57 {r[0]:.12f} step {abs(r[0]-d49):.2e} res {r[1]:.1e} {r[2]:.0f}s", flush=True)
open(f"/home/nathan/Source/out-1326s78/ser/m57_rows.csv", "a").write(f"7,{D},low,{r[0]:.12f},57,{J},{a},{abs(r[0]-d49):.1e},,{r[2]:.0f}\n")
