"""Diagnostic: is check_d's part-1 transcription gap precision loss? Relative gap to the P_R + iP_I route vs j, at
40 and 80 digits."""
import sys
sys.argv = [sys.argv[0], "--mutate=none-diag"]
import importlib.util, io, contextlib
src = open("check_d.py", encoding="utf-8").read()
cut = src.index("# ---------------------------------------------------------------- (1) the identity, three ways")
ns = {"__name__": "check_d_defs", "__file__": __import__("os").path.abspath("check_d.py")}
exec(compile(src[:cut], "check_d.py", "exec"), ns)
mp = ns["mp"]
for dps in (40, 80):
    mp.mp.dps = dps
    I, OM = mp.mpc(0, 1), 2 * mp.pi / mp.mpf("1.64389375")
    ns["I"], ns["OM"] = I, OM
    for f in ("m2", "m0", "z1", "p2"):
        g, pk, k, dl, d, c0, K0, *_ = ns["FAMS"][f]
        row = []
        for nu, j in ((3, 6), (3, 10 ** 4), (101, 10 ** 4), (3, 10 ** 7), (101, 10 ** 7)):
            N, J = mp.mpf(nu), mp.mpf(j)
            cd = ns["Cf"](f, nu, j, mp.mpf(1))
            cp = (ns["PR"](f, J, N, OM) + I * ns["PI"](f, J, N, OM)) / (K0 * ns["Pr"](OM, N, ns["lam_of"](f, N), J))
            row.append("(%d,%g) %s" % (nu, j, mp.nstr(abs(cd - cp) / abs(cp), 3)))
        print(dps, f, "; ".join(row))
