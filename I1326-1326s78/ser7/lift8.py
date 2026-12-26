import os, sys, glob
os.environ["LADDER_THREADS"] = "2"
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FAST"
O = "/home/nathan/Source/out-1326s78/ser"; os.makedirs(f"{O}/p8c", exist_ok=True)
Ds = sys.argv[1].split(","); M = int(sys.argv[2]); J = int(sys.argv[3])
for D in Ds:
    src = glob.glob(f"{O}/p8b/s8_D{D}_M17_J130.npz")[0]
    r = N.solve(src, f"{O}/p8c/s8_D{D}_M{M}_J{J}.npz", D, M, J); print("LIFT", D, r and r[0], flush=True)
