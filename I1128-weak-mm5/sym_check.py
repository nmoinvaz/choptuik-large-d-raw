"""which of G, M, DJ, C, V^-1 K break conj(x[-mu]) = x[mu]"""
import numpy as np, sys
sys.path.insert(0, '/Users/nathan/Source/choptuik-1128s/solver/factored_s')
import join2_weak as w
p = w.zero(3)
G, _ = w.generator(p, 3)
ev, V = np.linalg.eig(G)
C = w.column_map(p, 3)
dJ = w.jump_jacobian(p, 3, w.XI1)
M1 = w.fast_matrix(p, 3, w.XI1)
rel = lambda a, b: float(np.abs(a - b).max() / np.abs(a).max())
P = np.eye(4)[::-1]
print("p", p)
print("G", rel(G, P @ G.conj() @ P))
print("DJ rows", [f"{rel(dJ[:, j], P @ dJ[:, j].conj()):.1e}" for j in range(dJ.shape[1])])
print("C imag", float(np.abs(np.imag(C)).max()), "C", np.round(np.asarray(C), 3).tolist())
print("M columns paired", rel(M1, P @ M1.conj() @ P), " M rows only", rel(M1, P @ M1.conj()))
K = np.linalg.solve(M1, dJ) @ C
print("K rows", [f"{rel(K[:, j], P @ K[:, j].conj()):.1e}" for j in range(K.shape[1])])
print("K row norms", np.linalg.norm(K, axis=1))
print("M", np.array2string(M1, precision=2))
print("K + P conj K", rel(K, -P @ K.conj()), " DJ + P conj DJ", rel(dJ, -P @ dJ.conj()))
ev_, V_ = np.linalg.eig(G)
pair = [int(np.argmin(abs(ev_ - e.conjugate()))) for e in ev_]
print("eigenvector pairing residual", [f"{w.sine(V_[:, pair[i]], P @ V_[:, i].conj()):.1e}" for i in range(4)], "scalar", [np.round(np.vdot(V_[:, pair[i]], P @ V_[:, i].conj()), 6) for i in range(4)])
