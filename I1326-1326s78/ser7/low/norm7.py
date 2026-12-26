import sys, glob, os, numpy as np
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_n as L, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FAST"
R = "/home/nathan/Source/out-1326s78/ref/I1326-series-win2/states"; O = "/home/nathan/Source/out-1326s78/ser/n7ref"
for p in sorted(glob.glob(R + "/walk7down/*.npz") + [q for q in glob.glob(R + "/walk7/D*.npz")], key=lambda q: -float(np.load(q)["e"]) if 0 else float(np.load(q)["e"])):
    z = np.load(p); e = float(z["e"]); D = "inf" if e == 0 else f"{1 / e + 2:.10g}"; dst = f"{O}/n7_D{D}.npz"
    if os.path.exists(dst): continue
    inp = dst[:-4] + ".in"; L.start(p, inp, None, None); rc, line, sec = L.solve(inp, dst, D, S.EXE, 3)
    s, x, r = L.residual(dst) if not rc else (None, None, None)
    print("NORM", D, rc, line[-60:], f"{sec:.0f}s", "Delta", None if rc else round(s.report(x)["Delta"], 9), flush=True)
