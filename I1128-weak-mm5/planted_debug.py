import numpy as np, sys
from scipy.linalg import expm
sys.path.insert(0, '/Users/nathan/Source/choptuik-1128s/solver/factored_s')
import join2_weak as w
p = w.zero(3)
G, _ = w.generator(p, 3)
ev, V = np.linalg.eig(G)
C = w.column_map(p, 3)
dJ = w.jump_jacobian(p, 3, w.XI1)
print("G", G.dtype, "dJ", dJ.dtype, "C", C.dtype, "cond V %.1e" % np.linalg.cond(V), "cond C %.1e" % np.linalg.cond(C))
print("eig residual", np.linalg.norm(G @ V - V * ev) / np.linalg.norm(G))
print("singular values of DJ", np.linalg.svd(dJ, compute_uv=False))
for n in (48.0, 498.0):
    a = expm(G * np.log(n)); b = ((V * n ** ev) @ np.linalg.inv(V))
    print(n, "expm against eig", np.linalg.norm(a - b) / np.linalg.norm(b), "imag", np.linalg.norm(b.imag) / np.linalg.norm(b))
    Y = expm(-G * np.log(n)) @ dJ @ C
    R = ((V * n ** ev) @ np.linalg.solve(V, Y)).real @ np.linalg.inv(C)
    print("   |R - DJ| / |DJ|", np.linalg.norm(R - dJ) / np.linalg.norm(dJ), "|R|", np.linalg.norm(R), "|DJ|", np.linalg.norm(dJ))
