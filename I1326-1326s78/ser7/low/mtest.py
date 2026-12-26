import os, sys
os.environ["LADDER_THREADS"] = "2"
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FAST"
O = "/home/nathan/Source/out-1326s78/ser"; F = f"{O}/march7"
for D in ["45.05", "42.05", "40"]:
    src = f"{F}/m33_J210_D{D}.npz"; base = N.solve(src, f"{F}/chk_M33_J210_D{D}.npz", D, 33, 210, 1e-4)
    for M, J in [(41, 210), (33, 240)]:
        r = N.solve(src, f"{F}/chk_M{M}_J{J}_D{D}.npz", D, M, J, 1e-4); print("MTEST", D, M, J, f"{r[0]:.9f}", "vs M33 J210", f"{r[0]-base[0]:+.2e}", f"{r[2]:.0f}s", flush=True)
