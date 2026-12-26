import os, sys, glob, numpy as np
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
sys.path.insert(0, "/home/nathan/Source/out-1326s78/ser"); import steplog
O = "/home/nathan/Source/out-1326s78/ser"; F = f"{O}/march7"; T = f"{O}/chk41"; os.makedirs(T, exist_ok=True)
def one(src, D, M, J, a, tag, exe="FASTDD6"):
    S.EXE = f"/home/nathan/Source/out-1326s78/bin/{exe}"; dst = f"{T}/{tag}_D{D}.npz"; r = N.solve(src, dst, D, M, J, 0.0, a)
    if r is None: print("C41", D, tag, "no solve", flush=True); return dst, None
    lg = f"{O}/steplogs/{os.path.basename(dst)[:-4]}.out"; ls = ""
    if os.path.exists(lg):
        st = [l.split("step")[1].split()[0] for l in open(lg) if l.startswith("it ")]; ls = f" steps {len(st)} last|step| {st[-1] if st else '?'}"
    print("C41", D, tag, f"Delta {r[0]:.12f} res {r[1]:.1e} {r[2]:.0f}s{ls}", flush=True); return dst, r
D, JJ = sys.argv[1].split(":"); MS = [int(m) for m in sys.argv[2].split(",")]
p = glob.glob(f"{F}/m41/h41_J{JJ}_a*_D{D}.npz") + glob.glob(f"{F}/g41_J{JJ}_a*_D{D}.npz"); src = p[0]; z = np.load(src); J, a = int(z["J"]), round(float(z["a"]), 4)
d41 = S.ConvV(41, J, a, float(z["e"])).report(z["x"])["Delta"]; a2 = round(a + 0.002, 4); J2 = int(np.ceil(J * 1.25 / 10) * 10)
_, rj = one(src, D, 41, J2, a, f"M41_J{J2}_a{a}")
_, ra = one(src, D, 41, J, a2, f"M41_J{J}_a{a2}", "FASTDD10")
print("C41", D, "J step", None if rj is None else f"{abs(rj[0]-d41):.1e}", "second a", None if ra is None else f"{ra[0]-d41:+.2e} res {ra[1]:.1e}", flush=True)
prev, cur, dp = src, None, d41; Mp = 41
for M in MS:
    cur, r = one(prev, D, M, J, a, f"M{M}_J{J}_a{a}")
    if r is None: sys.exit(1)
    st = abs(r[0] - dp); row = f"7,{D},low,{r[0]:.12f},{M},{J},{a},{st:.1e},{abs(rj[0]-d41):.1e},{r[2]:.0f}"
    print("C41", D, "M", Mp, "->", M, f"step {st:.2e}", "ROW", row, flush=True); open(f"{O}/chk41_rows.csv", "a").write(row + "\n")
    prev, dp, Mp = cur, r[0], M
    if st < 1e-8: break
