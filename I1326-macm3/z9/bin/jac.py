"""Outer Jacobian S = Dg_oo + Dg_oH C and r1 at one state: jac.py M RHO P.txt OUT.json [num_tol=.. num_rate=..] (run from
solver/proof)"""
import json, os, sys
sys.path.insert(0, os.getcwd())
import m7_wind as W

M, rho, pfile, out = sys.argv[1:5]
opts = dict(a.split("=", 1) for a in sys.argv[5:])
MZ, CM, path = W.setup(dict({"M": M, "rho": rho}, **opts))
from flint import arb, ctx
pstr = open(pfile).read().strip().split(",")
e = MZ.evaluate(pstr, out + ".log", False)
g, Dg, sH = e["g"], e["Dg"], e["sH"]
r1, C = W.lin_parts(CM, g, Dg, sH, int(M))
ctx.prec = CM.KPREC
S = [[arb(Dg[i][j]) + sum((arb(Dg[i][k + 2]) * C[k][j] for k in range(len(C))), arb(0)) for j in (0, 1)] for i in (0, 1)]
s = lambda x: x.mid().str(60, radius=False)
json.dump({"M": int(M), "rho": rho, "num_tol": CM.NUM_TOL, "num_rate": CM.CL.NUM_RATE, "path": [path[0], CM.ARG[int(M)], path[2], path[3]], "p_final": pstr, "p": pstr, "H_step": MZ.amax(sH, 2), "r1": [s(x) for x in r1],
           "S": [[s(x) for x in r] for r in S], "C": [[s(x) for x in r] for r in C], "sH": [x.str(30, radius=False) for x in sH],
           "g": [x.str(60) for x in g], "Dg": [[x.str(60) for x in r] for r in Dg], "sec": e["sec"]}, open(out, "w"), indent=1)
print("num_tol", CM.NUM_TOL, "num_rate", CM.CL.NUM_RATE, "steps", e["steps"], "H step", MZ.amax(sH, 2), "r1", [x.str(10) for x in r1], "S", [[x.str(10) for x in r] for r in S], f"{e['sec']:.0f} s")
