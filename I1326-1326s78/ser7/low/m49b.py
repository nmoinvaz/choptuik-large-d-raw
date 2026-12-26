import os, sys, numpy as np
os.environ["LADDER_THREADS"] = "2"
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FAST"
F = "/home/nathan/Source/out-1326s78/ser/march7"
for D in ["45.05", "42.05", "40"]:
    r = {}
    for M in (41, 49):
        src = f"{F}/chk_M41_J210_D{D}.npz"; r[M] = N.solve(src, f"{F}/m{M}_J270_a0.03_D{D}.npz", D, M, 270)
    print("M49STEP", D, f"M41 J270 {r[41][0]:.9f}", f"M49 J270 {r[49][0]:.9f}", f"step {abs(r[49][0]-r[41][0]):.2e}", flush=True)
