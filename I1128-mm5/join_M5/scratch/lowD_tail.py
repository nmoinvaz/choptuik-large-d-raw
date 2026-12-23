import json, sys
sys.path.insert(0, "/Users/nathan/Source/choptuik-1128m/solver/factored_s")
import numpy as np
from gmpy2 import mpfr
import join2_mp as jm
import join2_m5 as m5
jm.setprec(int(sys.argv[2]))
d = json.load(open(sys.argv[1]))
zl = np.array([mpfr(x) for x in d["z"]], dtype=object)
S = m5.Couple(d["D"], 3, 5, 300)
a = jm.zeros(S.L)
a[:S.nlo] = jm.solve_mat(S.Tl.T.dot(S.Tl), S.Tl.T.dot(jm.to_scaled(zl, S.n, 3))[:, None])[:, 0]
y = jm.from_scaled(S.Th.dot(a), S.n, 5)
for M, z in ((3, zl), (5, y)):
    for f in (1, 2, 3):
        J = jm.Join(d["D"], M, xl="0.7", ks=f * S.ks, K=300, a=0)
        F, _ = J.rows(z, jac=False)
        print("D", d["D"], "M", M, "ks", J.ks, "max|F| %.6e" % jm.maxabs(F), "tail horizon %.2e centre %.2e" % (
            max(J.last["tail"]), max(J.last["tailc"])))
