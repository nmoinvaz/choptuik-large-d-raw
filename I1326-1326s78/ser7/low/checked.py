import os, sys, glob, numpy as np
os.environ["LADDER_THREADS"] = "1"
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
sys.path.insert(0, '/home/nathan/Source/out-1326s78/ser'); import steplog
O = "/home/nathan/Source/out-1326s78/ser"; F = f"{O}/march7"; T = f"{O}/chk"; os.makedirs(T, exist_ok=True)
def one(src, D, M, J, a, tag, exe="FASTDD"):
    S.EXE = f"/home/nathan/Source/out-1326s78/bin/{exe}"; dst = f"{T}/{tag}_D{D}.npz"; r = N.solve(src, dst, D, M, J, 0.0, a)
    if r is None: print("CHK", D, tag, "no solve", flush=True); return dst, None
    print("CHK", D, tag, f"Delta {r[0]:.12f} res {r[1]:.1e} {r[2]:.0f}s", flush=True); return dst, r
for arg in sys.argv[1:]:
    D, _, JJ = arg.partition(":")
    p = glob.glob(f"{F}/g33_J{JJ or '*'}_a*_D{D}.npz"); src = min(p, key=lambda f: int(f.split("_J")[1].split("_")[0])); z = np.load(src); J, a = int(z["J"]), round(float(z["a"]), 4)
    J2 = int(np.ceil(J * 1.25 / 10) * 10); a2 = round(a + 0.002, 4)
    d33 = S.ConvV(33, J, a, float(z["e"])).report(z["x"])["Delta"]
    s41, r41 = one(src, D, 41, J, a, f"M41_J{J}_a{a}")
    _, r41j = one(s41, D, 41, J2, a, f"M41_J{J2}_a{a}")
    q, r33b = one(src, D, 33, J, a2, f"M33_J{J}_a{a2}", "FASTDD10")
    for _ in range(3):
        if r33b is None or r33b[1] < 1e-9: break
        q, r33b = one(q, D, 33, J, a2, f"M33_J{J}_a{a2}r", "FASTDD10")
    if r33b is not None and r33b[1] >= 1e-9: print("CHK", D, "second a not converged, res", f"{r33b[1]:.1e}", flush=True); r33b = None
    if None in (r41, r41j): sys.exit(1)
    ms, js = abs(r41[0] - d33), abs(r41j[0] - r41[0]); M, r, rs, sec = 41, r41, ms, r41[2]
    if ms > 1e-6:
        _, r49 = one(s41, D, 49, J, a, f"M49_J{J}_a{a}")
        if r49 is None: sys.exit(1)
        M, r, rs, sec = 49, r49, abs(r49[0] - r41[0]), r49[2]
    row = f"7,{D},low,{r[0]:.12f},{M},{J},{a},{rs:.1e},{js:.1e},{sec:.0f}"
    print("CHK", D, "ROW", row, "| M33 to 41", f"{ms:.2e}", "| second a", a2, "M33 minus M33:", (f"{r33b[0]-d33:+.2e}" if r33b else "no solve"), flush=True)
    open(f"{O}/chk_rows.csv", "a").write(row + "\n")
