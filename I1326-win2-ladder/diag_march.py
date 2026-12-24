import os, sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import numpy as np, mpmath as mp
from multidouble import DDLu
from ladder_reduce import C, move
from ladder_8up_march import predict, load_o, delta, own_tail, setup, Full
mp.mp.dps = 70
o = "D:/choptuik-ladder8-out/grid/"
known = []
for f in ("m32null_50", "m32_6_59"):
    z, meta = load_o(o + f + ".npz")
    known.append((mp.mpf(meta["D_str"]), [np.asarray(p) for p in z[:4]]))
for D in ("59.25", "59.001"):
    z, q = own_tail([C(p) for p in predict(known, mp.mpf(D))], 32, 5, 23)
    c = setup(dict(meta, D=float(D), D_str=D), D, 5, 500, 2, z[0])
    c.tie_tail({n: v for n, v in q.items() if n > 5})
    full, s = Full(c), (np.zeros(0), np.zeros(0))
    f = full.F(z, s)
    for it in range(5):
        lu = DDLu(*full.border(z))
        dh, dl = (np.asarray(p) for p in lu.solve(C(-np.asarray(f[0])), C(-np.asarray(f[1]))))
        big = float(np.abs(full.w * dh).max())
        nF = float(np.abs(np.asarray(f[0])).max())
        line = f"D {D} it {it}: |F| {nF:.1e}, full step {big:.2e}, step / |F| {big / nF:.1e}; |F| after it times 1, 1/16, 1/256:"
        tries = {}
        for a in (1.0, 1 / 16, 1 / 256):
            zn = move(z, a * dh, a * dl)
            tries[a] = (zn, full.F(zn, s))
            line += f" {np.abs(np.asarray(tries[a][1][0])).max():.1e}"
        print(line, flush=True)
        a = min(tries, key=lambda a: np.abs(np.asarray(tries[a][1][0])).max()) if it >= 2 else 1.0
        z, f = tries[a]
