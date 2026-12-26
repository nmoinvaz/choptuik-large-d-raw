import os, sys
os.environ["LADDER_THREADS"] = "1"
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FAST35"
F = "/home/nathan/Source/out-1326s78/ser/march7"; D, a0, a1 = sys.argv[1:4]; J = 210
src = f"{F}/m33_J{J}_D{D}.npz" if a0 == "0.03" else f"{F}/m33_J{J}_a{a0}_D{D}.npz"
r = N.solve(src, f"{F}/m33_J{J}_a{a1}_D{D}.npz", D, 33, J, 0.0, float(a1)); print("REA", D, a1, r and round(r[0], 9), flush=True)
