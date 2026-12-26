import os, sys, numpy as np
os.environ["LADDER_THREADS"] = "1"
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FASTDD6"
O = "/home/nathan/Source/out-1326s78/ser"; F = f"{O}/march7"
D = sys.argv[1]; pool = [f"{F}/m41/h41_J1020_a0.06_D20.npz", f"{F}/m41/h41_J1020_a0.06_D19.npz", f"{F}/m41/h41_J1020_a0.06_D18.5.npz", f"{F}/g41_J1020_a0.06_D18.25.npz"]
pool = [p for p in pool if os.path.exists(p)]
print("pool", [os.path.basename(p) for p in pool], flush=True)
g, ds = N.guess(pool, D, f"{F}/d18_guess.npz"); dst = f"{F}/g41_J1020_a0.06_D{D}.npz"
r = N.solve(f"{F}/d18_guess.npz", dst, D, 41, 1020, 0.0, 0.06)
print("D18", D, "guess", g, "solve", r, "miss", None if r is None else r[0] - g, flush=True)
