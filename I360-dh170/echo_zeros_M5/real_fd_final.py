"""real_fd.py CKPT BOXFINAL.json [LEG]: from the box's own midpoints at the start of LEG (default 2, the real leg), integrate (y, V0) at
x = s d e_5 (s = +-1, +-2, d = 1e-22: y = c + s d V5 + s^2 d^2 W55 / 2, V0 + s d W05) with plain Taylor steps as fd_station, and compare the
Richardson W05 and the central V0, y with the box's values at the end (BOXFINAL, a box_extract file)."""
import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
from flint import acb, arb, acb_mat, ctx
import certify_M as CM, certify_M_sys as CS, certify_M_lohner as CL, certify_M2 as M2, certify_M2_lohner as C2, la
import validated_int as VI
ctx.prec = CM.PREC
d = json.load(open(sys.argv[1]))
leg_i = int(sys.argv[3]) if len(sys.argv) > 3 else 2
c, Q, q, var, w2, pdx = C2.load2(d["sets"])
cV, QV, qV = var; cW, QW, qW = w2
Vb = cV + VI.unstack(QV * qV); Wb = cW + VI.unstack(QW * qW)
n = len(c); nd = n - 1
pidx = C2.pair_index(6)
mid = lambda z: acb(z.real.mid(), z.imag.mid())
y0 = [mid(acb(c[i])) for i in range(n)]
V0 = [mid(Vb[i, 0]) for i in range(n)]; V5 = [mid(Vb[i, 5]) for i in range(n)]
W05 = [mid(Wb[i, pidx[(0, 5)]]) for i in range(n)]; W55 = [mid(Wb[i, pidx[(5, 5)]]) for i in range(n)]
print("leg", d["leg"], "t", float.fromhex(d["t"]), "steps", d["steps_leg"], flush=True)
s = CS.SysM(5); path = CM.path_for(5); leg = CS.legs_for(path)[leg_i]
N, tol = CM.NUM_N, CM.NUM_TOL
delta = arb("1e-22")
STOPS = [(float(a.split(":")[0]), a.split(":")[1]) for a in sys.argv[4:]]
def run(sg):
    e = acb(sg * delta); e2 = acb(sg * sg * delta * delta / 2)
    y = [mid(y0[i] + e * V5[i] + e2 * W55[i]) for i in range(n)]
    y[nd] = y0[nd]
    V = acb_mat([[mid(V0[i] + e * W05[i])] for i in range(n)])
    t = 0.0; ns = 0; rec = {}
    while t < 1.0:
        Ys, ctxs = CL.taylor_Y(s, leg, acb(t), y, N)
        cs = [Y.coeffs() for Y in Ys[:nd]]
        cmax = lambda k: max(float(abs(cc[k]).mid()) if k < len(cc) else 0.0 for cc in cs) + 1e-300
        ymax = max(1.0, max(float(abs(cc[0]).mid()) for cc in cs))
        h = min(la.fpow(tol * ymax / cmax(N), 1.0 / N), la.fpow(tol * ymax / cmax(N - 1), 1.0 / (N - 1)), 1.0 - t)
        Vk, A0 = CL.taylor_V_cols(s, ctxs, N, V, with_A0=True)
        h = min(h, CL.NUM_RATE / A0)
        wj = max(float(abs(V[i, 0]).mid()) for i in range(n)) + 1e-300
        for k in (N - 1, N):
            ck = max(float(abs(Vk[k][i, 0]).mid()) for i in range(n)) / wj + 1e-300
            h = min(h, la.fpow(tol / ck, 1.0 / k))
        g40 = 2.0 ** -40
        h = min(max(int(h / g40), 1) * g40, 1.0 - t)
        nx = [x for x, _ in STOPS if x > t]
        if nx:
            h = min(h, nx[0] - t)
        hh = acb(h)
        y = [mid(VI.evalpoly(Ys[i], hh, N)) for i in range(nd)] + y[nd:]
        Wn = Vk[N]
        for k in range(N - 1, -1, -1):
            Wn = Wn * hh + Vk[k]
        V = acb_mat([[mid(Wn[i, 0])] for i in range(n)])
        t += h; ns += 1
        for x, f in STOPS:
            if t == x:
                rec[x] = (list(y), [V[i, 0] for i in range(n)])
    print(f"s {sg:+d}: {ns} steps", flush=True)
    rec[1.0] = (y, [V[i, 0] for i in range(n)])
    return rec
R = {sg: run(sg) for sg in (1, -1, 2, -2)}
z = lambda s_: acb(arb(s_.split(",")[0]), arb(s_.split(",")[1]))
def gap(a, bb):
    return max(float(abs(x - y).upper()) for x, y in zip(a, bb)) / max(float(abs(y).upper()) for y in bb)
for t, fn in [(x, f) for x, f in STOPS] + [(1.0, sys.argv[2])]:
    b = json.load(open(fn))
    if "W05" not in b:
        cc, QQ, qq, vv, ww, pp = C2.load2(b["sets"])
        WW = ww[0] + VI.unstack(ww[1] * ww[2]) if not isinstance(ww[1], acb_mat) else ww[0] + VI.unstack(ww[1] * ww[2])
        b = {"W05": [f"{WW[i, pidx[(0, 5)]].real.mid().str(80, radius=False)},{WW[i, pidx[(0, 5)]].imag.mid().str(80, radius=False)}" for i in range(n)], "t": 1.0}
    D1 = [(R[1][t][1][i] - R[-1][t][1][i]) / (2 * delta) for i in range(n)]
    D2 = [(R[2][t][1][i] - R[-2][t][1][i]) / (4 * delta) for i in range(n)]
    Rich = [(4 * D1[i] - D2[i]) / 3 for i in range(n)]
    bW = [z(x) for x in b["W05"]]
    rel = [float(abs(bW[i] - Rich[i]).upper()) / (float(abs(Rich[i]).upper()) + 1e-300) for i in range(n)]
    w = [float(abs(Rich[i]).upper()) for i in range(n)]
    import numpy as np
    o = np.argsort(-np.array(w))
    print("  rows by |W05|: (row, |W05|, rel gap)", [(int(i), f"{w[i]:.1e}", f"{rel[i]:.1e}") for i in o[:8]])
    print("  rel gap quantiles (all rows) 10/50/90/100%:", [f"{np.quantile(rel, qq):.1e}" for qq in (0.1, 0.5, 0.9, 1.0)], " abs gap max", f"{max(float(abs(bW[i] - Rich[i]).upper()) for i in range(n)):.2e}")
    print(f"t {t}: box t {b['t']} W05 box vs Richardson {gap(bW, Rich):.3e} (central 1 vs 2 {gap(D1, D2):.2e}; max|W05| {max(float(abs(x).upper()) for x in Rich):.2e}); control {gap([x * (1 + arb('5e-9')) for x in bW], Rich):.2e}", flush=True)
