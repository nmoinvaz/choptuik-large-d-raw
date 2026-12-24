"""the Jacobian against a finite difference of the residual, after one Newton step of the march. argv: seed.npz dD kf ks"""
import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import numpy as np, mpmath as mp
from multidouble import DDLu
from ladder_reduce import C, move
from ladder_8up_march import load_o, own_tail, setup, Full
mp.mp.dps = 70
path, dD, kf, ks, mode = sys.argv[1], mp.mpf(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
z8, meta = load_o(path)
D = mp.nstr(mp.mpf(meta["D_str"]) + dD, 12)
M, K = int(meta["M"]), len(meta["nodes"])
z, q = own_tail([C(np.array(p)) for p in z8[:4]], M, kf, 23)
c = setup(dict(meta, D=float(D), D_str=D), D, kf, ks, 2, z[0])
c.tie_tail({n: v for n, v in q.items() if n > kf})
full, s = Full(c), (np.zeros(0), np.zeros(0))
c.fine = mode == "fine"
if mode == "all":
    def jac(z, c=c):
        j = c.s.jacobian_sub_s([C(np.asarray(p)) for p in z[:4]], np.arange(c.L), np.arange(c.L))
        return tuple(c.untie([np.asarray(j[0]), np.asarray(j[1])]))
    c.jacobian = jac
rng = np.random.default_rng(1)
for it in range(4):
    f = full.F(z, s)
    J = full.border(z)
    lu = DDLu(*J)
    dh, dl = (np.asarray(p) for p in lu.solve(C(-np.asarray(f[0])), C(-np.asarray(f[1]))))
    nF = np.abs(np.asarray(f[0])).max()
    print(f"D {D} after {it} steps: |F| {nF:.1e}, step {np.abs(full.w * dh).max():.1e}")
    for name, v in (("the step", dh / np.abs(dh).max()),):
        for eps in (1e-17, 1e-19):
            fp = full.F(move(z, eps * v, np.zeros(c.L)), s)
            fm = full.F(move(z, -eps * v, np.zeros(c.L)), s)
            val = lambda parts, i: mp.fsum(mp.mpf(float(np.asarray(p)[i])) for p in parts)
            fd = [(val(fp, i) - val(fm, i)) / (2 * mp.mpf(eps)) for i in range(c.L)]
            jv = [mp.fdot(np.asarray(J[0])[i].tolist(), v.tolist()) + mp.fdot(np.asarray(J[1])[i].tolist(), v.tolist())
                  for i in range(c.L)]
            e = [abs(x - y) for x, y in zip(fd, jv)]
            i = max(range(c.L), key=lambda i: e[i])
            b, m = divmod(i, M)
            big = max(abs(x) for x in jv)
            print(f"  along {name}, eps {eps:g}: |J v| {float(big):.2e}, |fd - J v| {float(e[i]):.2e} at row {i} (block {b}, point {m})")
    z = move(z, dh, dl)
