import sys, numpy as np
sys.path.insert(0, "/Users/nathan/Source/choptuik-1128d/solver/factored_s")
import stokes_mp as S
for M in (3, 5):
    lam, V, A = S.load_rows("/Users/nathan/Source/out-1128d", M, "")
    Vn = np.array([[complex(float(V[i,j].real.mid()), float(V[i,j].imag.mid())) for j in range(len(lam))] for i in range(len(lam))])
    for d in S.load_blocks("/Users/nathan/Source/out-1128s/s", M):
        Y = np.array([[complex(float(d["Y"][i,j].real.mid()), 0) for j in range(len(lam))] for i in range(len(lam))])
        sv = np.linalg.svd(Y, compute_uv=False)
        sv2 = np.linalg.svd(Y / np.linalg.norm(Y, axis=0), compute_uv=False)
        print(M, f"D {d['D']:8.3f} sv " + " ".join(f"{v:.2e}" for v in sv) + f" | cond {sv[0]/sv[-1]:.1e} columns scaled {sv2[0]/sv2[-1]:.1e} gap {float(d['gap']):.3g}")
