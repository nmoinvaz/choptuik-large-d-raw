import sys, os, json
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
import lemma6b1_cover_M as C
from flint import acb, arb, ctx
import lemma6b1_disc_M as LDM
import lemma6_usys_M as UM
import validated_int as VI
J = int(sys.argv[1]); H = sys.argv[2]
sys.argv = ["x", "row", "--M=5", "--x=" + open("/home/nathan/Source/out-360s5/centre39.txt").read().strip(), "--h=" + H, "--tag=_s2", "--runsdir=/home/nathan/Source/out-360s5/cov/s2"]
M = 5
C.CONF  # noqa
rows = C.design(M)
rw = rows[J]
runs = "/home/nathan/Source/out-360s5/cov/s2"
ray = json.load(open(os.path.join(runs, "ray.json")))
ctx.prec = VI.PREC
lo = C.lohner_restore(M, ray["sets"][str(J)])
leg = UM.UArc(str(rw["rho"]))
nd = UM.SysUM(M).nd
tk = rw["t"][0]
X = lo.box()
ctx.prec = C.DISC_PREC
c = leg.xi(acb(arb(tk)))
print("row", J, "rho", rw["rho"], "t0", tk, "box rad", C.maxrad(X, nd))
mid = [acb(z.mid()) if hasattr(z, "mid") else z for z in X[:nd]]
for r, n in [(6, 50), (4, 50), (3, 50), (2, 50), (1, 50), (2, 70), (1, 70)]:
    for lab, Y0, w in (("box", X[:nd], X[nd]), ("pt", mid, X[nd].mid() if hasattr(X[nd], "mid") else X[nd])):
        res = LDM.certify(M, c, Y0, w, str(r), n)
        print(f"r {r} n {n} {lab}: ok {res['ok']} Lam {float(res['Lam'].upper()):.4g}", flush=True)
