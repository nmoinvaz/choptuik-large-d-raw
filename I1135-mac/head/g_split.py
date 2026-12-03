"""Where B7's closed form G alone meets the head constants: e^(-0.736 nu) G_mu(nu) against Lambda_head (route3_head.py
--certify, reached at nu = 3) for odd nu = 7..41, P_(nu+2) <= P_sup as in certify's beyond."""
import sys
sys.path.insert(0, "/Users/nathan/Source/choptuik-1135/solver/proof")
from flint import arb, ctx  # noqa: E402
import route3_head as RH  # noqa: E402

ctx.prec = 256
K = RH.Consts()
LAM = {"m": arb("0.011013"), "0": arb("0.058818"), "p": arb("3.3073")}
for nu in range(7, 42, 2):
    row = []
    for pk in "m0p":
        g = (-arb("0.736") * nu).exp() * RH.G_closed(K, nu, pk, K.P_sup() if pk == "p" else None)
        row.append("%s %.3e (%s)" % (pk, float(g.upper()), "ok" if g.upper() <= LAM[pk] else "--"))
    print("nu %2d  " % nu + "   ".join(row))
