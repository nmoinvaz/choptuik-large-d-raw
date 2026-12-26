import sys, os
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FASTDD10"
src, D, J, a2 = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4])
r = N.solve(src, f"/home/nathan/Source/out-1326s78/ser/chk/a2_{D}_{a2}.npz", D, 33, J, 0.0, a2)
print("A2", D, a2, None if r is None else f"Delta {r[0]:.12f} res {r[1]:.1e} {r[2]:.0f}s")
