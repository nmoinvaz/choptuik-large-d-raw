import sys, json, numpy as np
sys.path.insert(0, '/Users/nathan/Source/choptuik-1128s/solver/factored_s')
import join2_weak as w
import gmpy2
from gmpy2 import mpfr
import join2_mp as jm, join2_proj as jp
for name in sys.argv[1:]:
    path = '/Users/nathan/Source/out-1128p/raw/I1128-proj-mm5/' + name
    d = json.load(open(path)); jm.setprec(int(d.get("bits", 420)))
    y, D, M = jp.load_point(path, kind="theorem")
    jn = jp.Join(d["D"], M, d["xl"], int(d["ks"]), int(d["K"]), kind="theorem")
    no, ne = jn.no, jn.ne
    R, C = jp.scale_vectors(jn.n, no, ne)
    F, J = jn.rows(jp.from_scaled(y, jn.n, no, ne))
    A = J * R[:, None] * C[None, :]
    Jsv, Vt, Ul = jm.svd(A)
    L = jn.n_z
    od, ed = jn.sp.o.dim, jn.sp.e.dim
    groups = [("p1", range(od)), ("c0", range(od, od + ed)), ("mh", range(od + ed, 2 * od + ed)), ("Delta", [2 * od + ed])]
    print(name, "n_z", L, "no", no, "od", od, "ed", ed)
    for i in range(L - no, L):
        print("  right", " ".join(f"{g} {float(sum(mpfr(str(Vt[i, j])) ** 2 for j in r)):.3f}" for g, r in groups))
