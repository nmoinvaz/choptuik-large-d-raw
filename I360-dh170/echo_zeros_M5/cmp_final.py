"""cmp_final.py BOX...: end-of-path state radius, V0 radius, W radius and the centre differences of each box against the first"""
import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
from flint import acb, arb, acb_mat, ctx
import certify_M as CM, certify_M2_lohner as C2, validated_int as VI
ctx.prec = CM.PREC
rows = []
for fn in sys.argv[1:]:
    d = json.load(open(fn)); c, Q, q, var, w2, pdx = C2.load2(d["sets"])
    cV, QV, qV = var; cW, QW, qW = w2
    V = cV + VI.unstack(QV * qV); W = cW + VI.unstack(QW * qW)
    n = len(c)
    rad = lambda z: float(max(z.real.rad(), z.imag.rad()))
    mid = lambda z: acb(z.real.mid(), z.imag.mid())
    rows.append(dict(fn=fn.split("/")[-1], orders=d.get("orders"), sec=d.get("sec"),
        c=[mid(z) for z in c], V=[[mid(V[i, j]) for j in range(V.ncols())] for i in range(n)], W=[[mid(W[i, j]) for j in range(W.ncols())] for i in range(n)],
        ry=max(rad(z) for z in VI.unstack(Q * acb_mat([[x] for x in q]))) if False else max(rad(x) for x in q),
        rV=max(rad(V[i, j]) for i in range(n - 1) for j in range(V.ncols())), rW=max(rad(W[i, j]) for i in range(n - 1) for j in range(W.ncols()))))
r0 = rows[0]
for r in rows:
    dc = max(float(abs(a - b).upper()) for a, b in zip(r["c"], r0["c"]))
    dV = max(float(abs(r["V"][i][j] - r0["V"][i][j]).upper()) for i in range(len(r["c"])) for j in range(len(r["V"][0]))) / max(float(abs(x).upper()) for row in r0["V"] for x in row)
    dW = max(float(abs(r["W"][i][j] - r0["W"][i][j]).upper()) for i in range(len(r["c"])) for j in range(len(r["W"][0]))) / max(float(abs(x).upper()) for row in r0["W"] for x in row)
    print(f"{r['fn']:34s} orders {r['orders']} sec {r['sec']:.0f}  max q rad {r['ry']:.3e}  V rad {r['rV']:.3e}  W rad {r['rW']:.3e} | vs first: dc {dc:.2e}  dV/|V| {dV:.2e}  dW/|W| {dW:.2e}")
