"""r1 = g_o - Dg_oH Dg_HH^-1 g_H and the step it gives for A, w, per iterate of an m7_zero_mp record (stored digits)"""
import json, sys
from flint import arb, arb_mat, ctx
ctx.prec = 768
for f in sys.argv[1:]:
    print(f)
    for h in json.load(open(f))["history"]:
        g = [arb(x).mid() for x in h["g"]]
        D = [[arb(x).mid() for x in r] for r in h["Dg"]]
        H = range(2, 8)
        DHH = arb_mat([[D[i][j] for j in H] for i in H])
        X = DHH.solve(arb_mat([[g[i]] for i in H]), algorithm="approx")
        r1 = [g[k] - sum((D[k][H[j]] * X[j, 0] for j in range(6)), arb(0)) for k in (0, 1)]
        K = DHH.solve(arb_mat([[D[i][0], D[i][1]] for i in H]), algorithm="approx")
        S = [[D[k][l] - sum((D[k][H[j]] * K[j, l] for j in range(6)), arb(0)) for l in (0, 1)] for k in (0, 1)]
        s = arb_mat(S).solve(arb_mat([[r1[0]], [r1[1]]]), algorithm="approx")
        print(" it", h["it"], h["mode"], "A %s w %s" % (h["p_in"][0][:16], h["p_in"][1][:16]),
              "r1", *["%.6e" % float(x.mid()) for x in r1], "S", *["%.2e" % float(S[k][l].mid()) for k in (0, 1) for l in (0, 1)],
              "dA %.1e dw %.1e" % (-float(s[0, 0].mid()), -float(s[1, 0].mid())))
