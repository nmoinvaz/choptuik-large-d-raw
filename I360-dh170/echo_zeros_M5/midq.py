"""midq.py CKPT: size of the midpoint of Q q in each part of a C2 checkpoint, relative to the centre part."""
import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
from flint import acb, arb, ctx
import certify_M as CM, certify_M2_lohner as C2, validated_int as VI
ctx.prec = CM.PREC
d = json.load(open(sys.argv[1]))
sets = d["sets"] if "sets" in d else d
c, Q, q, var, w2, pdx = C2.load2(sets)
cV, QV, qV = var; cW, QW, qW = w2
pidx = C2.pair_index(6)
mx = lambda M, f: max(f(M[i, j]) for i in range(M.nrows()) for j in range(M.ncols()))
nm = lambda z: float(abs(z.real.mid()) + abs(z.imag.mid()))
for nme, cc, QQ, qq in (("V", cV, QV, qV), ("W", cW, QW, qW)):
    U = VI.unstack(QQ * qq)
    print(nme, "max|centre| %.3e  max|mid(Qq)| %.3e  ratio %.2e   max rad(Qq) %.3e" % (mx(cc, nm), mx(U, nm), mx(U, nm) / mx(cc, nm), mx(U, lambda z: float(z.real.rad()) + float(z.imag.rad()))))
    for key, nmm in (((0, 5), "W05"),) if nme == "W" else (((0,), "V0"), ((5,), "V5")):
        j = pidx[key] if nme == "W" else key[0]
        print("  ", nmm, "col: max|centre| %.3e  max|mid(Qq)| %.3e" % (max(nm(cc[i, j]) for i in range(cc.nrows())), max(nm(U[i, j]) for i in range(cc.nrows()))))
print("y: max|mid(Q q)|", max(float(abs(x.real.mid())) for x in (VI.unstack(Q * (q if hasattr(q, "nrows") else __import__("flint").arb_mat([[x] for x in q]))))) if False else "")
