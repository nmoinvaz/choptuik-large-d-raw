import os, sys, numpy as np
os.environ["LADDER_THREADS"] = "1"
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FASTDD"
F = "/home/nathan/Source/out-1326s78/ser/march7"
old = np.load(f"{F}/m33_J250_a0.046_D34.5.npz"); d0 = S.ConvV(33, 250, 0.046, float(old["e"])).report(old["x"])["Delta"]
r = N.solve(f"{F}/m33_J250_a0.046_D35.npz", f"{F}/dd_m33_J250_a0.046_D34.5.npz", "34.5", 33, 250, 0.0, 0.046)
print("DDTEST stored", f"{d0:.12f}", "dd", r and f"{r[0]:.12f}", "diff", r and f"{abs(r[0]-d0):.2e}", "res", r and f"{r[1]:.1e}", "sec", r and f"{r[2]:.0f}", flush=True)
