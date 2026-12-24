import sys, numpy as np, mpmath as mm
sys.path.insert(0, "/Users/nathan/Source/choptuik-1128d/solver/factored_s")
import stokes_mp as S
mm.mp.dps = 60
def num(z): return mm.mpc(mm.mpf(str(z.real.mid().str(50, radius=False))), mm.mpf(str(z.imag.mid().str(50, radius=False))))
for M in (3, 5):
    lam, V, A = S.load_rows("/Users/nathan/Source/out-1128d", M, "")
    n = len(lam)
    K = mm.matrix([[num(sum((V[i, j] * A[j, k] for j in range(n)), S.acb(0))) for k in range(n)] for i in range(n)])
    Am = mm.matrix([[num(A[i, k]) for k in range(n)] for i in range(n)])
    print(M, "row norms", " ".join(mm.nstr(mm.norm(Am[i, :]), 3) for i in range(n)))
    Au = mm.matrix([[Am[i, k] / mm.norm(Am[i, :]) for k in range(n)] for i in range(n)])
    print(" sv of K   ", " ".join(mm.nstr(v, 3) for v in mm.svd_c(K, compute_uv=False)))
    print(" sv of unit rows", " ".join(mm.nstr(v, 3) for v in mm.svd_c(Au, compute_uv=False)))
    for i in range(n):
        print("  row", i, " ".join(mm.nstr(abs(Au[i, k]), 2) for k in range(n)))
    data = {round(d["D"]): d for d in S.load_blocks("/Users/nathan/Source/out-1128s/s", M)}
    Y = mm.matrix([[num(data[500]["Y"][i, j]) for j in range(n)] for i in range(n)])
    U, s, Vh = mm.svd_c(Y)
    print(" sv of Y(500)", " ".join(mm.nstr(v, 3) for v in s))
    for i in range(n):
        print("  Y right sv", i, " ".join(mm.nstr(abs(Vh[i, k]), 2) for k in range(n)))
