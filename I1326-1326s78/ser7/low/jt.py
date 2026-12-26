import os, sys, numpy as np
os.environ["LADDER_THREADS"] = sys.argv[4]
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FASTDD6"
F = "/home/nathan/Source/out-1326s78/ser/march7"; D, J2 = sys.argv[1], int(sys.argv[2]); a = float(sys.argv[3])
src = f"{F}/g41_J1020_a{a}_D{D}.npz"; z = np.load(src); d0 = S.ConvV(41, 1020, a, float(z["e"])).report(z["x"])["Delta"]
r = N.solve(src, f"{F}/jt_J{J2}_D{D}.npz", D, 41, J2, 0.0, a)
print("JT", D, "J 1020 ->", J2, "Delta", d0, r and r[0], "diff", r and r[0] - d0, "res", r and r[1], r and r[2], flush=True)
