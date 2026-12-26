import os, sys, glob
os.environ["LADDER_THREADS"] = "2"
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FAST"
O = "/home/nathan/Source/out-1326s78/ser"; F = "/home/nathan/Source/out-1326s78/for_s8"
m17 = glob.glob(f"{O}/p8/s8_D*_M17_J130.npz") + [f"{O}/ai8/s8_inf_a0.0295696_M17_J130.npz"]
m25 = glob.glob(f"{O}/p8c/s8_D*_M25_J210.npz") + glob.glob(f"{O}/p8d/s8_D*_M25_J210.npz")
for D in ["inf", "300", "150", "100", "78", "65", "56"]:
    pool = m25 if D in ("78", "65", "56") else m17
    g, ds = N.guess(pool, D, f"{O}/g8_{D}.npz"); dst = f"{F}/s8_D{D}_M25_J210.npz"
    r = N.solve(f"{O}/g8_{D}.npz", dst, D, 25, 210)
    print("FOR8", D, "guess", round(g, 6), "solved", r and round(r[0], 9), "res", r and f"{r[1]:.1e}", flush=True)
