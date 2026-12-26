import os, sys, csv, numpy as np
os.environ["LADDER_THREADS"] = "2"
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FAST"
O = "/home/nathan/Source/out-1326s78/ser"; F = f"{O}/march7"; C = f"{O}/m7c"
for D in ["45.05", "42.05", "40"]:
    src = f"{F}/m33_J210_D{D}.npz"; z = np.load(src); base = S.ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])).report(z["x"])["Delta"]
    for M, J in [(41, 210), (33, 240)]:
        r = N.solve(src, f"{F}/chk_M{M}_J{J}_D{D}.npz", D, M, J, 1e-4)
        print("MTEST", D, f"M {M} J {J}", f"{r[0]:.9f}" if r else None, "minus M33 J210 state", r and f"{r[0]-base:+.2e}", flush=True)
rows = {r[1]: r for r in csv.reader(open(f"{C}/rows.csv"))}
for D in ["56", "57.1163", "60.6557"]:
    r = rows[D]; src = f"{C}/s7_D{D}_M41_J210.npz"; n = N.solve(src, f"{C}/s7_D{D}_M49_J210.npz", D, 49, 210, 1e-4)
    if not n: print("M49", D, "no solve", flush=True); continue
    ms = abs(n[0] - float(r[2])); err = max(ms, float(r[8]))
    open(f"{C}/rows49.csv", "a").write(f"7,{D},{n[0]:.12f},series,49,210,{n[3]:.10g},{err:.1e},{r[8]},{n[1]:.1e},{n[2]:.0f}\n")
    print("M49", D, f"Delta {n[0]:.12f}", f"M step 41->49 {ms:.2e}", f"{n[2]:.0f}s", flush=True)
