# own few lines of arb: C_E, C7, n0 from the records' numbers; output asm.json
import json, sys
from flint import arb, ctx
ctx.prec = 200
P = "/home/sprite/w366r/solver/proof/"
J = lambda f: json.load(open(P + f))
lab, fl, jf, jd, b7, adj = J("b5_label_u0.0085.json"), J("b5_flow_u0.0085.json"), J("b5_jump_flow_u0.0085.json"), J("b5_jump_u0.0085.json"), J("b7_ift_flow_u0.0085.json"), J("b7_adjoint_u0.0085.json")
us = arb("0.00850084")
inf = 1 + arb("1e-12")
xs = (arb(fl["xPhi"][0]) + arb(fl["xPhi"][1])) * inf
mu = arb(lab["mu_hi"]) + arb("1e-12")
Vi = arb(lab["Vinv_norm"]) * inf
Vn = arb(lab["V_norm"])
eL = arb(lab["epsL"]) * inf
CE = (1 / (2 * us)).exp() * (((1 - mu) * us.log()).exp()) * Vi * xs
CEm = (1 / (2 * us)).exp() * (((1 - mu) * us.log()).exp()) * Vi * (arb(jd["xPhi"][0]) + arb(jd["xPhi"][1]))
L, invJ, mbd = arb(b7["lnorm"]), arb(b7["invJ"]), arb(b7["minbd"])
R = Vn * Vi * eL / inf     # harmonic ||R|| (b7_ift uses Vn * Vin * epsL with epsL as stored)
Rb = Vn * arb(lab["Vinv_norm"]) * arb(jf["epsL"])
C7 = invJ * L / (1 - eL) * CE
# degree condition: (1 - R) mbd / (L Vi) > Vn C_E / n  ->  ln n > ln( Vn C_E L Vi / ((1-R) mbd) )
lnn_deg = (Vn * CE * L * Vi / ((1 - Rb) * mbd)).log()
rows = b7["rows"]
firstK = next(r[0] for r in rows if r[1]); firstD = next(r[0] for r in rows if r[2])
out = dict(lnCE=float(CE.log().mid()), lnCE_majorant=float(CEm.log().mid()), lnC7=float(C7.log().mid()), R_harm=float(Rb.mid()),
           ln_n_degree=float(lnn_deg.mid()), grid_first_K=firstK, grid_first_D=firstD, record_lnCE=jf["lnCE"], record_lnC7=b7["lnC7"], record_ln_n0=b7["ln_n0"],
           parts=dict(inv_2u=float((1 / (2 * us)).mid()), u_pow=float((((1 - mu) * us.log())).mid()), lnVinv=float(Vi.log().mid()), ln_xsum=float(xs.log().mid()),
                      ln_VnLVi_over=float((Vn * L * Vi / ((1 - Rb) * mbd)).log().mid())))
# tiny check that it can fail: x sum from the majorant gives the old CE
json.dump(out, open("/home/sprite/out366r/asm/asm.json", "w"), indent=1)
print(json.dumps(out, indent=1))
