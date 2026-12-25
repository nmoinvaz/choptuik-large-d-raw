"""box_extract.py CKPT OUT: leg, t, centre y, first variation columns 0 and 5 (cV midpoints) and the mid of W_05 (cW + QW qW) of a C2 checkpoint."""
import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
from flint import acb, arb, ctx
import certify_M2_lohner as C2, certify_M_lohner as CL, validated_int as VI
ctx.prec = 320
d = json.load(open(sys.argv[1]))
if "leg" not in d:
    d = {"leg": 2, "t": "0x1.0p+0", "total_steps": sum(d["steps"]), "steps_leg": d["steps"][-1], "sets": d["sets"]}
c, Q, q, var, w2, pdx = C2.load2(d["sets"])
cV, QV, qV = var
cW, QW, qW = w2
Wb = cW + VI.unstack(QW * qW)
Vb = cV + VI.unstack(QV * qV)
n = len(c); pidx = C2.pair_index(6)
f = lambda z: z.real.mid().str(50, radius=False) + "," + z.imag.mid().str(50, radius=False)
rad = lambda z: float(z.real.rad()) + float(z.imag.rad())
out = {"leg": d["leg"], "t": float.fromhex(d["t"]), "total_steps": d["total_steps"], "steps_leg": d["steps_leg"],
       "y": [f(acb(c[i])) for i in range(n)], "V0": [f(Vb[i, 0]) for i in range(n)], "V5": [f(Vb[i, 5]) for i in range(n)],
       "W05": [f(Wb[i, pidx[(0, 5)]]) for i in range(n)], "W05rad": [rad(Wb[i, pidx[(0, 5)]]) for i in range(n)],
       "V0rad": [rad(Vb[i, 0]) for i in range(n)]}
json.dump(out, open(sys.argv[2], "w"))
print(out["leg"], out["t"], out["total_steps"], out["steps_leg"], "max W05 rad", max(out["W05rad"]), "max V0 rad", max(out["V0rad"]))
