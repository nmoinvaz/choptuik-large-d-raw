"""residual by block and harmonic at a start and at the end of its approach: START R.json D KF held|newton"""
import json, sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp, numpy as np
from ladder_reduce import C, Reduced, approach, with_tail
from ladder_solve import setup, newton
from octo_corrector import load_o
mp.mp.dps = 60
z8, meta = load_o(sys.argv[1]); D, kf, how = sys.argv[3], int(sys.argv[4]), sys.argv[5]
M, K, k = 32, len(meta["nodes"]), kf + 1
z = [C(np.array(q)) for q in z8[:4]]
z, q = with_tail(z, M, 5, 23, None, json.load(open(sys.argv[2]))["quotients"])
def system(zh):
    c = setup(meta, D, kf, 400, 4, zh); c.tie_tail({n: v for n, v in q.items() if n > kf}); return c
th = np.pi * np.arange(M) / M
def show(label, c, z):
    F = c.F(z); v = np.asarray(F[0]) + np.asarray(F[1])
    names = ["center"] + [f"segment {a:g}-{b:g}" for a, b in zip(meta["nodes"][:-1], meta["nodes"][1:])] + ["horizon"]
    print(f"{label}: Delta {z[0][-1]:.8f}, max |F| {np.abs(v).max():.2e}, phase row {abs(v[-1]):.1e}")
    for b, nm in enumerate(names):
        blk = v[3*M*b:3*M*(b+1)]
        line = []
        for i, f in enumerate("pmc"):
            row = blk[M*i:M*(i+1)]
            hs = range(1, 32, 2) if f != "c" else range(0, 32, 2)
            amp = {n: abs(2/M*complex(row@np.cos(n*th), row@np.sin(n*th))) / (2 if n == 0 else 1) for n in hs}
            top = sorted(amp, key=amp.get, reverse=True)[:3]
            line.append(f"{f}: " + " ".join(f"h{n} {amp[n]:.1e}" for n in top))
        print(f"  {nm:16s} max {np.abs(blk).max():.1e} | " + " | ".join(line))
c = system(z[0]); show("start", c, z)
if how == "held":
    z, nF, ok = approach(c, z, None, k, 1e-10, False)
else:
    z, nF, ok = newton(c, z, None, 1e-6, 30, say="near")
c = system(z[0]); show(f"after the {how} approach (ok {ok})", c, z)
r = Reduced(c, z, None, k)
v = sum(np.asarray(p) for p in c.F(z)[:2])
s = r.U.T @ v
rest = v - r.U @ s
print(f"gains " + " ".join(f"{g:.0e}" for g in r.gv) + f"; residual along the {k} held left directions {np.abs(s).max():.1e}, off them {np.abs(rest).max():.1e}")
