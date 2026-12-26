import os, sys
os.environ["LADDER_THREADS"] = sys.argv[1]
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FASTDD6"
F = "/home/nathan/Source/out-1326s78/ser/march7"; J2 = int(sys.argv[2])
for D in sys.argv[3:]:
    src = f"{F}/g41_J1020_a0.06_D{D}.npz"; dst = f"{F}/g41_J{J2}_a0.06_D{D}.npz"
    r = N.solve(src, dst, D, 41, J2, 0.0, 0.06); print("CONV", D, r and r[:3], flush=True)
    if r is None: break
