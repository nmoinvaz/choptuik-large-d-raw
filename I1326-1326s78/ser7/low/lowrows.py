import os, sys, numpy as np
os.environ["LADDER_THREADS"] = "1"
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FASTDD"
O = "/home/nathan/Source/out-1326s78/ser"; F = f"{O}/march7"; T = f"{O}/low"; os.makedirs(T, exist_ok=True)
CFG = {"50": ("49.55", f"{F}/m33_J210_D49.55.npz", 0.03, 270, 310, 0.036), "46": ("45.05", f"{F}/m33_J210_D45.05.npz", 0.03, 270, 310, 0.036),
       "42": ("42.05", f"{F}/m33_J210_D42.05.npz", 0.03, 270, 310, 0.036), "38": ("38", f"{F}/m33_J210_a0.04_D38.npz", 0.046, 250, 290, 0.052),
       "34": ("34", f"{F}/m33_J210_a0.04_D34.npz", 0.046, 250, 290, 0.052)}
def one(src, D, M, J, a, tag, exe="FASTDD"):
    S.EXE = f"/home/nathan/Source/out-1326s78/bin/{exe}"
    dst = f"{T}/{tag}_D{D}.npz"; r = N.solve(src, dst, D, M, J, 0.0, a)
    if r is None: print("LOW", D, tag, "no solve", flush=True); sys.exit(1)
    print("LOW", D, tag, f"Delta {r[0]:.12f} res {r[1]:.1e} {r[2]:.0f}s", flush=True); return dst, r
for D in sys.argv[1:]:
    D0, src, a, J, J2, a2 = CFG[D]
    if D0 != D: src, _ = one(src, D0, 33, J, a, f"M33_J{J}_a{a}_start")
    s33, r33 = one(src, D, 33, J, a, f"M33_J{J}_a{a}")
    s41, r41 = one(s33, D, 41, J, a, f"M41_J{J}_a{a}")
    _, r41j = one(s41, D, 41, J2, a, f"M41_J{J2}_a{a}")
    _, r33b = one(s33, D, 33, J, a2, f"M33_J{J}_a{a2}", "FASTDD10")
    ms, js = abs(r41[0] - r33[0]), abs(r41j[0] - r41[0])
    M, r, rs, sec = 41, r41, ms, r41[2]
    if ms > 1e-6:
        _, r49 = one(s41, D, 49, J, a, f"M49_J{J}_a{a}"); M, r, rs, sec = 49, r49, abs(r49[0] - r41[0]), r49[2]
    print("LOW", D, "ROW", f"7,{D},low,{r[0]:.12f},{M},{J},{a},{rs:.1e},{js:.1e},{sec:.0f}", "| M33 to 41 step", f"{ms:.2e}", f"| second a {a2} M33 minus M33:", f"{r33b[0]-r33[0]:+.2e}", flush=True)
    with open(f"{O}/low_rows.csv", "a") as f: f.write(f"7,{D},low,{r[0]:.12f},{M},{J},{a},{rs:.1e},{js:.1e},{sec:.0f}\n")
