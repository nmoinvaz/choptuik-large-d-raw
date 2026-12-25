"""real_local.py CKPT_C OUT.json: the box real leg from the arc end (order 22) with the midpoints (y, V0, V5, W05, W55) kept at every step;
then, for each step k, the flow from the box's state k to the box's t_(k+1) differentiated numerically (s = +-1, +-2, d = 1e-22, plain Taylor as
fd_station) and the W05 it gives compared with the box's state k + 1: relative to max|W05|. The seed gap is 0 by construction."""
import sys, json, time
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
import numpy as np
from flint import acb, arb, acb_mat, ctx
import certify_M as CM, certify_M_sys as CS, certify_M_lohner as CL, certify_M2 as M2, certify_M2_lohner as C2, la
import validated_int as VI
ctx.prec = CM.PREC
d = json.load(open(sys.argv[1])); out = sys.argv[2]
assert d["leg"] == 2 and float.fromhex(d["t"]) == 0.0
c, Q, q, var, w2, pdx = C2.load2(d["sets"])
NT, NJ = CM.orders(5)
lo = C2.LohnerM2(CS.SysM(5), c, Q, q, NT, var, w2, pdx, NJ)
lo.total_steps = d["total_steps"]
s = lo.s
leg = CS.legs_for(CM.path_for(5))[2]
n = len(c); nd = n - 1
pidx = C2.pair_index(6)
mid = lambda z: acb(z.real.mid(), z.imag.mid())
def grab():
    cV, QV, qV = lo.var; cW, QW, qW = lo.w2
    Vb = cV + VI.unstack(QV * qV); Wb = cW + VI.unstack(QW * qW)
    g = lambda M, j: [mid(M[i, j]) for i in range(n)]
    return dict(y=[mid(acb(lo.c[i])) for i in range(n)], V0=g(Vb, 0), V5=g(Vb, 5), W05=g(Wb, pidx[(0, 5)]), W55=g(Wb, pidx[(5, 5)]))
states = []; ts = []; hs = []
def cb(t, h, nst):
    states.append(grab()); ts.append(t); hs.append(h)
CL.CKPT_SEC = -1.0
t0 = time.time()
lo.run(leg, float.fromhex(d["h"]), t_start=0.0, steps_start=0, ckpt=cb)
states.append(grab()); ts.append(1.0)
print(f"box real leg: {len(ts) - 1} steps, {time.time() - t0:.0f} s", flush=True)
N, tol = CM.NUM_N, CM.NUM_TOL
delta = arb("1e-22")
def seg(st, ta, tb, sg):
    e = acb(sg * delta); e2 = acb(sg * sg * delta * delta / 2)
    y = [mid(st["y"][i] + e * st["V5"][i] + e2 * st["W55"][i]) for i in range(n)]
    y[nd] = st["y"][nd]
    V = acb_mat([[mid(st["V0"][i] + e * st["W05"][i])] for i in range(n)])
    t = ta
    while t < tb:
        Ys, ctxs = CL.taylor_Y(s, leg, acb(t), y, N)
        cs = [Y.coeffs() for Y in Ys[:nd]]
        cmax = lambda k: max(float(abs(cc[k]).mid()) if k < len(cc) else 0.0 for cc in cs) + 1e-300
        ymax = max(1.0, max(float(abs(cc[0]).mid()) for cc in cs))
        h = min(la.fpow(tol * ymax / cmax(N), 1.0 / N), la.fpow(tol * ymax / cmax(N - 1), 1.0 / (N - 1)), tb - t)
        Vk, A0 = CL.taylor_V_cols(s, ctxs, N, V, with_A0=True)
        h = min(h, CL.NUM_RATE / A0)
        wj = max(float(abs(V[i, 0]).mid()) for i in range(n)) + 1e-300
        for k in (N - 1, N):
            ck = max(float(abs(Vk[k][i, 0]).mid()) for i in range(n)) / wj + 1e-300
            h = min(h, la.fpow(tol / ck, 1.0 / k))
        g40 = 2.0 ** -40
        h = min(max(int(h / g40), 1) * g40, tb - t) if tb - t > 2 * g40 else tb - t
        hh = acb(h)
        y = [mid(VI.evalpoly(Ys[i], hh, N)) for i in range(nd)] + y[nd:]
        Wn = Vk[N]
        for k in range(N - 1, -1, -1):
            Wn = Wn * hh + Vk[k]
        V = acb_mat([[mid(Wn[i, 0])] for i in range(n)])
        t += h
        if tb - t < 1e-15:
            t = tb
    return [V[i, 0] for i in range(n)]
rows = []
for k in range(len(ts) - 1):
    R = {sg: seg(states[k], ts[k], ts[k + 1], sg) for sg in (1, -1, 2, -2)}
    D1 = [(R[1][i] - R[-1][i]) / (2 * delta) for i in range(n)]
    D2 = [(R[2][i] - R[-2][i]) / (4 * delta) for i in range(n)]
    Rich = [(4 * D1[i] - D2[i]) / 3 for i in range(n)]
    bW = states[k + 1]["W05"]
    sc = max(float(abs(x).upper()) for x in Rich)
    ek = max(float(abs(bW[i] - Rich[i]).upper()) for i in range(n)) / sc
    ec = max(float(abs(bW[i] * (1 + arb("5e-9")) - Rich[i]).upper()) for i in range(n)) / sc
    e12 = max(float(abs(D1[i] - D2[i]).upper()) for i in range(n)) / sc
    rows.append(dict(k=k, t=ts[k], tn=ts[k + 1], h=ts[k + 1] - ts[k], maxW05=sc, e=ek, ctrl=ec, fd12=e12))
    print(f"step {k + 1:3d} t {ts[k]:.6f} -> {ts[k + 1]:.6f} h {ts[k + 1] - ts[k]:.3e} max|W05| {sc:.2e} e_k {ek:.2e} (fd +-1 vs +-2 {e12:.1e}; control {ec:.1e})", flush=True)
json.dump(rows, open(out, "w"))
print("sum e_k", sum(r["e"] for r in rows))
